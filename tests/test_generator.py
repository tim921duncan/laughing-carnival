import unittest

from laughing_carnival.generator import create_act, create_lineup


class GeneratorTests(unittest.TestCase):
    def test_create_act_uses_theme_in_name(self) -> None:
        act = create_act(theme="moonlight", seed=1)
        self.assertIn("Moonlight", act["name"])

    def test_create_act_is_repeatable_with_seed(self) -> None:
        self.assertEqual(create_act(seed=99), create_act(seed=99))

    def test_create_lineup_returns_requested_size(self) -> None:
        lineup = create_lineup(count=4, seed=7)
        self.assertEqual(len(lineup), 4)

    def test_create_lineup_rejects_zero(self) -> None:
        with self.assertRaises(ValueError):
            create_lineup(count=0)


if __name__ == "__main__":
    unittest.main()

