"""Small policy checks. These do not simulate match results."""

from matchup import response, markmap, shapes
import unittest


class PolicyTests(unittest.TestCase):
    def test_switches(self):
        for mask in range(256):
            for state in ("press", "balanced", "guard"):
                for aerial in (True, False):
                    p, _ = response(mask, state, aerial)
                    self.assertEqual(set(p), set(range(1, 9)))
                    if mask & 32:
                        self.assertTrue(p[2] and p[3])
                    if mask & 64:
                        self.assertFalse(p[5])
                    self.assertTrue(p[8])

    def test_shapes(self):
        for roles in shapes.values():
            self.assertEqual(len(roles), 11)
            self.assertEqual(roles.count(0), 1)

    def test_mirrored_lanes_and_shortage(self):
        def team(start, roles):
            return {
                i: dict(
                    position=r,
                    skills={
                        k: 16
                        for k in (
                            "marking",
                            "tackling",
                            "crossing",
                            "shooting",
                            "passing",
                        )
                    },
                )
                for i, r in enumerate(roles, start)
            }

        them = team(21, [1, 2, 3, 4, 10, 11, 12, 13])
        us = team(1, [0, 1, 2, 2, 3, 4, 7, 8, 12, 13])
        positions = {w: p["position"] for w, p in us.items()}
        pairs, gaps = markmap(positions, them, us, lambda w: 14)
        self.assertEqual(gaps, [])
        self.assertEqual(
            {w: pairs[w] for w in (5, 6, 7, 8)}, {5: 26, 6: 25, 7: 24, 8: 23}
        )
        self.assertEqual(set(pairs), {3, 4, 5, 6, 7, 8})
        self.assertEqual({pairs[3], pairs[4]}, {27, 28})
        # A single forward and two equal centre backs. Continuity favours
        # the incumbent until a goal changes the preference.
        self.assertEqual(
            markmap({3: 2, 4: 2}, {27: them[27]}, us, lambda w: 14, {3: 27})[0], {3: 27}
        )
        self.assertEqual(
            markmap(
                {3: 2, 4: 2},
                {27: them[27]},
                us,
                lambda w: 14,
                {3: 27},
                pressure={(3, 27): 1},
            )[0],
            {4: 27},
        )
        self.assertEqual(
            markmap(
                {3: 2}, {27: them[27]}, us, lambda w: 14, {3: 27}, pressure={(3, 27): 2}
            )[0],
            {3: 27},
        )
        del positions[8]
        pairs, gaps = markmap(positions, them, us, lambda w: 14)
        self.assertEqual(gaps, [23])
        self.assertEqual(len(set(pairs.values())), len(pairs))


if __name__ == "__main__":
    unittest.main()
