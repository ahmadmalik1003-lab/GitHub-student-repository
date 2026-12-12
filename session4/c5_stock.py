from menu import MENU
initial_stock = {
"E1": 20,
"E2": 15,
"E3": 10,
"T1": 12,
"T2": 12,
"F1": 8, 
"F2": 6, 
"F3": 4,
"W1": 20,
"W2": 15,
}

def fulfil(order: list[str], stock: dict[str, int]) -> tuple[list[str],list[str]]:
    served = []
    missed = []

    for item in order:
        if item in stock and stock[item] > 0:
            served.append(item)
            stock[item] -= 1
        else:
            missed.append(item)
    return served, missed


def run_day(orders: list[list[str]], stock: dict[str, int]):
    day_summary = { "Served_orders": 0 ,
                    "Fully_served": 0, 
                    "Partially_served": 0, 
                    "rejected_items": 0,
                    "revenue": 0.0
                    }

    for order in orders:
        served, missed = fulfil(order, stock)
        day_summary["Served_orders"] += 1
        day_summary["rejected_items"] += len(missed)
        if len(missed) == 0:
            day_summary["Fully_served"] += 1
        elif len(served) > 0:
            day_summary["Partially_served"] += 1

        for item in served:
            day_summary["revenue"] += MENU[item]["price"]
    return day_summary

def main():
    print(run_day([[ "E1", "F1", "W1"], ["E2", "T1", "F2"], ["E3", "F3", "W2"]], initial_stock))

if __name__ == "__main__":
    main()