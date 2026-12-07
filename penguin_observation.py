
# penguin_observation.py
# Kyler Dulaney
# 12/06/2026
# Derived class representing a detailed penguin observation

from penguin import Penguin


class PenguinObservation(Penguin):

    def __init__(self, sample_number, species,
                 body_mass, bill_length, bill_depth):
        Penguin.__init__(self, sample_number, species, body_mass)
        self.bill_length = bill_length
        self.bill_depth = bill_depth

    # Override the inherited display method
    def display_info(self):
        Penguin.display_info(self)
        print(f"Bill length: {self.bill_length:.1f} mm")
        print(f"Bill depth: {self.bill_depth:.1f} mm")
