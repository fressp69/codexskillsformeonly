"""Offline packing/coordinate invariants, not redstone acceptance tests."""
import unittest
from inspect_litematic import unpack_index, region_min


class FormatTests(unittest.TestCase):
    def test_cross_word_and_signed_longs(self):
        values = [(i * 7 + 3) % 17 for i in range(50)]
        bits = 5
        words = [0] * ((len(values) * bits + 63) // 64)
        for i, value in enumerate(values):
            word, shift = divmod(i * bits, 64)
            words[word] |= value << shift
            if shift + bits > 64:
                words[word + 1] |= value >> (64 - shift)
        signed = [(w & ((1 << 64) - 1)) - (1 << 64) if w & (1 << 63) else w & ((1 << 64) - 1) for w in words]
        self.assertEqual([unpack_index(signed, i, bits) for i in range(len(values))], values)

    def test_negative_extent_is_inclusive(self):
        self.assertEqual(region_min([0, 3, 4], [8, -4, -5]), [0, 0, 0])
        self.assertEqual(region_min([-16, 10, 28], [-3, -11, -29]), [-18, 0, 0])


if __name__ == "__main__":
    unittest.main()
