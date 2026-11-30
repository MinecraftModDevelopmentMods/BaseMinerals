"""Cross-boundary palette fixtures for the 1.16 BitStorageAlignFix transition."""
import unittest
from nbtlib import LongArray
from verify_upgrade import flattened_section


class PaletteDecoderTest(unittest.TestCase):
    def test_compact_and_aligned_five_through_nine_bit_palettes(self):
        for bits in range(5, 10):
            palette = [{'Name': 'minecraft:stone'} for _ in range(1 << bits)]
            palette[1] = {'Name': 'baseminerals:salt_ore'}
            palette[-1] = {'Name': 'baseminerals:lithium', 'Properties': {'level': '7'}}
            values = [1 if i % 13 == 12 else (len(palette)-1 if i % 37 == 9 else 0)
                      for i in range(4096)]
            expected = [(i, palette[v]['Name'], (('level', '7'),) if v == len(palette)-1 else ())
                        for i, v in enumerate(values) if v]
            for aligned, version in [(False, 2526), (True, 2527), (True, 2586)]:
                # Build each wire-format word from a reversed bit string. The oracle
                # above uses logical entries, independent of the production decoder.
                batches = [values[i:i + 64//bits] for i in range(0, 4096, 64//bits)] if aligned else [values]
                words = []
                for batch in batches:
                    packed = ''.join(format(value, '0%db' % bits) for value in reversed(batch))
                    integer = int(packed, 2)
                    for shift in range(0, len(batch) * bits, 64):
                        word = (integer >> shift) & ((1 << 64)-1)
                        words.append(word if word < (1 << 63) else word - (1 << 64))
                section = {'Palette': palette, 'BlockStates': LongArray(words)}
                with self.subTest(bits=bits, data_version=version):
                    self.assertEqual(expected, list(flattened_section(section, version)))


if __name__ == '__main__':
    unittest.main()
