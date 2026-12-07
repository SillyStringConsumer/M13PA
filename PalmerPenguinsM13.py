
# PalmerPenguinsM13.py
# Kyler Dulaney
# 12/06/2026
# Demonstrate class inheritance and method overriding

import math
import csv
import penguin_stats
from penguin_stats import calculate_percentage
from penguin import Penguin
from penguin_observation import PenguinObservation


SP_CHINSTRAP = "Chinstrap"
SP_GENTOO = "Gentoo"
SP_ADELIE = "Adelie"

NUM_CHINSTRAP = 68
NUM_GENTOO = 123
NUM_ADELIE = 151


def read_penguin_row(row_number):
    penguin_row = ""

    try:
        # Open the CSV file and skip the header
        with open("PalmerPenguins.csv", "r") as penguin_file:
            penguin_file.readline()
            current_row = 1

            for row in penguin_file:
                if current_row == row_number:
                    penguin_row = row.strip()
                    break
                current_row += 1

    except FileNotFoundError:
        print("Error: PalmerPenguins.csv was not found.")

    if penguin_row == "":
        raise ValueError(
            f"Penguin observation {row_number} "
            f"could not be retrieved."
        )

    return penguin_row


def display_species_statistics(names, counts, percentages):
    for index, species in enumerate(names):
        print(f"{species}: {counts[index]} ({percentages[index]:.2f}%)")


def display_penguin_observation(sample_number, species, bill_length, bill_depth, body_mass, sex):
    print()
    print("Sample Penguin Observation")
    print(f"{'Sample Number:':<20}{sample_number}")
    print(f"{'Species:':<20}{species}")
    print(f"{'Bill length:':<20}{bill_length} mm")
    print(f"{'Bill depth:':<20}{bill_depth} mm")
    print(f"{'Body mass:':<20}{body_mass} g")
    print(f"{'Sex:':<20}{sex.lower()}")


def process_penguin_row(row_number):
    # Handle errors when retrieving or converting observations
    try:
        penguin_row = read_penguin_row(row_number)

        print()
        print("Sample dataset row:")
        print(penguin_row)

        penguin_data = penguin_row.split(",")
        print(penguin_data)

        sample_number = int(penguin_data[0])
        species = penguin_data[1]
        bill_length = float(penguin_data[2])
        bill_depth = float(penguin_data[3])
        body_mass = int(penguin_data[5])
        sex = penguin_data[6]

        display_penguin_observation(
            sample_number, species, bill_length,
            bill_depth, body_mass, sex
        )

    except ValueError as excpt:
        print(f"Error: {excpt}")

    except IndexError:
        print("Error: The penguin observation is incomplete.")
def write_species_report(species_names, species_counts, percentages):
    # Write the calculated species statistics to a CSV file
    with open("PenguinSpeciesSummary.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Species", "Count", "Percentage"])

        for index, species in enumerate(species_names):
            writer.writerow([
                species,
                species_counts[index],
                f"{percentages[index]:.2f}"
            ])
def read_species_report():
    # Read the saved CSV report and calculate the total
    total_penguins = 0

    print("\nReading Penguin Species Summary")

    with open("PenguinSpeciesSummary.csv", "r", newline="") as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            species = row[0]
            count = int(row[1])
            percentage = float(row[2])

            print(f"{species}: {count} ({percentage:.2f}%)")

            total_penguins += count

    print(f"\nTotal penguins read from file: {total_penguins}")

def main():
    # Lists containing related penguin data
    species_names = [SP_CHINSTRAP, SP_GENTOO, SP_ADELIE]
    species_counts = [NUM_CHINSTRAP, NUM_GENTOO, NUM_ADELIE]

    # Calculate dataset statistics
    total_species = len(species_names)
    total_penguins = sum(species_counts)

    average_penguins = total_penguins / total_species
    average_penguins_rounded_up = math.ceil(average_penguins)

    chinstrap_percent = penguin_stats.calculate_percentage(
        species_counts[0], total_penguins
    )
    gentoo_percent = penguin_stats.calculate_percentage(
        species_counts[1], total_penguins
    )
    adelie_percent = penguin_stats.calculate_percentage(
        species_counts[2], total_penguins
    )

    species_percentages = [
        chinstrap_percent,
        gentoo_percent,
        adelie_percent
    ]

    largest_count = max(species_counts)
    smallest_count = min(species_counts)

    largest_index = species_counts.index(largest_count)
    smallest_index = species_counts.index(smallest_count)

    largest_species = species_names[largest_index]
    smallest_species = species_names[smallest_index]

    # Display species statistics
    print("Introducing the Palmer Penguins:")
    print(f"\t{species_names[0]}!")
    print(f"\t{species_names[1]}!")
    print("and last but not least...")
    print(f"\t{species_names[2]}!")
    print()

    print(f"There are a total of {total_species} penguin species in this dataset.")
    print(f"There are a total of {total_penguins} penguins in the dataset.")
    print(f"The average number of penguins per species is {average_penguins:.1f}.")
    print(f"The average rounded up is {average_penguins_rounded_up} penguins.")

    display_species_statistics(
        species_names, species_counts, species_percentages
    )

    print(f"The species with the most observations is {largest_species} with {largest_count} penguins.")
    print(f"The species with the fewest observations is {smallest_species} with {smallest_count} penguins.")

    # Module 11: demonstrate importing a specific function
    print("\nModule Import Demonstration")
    percentage = calculate_percentage(
        species_counts[0], total_penguins
    )
    print(f"Chinstrap percentage: {percentage:.2f}%")

    # Module 11: display the custom module location
    print("\nCustom Module Location")
    print(penguin_stats.__file__)

    # Module 12: write and read a CSV species report
    print("\nCSV Report Demonstration")

    write_species_report(
    species_names, species_counts, species_percentages
    )

    print("\nCSV report created: PenguinSpeciesSummary.csv")

    read_species_report()

    # Process two observations
    process_penguin_row(1)
    process_penguin_row(152)

    # Module 10: demonstrate exception handling
    print("\nException Handling Demonstration")
    process_penguin_row(999)

    # Module 8: collect sample body masses
    sample_rows = [1, 2, 3, 4, 5]
    body_masses = []

    for row_number in sample_rows:
        penguin_row = read_penguin_row(row_number)
        penguin_data = penguin_row.split(",")
        body_mass = int(penguin_data[5])
        body_masses.append(body_mass)

    print("\nSample Body Masses")
    print(body_masses)

    observations = len(body_masses)
    total_body_mass = sum(body_masses)
    smallest_body_mass = min(body_masses)
    largest_body_mass = max(body_masses)
    average_body_mass = total_body_mass / observations

    print("\nBody Mass Summary")
    print(f"Observations:       {observations}")
    print(f"Total body mass:    {total_body_mass} g")
    print(f"Smallest body mass: {smallest_body_mass} g")
    print(f"Largest body mass:  {largest_body_mass} g")
    print(f"Average body mass:  {average_body_mass:.2f} g")

    # Species dictionary
    species_dictionary = {
        SP_CHINSTRAP: NUM_CHINSTRAP,
        SP_GENTOO: NUM_GENTOO,
        SP_ADELIE: NUM_ADELIE
    }

    print("\nSpecies Counts Using a Dictionary")

    for species in species_dictionary:
        count = species_dictionary[species]
        print(f"{species}: {count}")

    # Module 9: create a Penguin object
    penguin_row = read_penguin_row(1)
    penguin_data = penguin_row.split(",")

    sample_penguin = Penguin(
        int(penguin_data[0]),
        penguin_data[1],
        int(penguin_data[5])
    )

    print("\nPenguin Object Demonstration")
    sample_penguin.display_info()

    # Module 13: demonstrate class inheritance
    penguin_row = read_penguin_row(1)
    penguin_data = penguin_row.split(",")

    sample_observation = PenguinObservation(
        int(penguin_data[0]),
        penguin_data[1],
        int(penguin_data[5]),
        float(penguin_data[2]),
        float(penguin_data[3])
    )

    print("\nPenguin Inheritance Demonstration")
    sample_observation.display_info()

    # Create a list of five Penguin objects
    penguin_objects = []

    for row_number in sample_rows:
        penguin_row = read_penguin_row(row_number)
        penguin_data = penguin_row.split(",")

        penguin = Penguin(
            int(penguin_data[0]),
            penguin_data[1],
            int(penguin_data[5])
        )

        penguin_objects.append(penguin)

    print("\nPenguin Objects")

    for penguin in penguin_objects:
        penguin.display_info()

    # Calculate object-based body mass statistics
    total_object_mass = 0

    for penguin in penguin_objects:
        total_object_mass += penguin.body_mass

    average_object_mass = total_object_mass / len(penguin_objects)

    print("\nObject-Based Body Mass Summary")
    print(f"Observations: {len(penguin_objects)}")
    print(f"Total body mass: {total_object_mass} g")
    print(f"Average body mass: {average_object_mass:.2f} g")

    # Module 13: create multiple derived penguin objects
    detailed_penguins = []

    for row_number in sample_rows:
        penguin_row = read_penguin_row(row_number)
        penguin_data = penguin_row.split(",")

        observation = PenguinObservation(
            int(penguin_data[0]),
            penguin_data[1],
            int(penguin_data[5]),
            float(penguin_data[2]),
            float(penguin_data[3])
        )

        detailed_penguins.append(observation)

    print("\nDetailed Penguin Observations")

    for observation in detailed_penguins:
        print()
        observation.display_info()

    # Module 10: interactive species exploration
    valid_selections = 0

    print("\nExplore the Palmer Penguins")
    print("Enter Chinstrap, Gentoo, Adelie, Sample, or Done.")

    species_choice = input("Enter a species: ")

    while species_choice != "Done":

        if species_choice == "Sample":
            try:
                sample_number = int(input("Enter a sample number: "))
                process_penguin_row(sample_number)

            except ValueError:
                print("Error: Please enter a valid integer sample number.")

            finally:
                print("Sample request completed.")

        elif species_choice not in species_names:
            print("That is not a valid species.")

        else:
            valid_selections += 1

            if species_choice == species_names[0]:
                selected_index = 0
            elif species_choice == species_names[1]:
                selected_index = 1
            else:
                selected_index = 2

            selected_species = species_names[selected_index]
            selected_count = species_counts[selected_index]
            selected_percent = species_percentages[selected_index]

            size_category = penguin_stats.classify_species(
                selected_percent
            )

            position_description = penguin_stats.get_position_description(
                selected_species, largest_species, smallest_species
            )

            average_position = (
                "above" if selected_count > average_penguins else "below"
            )

            print(f"{selected_species} has {selected_count} observations, representing {selected_percent:.2f}% of the dataset.")
            print(f"{selected_species} is classified as a {size_category} species group.")
            print(f"{selected_species} is the {position_description} species group.")
            print(f"Its observation count is {average_position} the dataset average of {average_penguins:.1f}.")

        print()
        species_choice = input("Enter another species: ")

    print()
    print(f"You explored {valid_selections} valid species.")
    print("Exploration complete.")


if __name__ == "__main__":
    main()
