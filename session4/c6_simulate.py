from menu import MENU
from session4.c5_stock import initial_stock
from session4.c5_stock import fulfil
from session3.c3_discount import final_price

schedule = {
 9: [["E1","F1"], ["E2"], ["E1","E1","F2"]],
 10: [["E3","F3"], ["T1"]],
 11: [["E1","F1","W2"], ["E2","E2"]],
 12: [["F2","F2","W1"], ["E1","E1","E1","F1"]],
 13: [["T2","F1"]],
 14: [["E1","W2"], ["F3"]],
 15: [["E2","E2"], ["E1","F1","F1","W2"]],
 16: [["E3","E3","F3"], ["E1","F2"], ["T1","W1"], ["F1","W2"]],
 17: [["E1","F1"]],
}




def simulate_day(schedule, initial_stock):
    customer = "regular"
    total_revenue = 0.0
    total_orders = 0
    total_items = 0
    text_block = ""
    
    for hour in range(9, 18):
        order_forthat_time = 0
        item_for_that_time = 0
        reveue_for_that_time = 0.0
        for order in schedule.get(hour, []):
            served, missed = fulfil(order, initial_stock)
            order_forthat_time += 1
            item_for_that_time += len(served)
            total_orders += 1
            total_items += len(served)
            
            subtotal = sum(MENU[item]["price"] for item in served)
            final_total = final_price(subtotal, customer, hour)
            total_revenue += final_total

            reveue_for_that_time += final_total
        text_block += f"Hour {hour}: {order_forthat_time} orders, {item_for_that_time} items, Revenue: ${reveue_for_that_time:.2f}\n"
    print(f"""
    === CAFÉ LAMBDA — DAILY REPORT ===
    {text_block}
    ----------------------------------
    Total orders : {total_orders}
    Total items : {total_items}
    Stock left : {initial_stock}
    Gross revenue: {total_revenue:.2f} €
    
    """)

simulate_day(schedule, initial_stock)