import csv


def calculate_total_cost(file_path):
    total_cost = 0

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            unit_cost = int(row["unit_cost"])
            pack_size = int(row["pack_size"])
            order_packs = int(row["order_packs"])

            product_cost = unit_cost * pack_size * order_packs
            total_cost += product_cost

    return total_cost


def check_budget(total_cost, budget):
    return total_cost <= budget


if __name__ == "__main__":
    budget = 90000
    file_path = "examples/sample_order.csv"

    total_cost = calculate_total_cost(file_path)
    remaining_budget = budget - total_cost
    within_budget = check_budget(total_cost, budget)

    print("RetailMind AI - Budget Checker")
    print("Data Source: Simulated data")
    print(f"Budget: LKR {budget:,}")
    print(f"Total Cost: LKR {total_cost:,}")
    print(f"Remaining Budget: LKR {remaining_budget:,}")
    print(f"Within Budget: {within_budget}")