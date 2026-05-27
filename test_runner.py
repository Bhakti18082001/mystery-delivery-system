import os

from delivery_system import DeliverySystem


TEST_FOLDER = (
    "Python Assignment(Delivery System Test Cases)"
)


all_files = sorted([
    file for file in os.listdir(TEST_FOLDER)
    if file.endswith(".json")
])


for file_name in all_files:

    file_path = os.path.join(
        TEST_FOLDER,
        file_name
    )

    print("=" * 50)
    print(f"Running: {file_name}")

    system = DeliverySystem(file_path)

    system.simulate_deliveries()

    system.display_report()

print("=" * 50)
print("All test cases executed successfully.")