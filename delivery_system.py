import json
import math


class DeliverySystem:

    def __init__(self, file_path):

        self.file_path = file_path

        with open(file_path, "r") as file:
            self.data = json.load(file)

        self.warehouses = self.data["warehouses"]
        self.agents = self.data["agents"]
        self.packages = self.data["packages"]

        self.report = {}

    # ------------------------------------------------
    # Calculate Euclidean Distance
    # ------------------------------------------------
    def calculate_distance(self, point1, point2):

        return math.sqrt(
            (point1[0] - point2[0]) ** 2 +
            (point1[1] - point2[1]) ** 2
        )

    # ------------------------------------------------
    # Find Nearest Agent
    # ------------------------------------------------
    def find_nearest_agent(self, warehouse_location):

        nearest_agent = None
        minimum_distance = float("inf")

        for agent_id, agent_location in self.agents.items():

            distance = self.calculate_distance(
                agent_location,
                warehouse_location
            )

            if distance < minimum_distance:

                minimum_distance = distance
                nearest_agent = agent_id

        return nearest_agent

    # ------------------------------------------------
    # Simulate Deliveries
    # ------------------------------------------------
    def simulate_deliveries(self):

        # Initialize report
        for agent_id in self.agents:

            self.report[agent_id] = {
                "packages_delivered": 0,
                "total_distance": 0.0,
                "efficiency": 0.0
            }

        # Process packages
        for package in self.packages:

            warehouse_id = package["warehouse"]
            destination = package["destination"]

            warehouse_location = self.warehouses[warehouse_id]

            assigned_agent = self.find_nearest_agent(
                warehouse_location
            )

            agent_location = self.agents[assigned_agent]

            # Agent -> Warehouse
            pickup_distance = self.calculate_distance(
                agent_location,
                warehouse_location
            )

            # Warehouse -> Destination
            delivery_distance = self.calculate_distance(
                warehouse_location,
                destination
            )

            total_trip_distance = (
                pickup_distance +
                delivery_distance
            )

            self.report[assigned_agent][
                "packages_delivered"
            ] += 1

            self.report[assigned_agent][
                "total_distance"
            ] += total_trip_distance

        # Calculate efficiency
        best_agent = None
        best_efficiency = float("inf")

        for agent_id, details in self.report.items():

            delivered = details["packages_delivered"]
            total_distance = details["total_distance"]

            if delivered > 0:
                efficiency = total_distance / delivered
            else:
                efficiency = 0

            details["total_distance"] = round(
                total_distance,
                2
            )

            details["efficiency"] = round(
                efficiency,
                2
            )

            if delivered > 0 and efficiency < best_efficiency:

                best_efficiency = efficiency
                best_agent = agent_id

        self.report["best_agent"] = best_agent

    # ------------------------------------------------
    # Save Report
    # ------------------------------------------------
    def save_report(self, output_file="report.json"):

        with open(output_file, "w") as file:

            json.dump(
                self.report,
                file,
                indent=4
            )

    # ------------------------------------------------
    # Display Report
    # ------------------------------------------------
    def display_report(self):

        print(json.dumps(self.report, indent=4))


# ------------------------------------------------
# Main
# ------------------------------------------------
if __name__ == "__main__":

    input_file = (
    "Python Assignment(Delivery System Test Cases)/test_case_1.json"
)
    system = DeliverySystem(input_file)

    system.simulate_deliveries()

    system.display_report()

    system.save_report()