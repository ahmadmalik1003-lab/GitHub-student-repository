from datetime import datetime
from session3.c3_discount import final_price
from session3.c4_change import change_for,format_change
from session4.c1_orders import order_subtotal
from menu import MENU

def render_items(codes):
    textblock =""
    subtotal = 0
    for code in codes:
        if code in MENU:
            textblock += f" {MENU[code]['name']}: ${MENU[code]['price']:.2f}\n"
            subtotal = order_subtotal(codes)
        else:
            continue
    
    return textblock, subtotal

def print_receipt(textblock, subtotal, customer, hour, paid):
    now = datetime.now()
    if customer == "student":
            customer_label = "Student 10%: "
            discount = round((subtotal*0.90)-subtotal,2)
    elif customer == "staff":
            customer_label = "Staff 25%: "
            discount = round((subtotal*0.75)-subtotal,2)
    else:
            customer_label = "Regular"
            discount = 0
    Vat = round(((subtotal + discount)*0.19),2)
    total = final_price(subtotal,customer,hour)
    change = round(paid - total,2)
    
    if paid >= total:
         print(f'''
    --------------------------
            CAFÉ LAMBDA
    {now.strftime("%d-%m-%Y")}{now.strftime("%H:%M")}       
    --------------------------
    {textblock}
    --------------------------
    {"Subtotal:":<18}{subtotal:>6.2f}€
    {customer_label:<18}{discount:>6.2f}€
    {"VAT 19%:":<18}{Vat:>6.2f}€
    {"TOTAL:":<18}{total:>6.2f}€
    {"Paid:":<18}{paid:>6.2f}€
    {"Change:":<18}{change:>6.2f}€
    {format_change(change_for(final_price(subtotal,customer,hour),paid))}
    ==========================
       Thank you, {customer}
    ==========================
        ''')
    else:
        print("Transaction Declined")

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
    customer = input("Enter customer type (student/staff/regular): ").strip().lower()
    hour = datetime.now().hour
    paid = float(input("Enter the amount paid: "))
    textblock, subtotal = render_items(order_codes)
    print_receipt(textblock, subtotal, customer, hour, paid)

if __name__ == "__main__":
    main()
    
    
    



