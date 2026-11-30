"""Start a packaged Forge world in a disposable directory and save it after boot."""
import argparse
import json
import hashlib
from pathlib import Path
import queue
import re
import shutil
import subprocess
import threading
import time

LAUNCHER = 'forge-1.16.5-36.2.34.jar'


def audit_missing_content(text):
    """Forge 36 can continue without a prompt; still reject unknown missing IDs."""
    allowed = {
        'minecraft:block': {'minecraft:sign', 'minecraft:wall_sign'},
        'minecraft:item': {'minecraft:sign', 'minecraft:rose_red', 'minecraft:cactus_green',
                           'minecraft:dandelion_yellow', 'minecraft:zombie_pigman_spawn_egg'},
        'minecraft:entity_type': {'minecraft:zombie_pigman'},
        'minecraft:memory_module_type': {'minecraft:golem_last_seen_time', 'minecraft:opened_doors'},
        'minecraft:sound_event': {'minecraft:entity.zombie_pigman.' + suffix for suffix in
                                ['ambient', 'angry', 'death', 'hurt']} | {'minecraft:music.nether'},
    }
    registries = {'minecraft:biome', 'minecraft:biomes', 'minecraft:villagerprofessions'}
    lines = re.sub(r'\x1b\[[0-9;]*m', '', text).splitlines()
    receipt = []
    for i, line in enumerate(lines):
        if 'Unidentified mapping from registry ' in line:
            registry = line.split('Unidentified mapping from registry ', 1)[1].strip()
            names = []
            for following in lines[i+1:]:
                match = re.fullmatch(r'\s*(\S+): \d+\s*', following)
                if not match:
                    break
                names.append(match[1])
            assert registry in allowed and names and set(names) <= allowed[registry], (registry, names)
            receipt.append(dict(registry=registry, names=names))
        elif 'GameData/REGISTRIES' in line and 'Missing Registries:' in line:
            names = []
            for following in lines[i+1:]:
                name = following.strip()
                if not re.fullmatch(r'[a-z0-9_.-]+:[a-z0-9_/.-]+', name):
                    break
                names.append(name)
            assert names and set(names) <= registries, names
            receipt.append(dict(missing_registries=names))
    return receipt


def prepare(runtime, target, mods, source=None):
    if source and target.resolve().is_relative_to(source.resolve()):
        raise ValueError('Disposable output must be outside the source world')
    target.mkdir(parents=True)
    launcher = runtime.resolve() / LAUNCHER
    assert launcher.is_file() and (runtime / 'libraries').is_dir(), 'Incomplete official Forge runtime'
    (target / 'forge-runtime.json').write_text(json.dumps(dict(launcher=str(launcher),
        sha256=hashlib.sha256(launcher.read_bytes()).hexdigest()), indent=2))
    (target / 'mods').mkdir()
    for mod in mods:
        shutil.copy2(mod, target / 'mods' / mod.name)
    if source:
        shutil.copytree(source, target / 'world')
    (target / 'eula.txt').write_text('eula=true\n')
    (target / 'server.properties').write_text(
        'level-name=world\nlevel-seed=8675309\nonline-mode=false\nserver-ip=127.0.0.1\n'
        'server-port=0\nview-distance=3\nmax-tick-time=0\n'
    )


def run(java, target, phase, upgrade=False):
    command = [str(java), '-Xms256M', '-Xmx2G']
    if upgrade:
        command.append('-Dbaseminerals.debugUpgrade=true')
    command.extend(['-jar', json.loads((target / 'forge-runtime.json').read_text())['launcher'], 'nogui'])
    if upgrade:
        command.append('--forceUpgrade')
    log = target / (phase + '-console.log')
    messages = queue.Queue()
    with log.open('w', encoding='utf-8') as stream:
        process = subprocess.Popen(command, cwd=target, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT, encoding='utf-8', errors='replace')

        def collect():
            for line in process.stdout:
                stream.write(line)
                stream.flush()
                messages.put(line)
            messages.put(None)

        thread = threading.Thread(target=collect, daemon=True)
        thread.start()
        deadline = time.monotonic() + 480
        started = False
        query_lines = []
        try:
            while time.monotonic() < deadline:
                try:
                    line = messages.get(timeout=1)
                except queue.Empty:
                    continue
                if line is None:
                    break
                query_lines.append(line.strip())
                if 'Run the command /fml confirm' in line or "Confirm with '/fml confirm'" in line:
                    prompt = '\n'.join(query_lines[-48:])
                    # Only the retired vanilla registry and the six vanilla
                    # sign/dye renames are expected when Forge 36 opens old saves.
                    # Never blanket-confirm unknown mod content.
                    names = sorted(s for s in query_lines[-48:] if s.startswith('minecraft:') and ' ' not in s)
                    registry = ('There are 1 missing registries in this save.' in prompt
                                and names == ['minecraft:villagerprofessions'])
                    renames = ('There are 6 missing entries in this save.' in prompt and names == sorted([
                        'minecraft:sign', 'minecraft:wall_sign', 'minecraft:sign', 'minecraft:rose_red',
                        'minecraft:cactus_green', 'minecraft:dandelion_yellow']))
                    assert registry or renames, prompt
                    process.stdin.write('fml confirm\n')
                    process.stdin.flush()
                    receipt = target / (phase + '-registry-confirmation.json')
                    confirmations = json.loads(receipt.read_text()) if receipt.exists() else []
                    confirmations.append(dict(prompt=prompt, confirmed=names))
                    receipt.write_text(json.dumps(confirmations, indent=2))
                    query_lines.clear()
                if 'Done (' in line and 'For help, type' in line:
                    started = True
                    process.stdin.write('stop\n')
                    process.stdin.flush()
                    break
                if 'Encountered an unexpected exception' in line:
                    break
            if not started:
                raise RuntimeError(f'Forge never reached a playable world. See {log}')
            if process.wait(timeout=120):
                raise RuntimeError(f'Forge shutdown failed. See {log}')
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
            thread.join(timeout=10)
    text = log.read_text(encoding='utf-8')
    (target / (phase + '-missing-content-audit.json')).write_text(
        json.dumps(audit_missing_content(text), indent=2))
    failures = ('Encountered an unexpected exception', 'Error occurred applying transform of coremod',
                "Couldn't read loot table baseminerals:", "Couldn't parse loot table baseminerals:", 'Parsing error loading recipe baseminerals:')
    if any(failure in text for failure in failures):
        raise RuntimeError(f'Forge reported a migration or resource error. See {log}')
    print(f'{target.name} {phase} PASS', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('java', 'runtime', 'output'):
        parser.add_argument('--' + name, required=True, type=Path)
    parser.add_argument('--mods', required=True, type=Path, nargs='+')
    parser.add_argument('--source', type=Path)
    parser.add_argument('--force-upgrade', action='store_true')
    args = parser.parse_args()
    prepare(args.runtime, args.output, args.mods, args.source)
    run(args.java, args.output, 'first', args.force_upgrade)
    run(args.java, args.output, 'reload', args.force_upgrade)


if __name__ == '__main__':
    main()
