"""Offline arithmetic invariants; these do not test Minecraft behavior."""
import unittest
from redstone_math import coordinate, timing, ticket


class ArithmeticTests(unittest.TestCase):
    def test_floor_and_roundtrip_across_negative_boundaries(self):
        cases = {"-16.01": (-17, -2, 15), "-16": (-16, -1, 0),
                 "-0.01": (-1, -1, 15), "0": (0, 0, 0), "16": (16, 1, 0)}
        for value, expected in cases.items():
            out = coordinate(value)
            self.assertEqual(tuple(out.values()), expected)
            self.assertEqual(out["block"], 16 * out["chunk_or_section"] + out["local"])

    def test_timing_uses_actual_assumed_tps(self):
        self.assertEqual(timing("4", "rt", "10")["seconds_at_assumed_constant_tps"], "0.8")
        self.assertEqual(timing("0.5", "rt")["game_ticks"], 1)

    def test_ticket_rings_and_diagonal_boundary(self):
        out = ticket(30, -2, 3, at=(0, 5))
        self.assertEqual([r["inclusive_area_chunks"] for r in out["regions"].values()], [9, 25, 49])
        self.assertEqual(sum(r["exclusive_ring_chunks"] for r in out["regions"].values()), 49)
        self.assertEqual(out["queried_chunk"]["class"], "block_ticking")
        self.assertEqual(ticket(33)["regions"]["entity_ticking"]["inclusive_area_chunks"], 0)

    def test_invalid_values_are_rejected(self):
        for value in ("NaN", "Infinity", "nonsense"):
            with self.assertRaises(ValueError):
                coordinate(value)
        for args in (("-1", "gt", "20"), ("1", "gt", "0"), ("0.1", "rt", "20")):
            with self.assertRaises(ValueError):
                timing(*args)
        with self.assertRaises(ValueError):
            ticket(34)


if __name__ == "__main__":
    unittest.main()
