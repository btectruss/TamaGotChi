
import unittest

from pet_package.pet import Pet

class TestPet(unittest.TestCase):

    def setUp(self):
        """Create a new Pet instance before each test."""
        self.pet = Pet("Tama")

    def test_pet_initialization(self):
        self.assertEqual(self.pet.name, "Tama")
        self.assertGreaterEqual(self.pet.hunger, 0)
        self.assertGreaterEqual(self.pet.boredom, 0)

    def test_initial_mood(self):
        self.pet.hunger = 0
        self.pet.boredom = 0
        self.assertEqual(self.pet.mood(), "happy")

    def test_hungry_mood(self):
        self.pet.hunger = 11
        self.pet.boredom = 0
        self.assertEqual(self.pet.mood(), "hungry")

    def test_bored_mood(self):
        self.pet.hunger = 0
        self.pet.boredom = 6
        self.assertEqual(self.pet.mood(), "bored")

    def test_clock_tick(self):
        self.pet.hunger = 0
        self.pet.boredom = 0

        self.pet.clock_tick()

        self.assertEqual(self.pet.hunger, 1)
        self.assertEqual(self.pet.boredom, 1)

    def test_feed(self):
        self.pet.hunger = 10

        self.pet.feed()

        self.assertEqual(self.pet.hunger, 4)

    def test_reduce_hunger(self):
        self.pet.hunger = 3

        self.pet.reduce_hunger()

        self.assertEqual(self.pet.hunger, 0)

    def test_reduce_boredom(self):
        self.pet.boredom = 8

        self.pet.reduce_boredom()

        self.assertEqual(self.pet.boredom, 4)

    def test_teach(self):
        self.pet.boredom = 8

        self.pet.teach("Purr")

        self.assertIn("Purr", self.pet.sounds)
        self.assertEqual(self.pet.boredom, 4)

    def test_hi(self):
        self.pet.boredom = 8

        self.pet.hi()

        self.assertEqual(self.pet.boredom, 4)

    def test_str(self):
        self.pet.hunger = 0
        self.pet.boredom = 0

        result = str(self.pet)

        self.assertIn("Tama", result)
        self.assertIn("happy", result)

    def test_get_sound(self):
        self.pet.sounds = ["Mrrp", "Purr"]

        with self.assertRaises(AssertionError):
            self.assertNotIn("Purr", self.pet.sounds)


if __name__ == "__main__":
    unittest.main()
