from menu import MENU


def order_subtotal(codes):
    total = 0
    for code in codes:
        total += MENU[code]["price"]
    return total

def order_total(subtotal):
    tax = subtotal * 0.19  # 19% tax rate
    return subtotal + tax

def main(): 
    order_codes = []
    while True:
        code = input("Enter the code of the item you want to order (keepblank to finish): ").strip().upper()
        if code == "":
            break
        elif code in MENU:
            print("Item Added\n")
            order_codes.append(code)
        else:
            print("Invalid code. Please try again.\n")

    print(f"\nSubtotal: ${order_subtotal(order_codes):.2f}")
    print(f"Total (including tax): ${order_total(order_codes):.2f}")


if __name__ == "__main__":
    main()