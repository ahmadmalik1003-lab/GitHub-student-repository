from menu import MENU

ORDERS = [
 ["E1", "F1"], # 5.10
 ["E2", "E2", "F2"], # 11.00
 ["T1"], # 2.50
 ["E1", "E1", "F1", "F1", "W2"],# 13.70
 ["X9", "F3"], # 7.50 (X9 ignored)
 [], # 0.00
]


def total_revenue(orders):
    total = 0
    for row in orders:
        for column in row:
            if column in MENU:
                total += MENU[column]['price']
    return total

def items_sold(orders):
    item_count = {}
    for row in orders:
        for column in row:
            if column in MENU:
                if column in item_count:
                    item_count[column] += 1
                else:
                    item_count[column] = 1
    return item_count

def  top_seller(orders):
    item_count = items_sold(orders)
    top_selling_item = "E1"
    if not item_count:
        return None
    else:
        for row in orders:
            for column in row:
                if column in MENU:
                    if item_count[column] > item_count[top_selling_item]:
                        top_selling_item = column
        return top_selling_item               

def revenue_by_category(orders):
    category_revenue = {}
    for row in orders:
        for column in row:
            if column in MENU:
                category = MENU[column]['category']
                price = MENU[column]['price']
                if category in category_revenue:
                    category_revenue[category] += price
                else:
                    category_revenue[category] = price
    return category_revenue

def main():
    output = total_revenue(ORDERS)
    print(f"Total revenue: ${output:.2f}")

    print(items_sold(ORDERS)["E1"])

    top_selling_item = top_seller(ORDERS)
    print(f"Top selling item: {top_selling_item} - {MENU[top_selling_item]['name']}")

    print(f'{revenue_by_category(ORDERS)["coffee"]:.2f}')