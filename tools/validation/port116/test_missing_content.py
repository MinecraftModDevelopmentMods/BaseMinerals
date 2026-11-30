import unittest
from run_forge import audit_missing_content


class MissingContentTest(unittest.TestCase):
    def test_native_vanilla_renames_are_audited_without_a_prompt(self):
        log = '[main/ERROR] [ne.mi.re.GameData/REGISTRIES]: Unidentified mapping from registry minecraft:item\n\tminecraft:zombie_pigman_spawn_egg: 754\n\n'
        self.assertEqual(['minecraft:zombie_pigman_spawn_egg'], audit_missing_content(log)[0]['names'])

    def test_mod_content_in_a_vanilla_registry_is_rejected(self):
        log = '[main/ERROR] [ne.mi.re.GameData/REGISTRIES]: Unidentified mapping from registry minecraft:item\n\tbaseminerals:salt_ore: 754\n\n'
        with self.assertRaises(AssertionError):
            audit_missing_content(log)

    def test_unknown_removed_registries_are_rejected(self):
        log = '[main/WARN] [ne.mi.re.GameData/REGISTRIES]: Missing Registries:\nothermod:materials\n\n'
        with self.assertRaises(AssertionError):
            audit_missing_content(log)


if __name__ == '__main__':
    unittest.main()
