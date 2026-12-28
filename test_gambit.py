import unittest
from gambit import SCENARIOS, feedback_for


class GambitTests(unittest.TestCase):
    def test_scenario_keys_are_unique(self):
        self.assertEqual(len({s.key for s in SCENARIOS}), len(SCENARIOS))

    def test_every_choice_returns_feedback(self):
        for s in SCENARIOS:
            with self.subTest(scenario=s.key):
                self.assertTrue(s.situation.strip())
                self.assertTrue(s.lesson.strip())
                self.assertEqual(sum(c.preferred for c in s.choices), 1)
                for i, c in enumerate(s.choices):
                    self.assertLessEqual(len(c.label), 80)
                    self.assertTrue(c.feedback.strip())
                    self.assertEqual(feedback_for(s.key, i), (c, s.lesson))

    def test_technical_scenario_coverage_and_answer_positions(self):
        self.assertEqual(len(SCENARIOS), 6)
        positions = [next(i for i, c in enumerate(s.choices) if c.preferred) for s in SCENARIOS]
        self.assertEqual(positions, [1, 0, 2, 0, 2, 1])
        self.assertEqual(len({s.discipline for s in SCENARIOS}), 6)

    def test_unknown_scenario(self):
        with self.assertRaises(ValueError):
            feedback_for("missing", 0)

    def test_invalid_choice(self):
        for index in (-1, 3, True, 1.0, "1"):
            with self.subTest(index=index), self.assertRaises(ValueError):
                feedback_for(SCENARIOS[0].key, index)


if __name__ == "__main__":
    unittest.main()
