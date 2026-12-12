# Define the four predicate functions
def is_student(applies, customer, hour):
    if customer == "student":
        return True

def is_staff(applies, customer, hour):
    if customer == "staff":
        return True

def is_happy_hour(applies, customer, hour):
    if 17 <= hour <= 19:
        return True

def is_big_spender(applies, customer, hour):
    if applies > 20:
        return True

# Define the four apply functions
def apply_student(applies, customer, hour):
    return applies * 0.9

def apply_staff(applies, customer, hour):
    return applies * 0.75

def apply_happy_hour(applies, customer, hour):
    return applies * 0.85

def apply_big_spender(applies, customer, hour):
    return applies - 2.00

def format_line(label, delta, new) -> str:
    return f" - {label}: -{delta:.2f} € → {new:.2f} €"


# Store all discount steps in a list
STEPS = [
    ("Student discount (-10%)", is_student, apply_student),
    ("Staff discount (-25%)", is_staff, apply_staff),
    ("Happy hour (-15%)", is_happy_hour, apply_happy_hour),
    ("Big-spender bonus (-2.00 €)", is_big_spender, apply_big_spender)
]


def explain_price(subtotal, customer, hour):

    if subtotal == 0:
        return "Subtotal: 0.00 €\nFINAL: 0.00 €"

    lines = [f"Subtotal: {subtotal:.2f} €"]
    running = subtotal

    # Process discounts using a loop
    for label, applies, apply in STEPS:

        if applies(running, customer, hour):

            new = apply(running, customer, hour)

            delta = round(running - new, 2)

            # Add formatted discount information
            lines.append(format_line(label, delta, new))

            # Update the running price
            running = new

    # VAT calculation goes here
    vat = running * 0.19
    running += vat

    # Add final price to lines
    lines.append(f"VAT (19%): {vat:.2f} €")
    lines.append(f"FINAL: {running:.2f} €")

    return "\n".join(lines)

print(explain_price(30.00, "student", 16))