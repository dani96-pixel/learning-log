# taqueria.py
"""
In a file called taqueria.py, implement a program that 
enables a user to place an order, prompting them for items, 
one per line, until the user inputs control-d (which is a 
common way of ending one’s input to a program). After each 
inputted item, display the total cost of all items inputted 
thus far, prefixed with a dollar sign ($) and formatted to 
two decimal places. Treat the user’s input case insensitively. 
Ignore any input that isn’t an item. Assume that every item 
on the menu will be titlecased.
"""

taqueria_menu: dict[str, float] = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}


def main() -> None:
    total: float = 0
    while True:
        try:
            prompt = input("Item: ")
            price = get_item_price(prompt, taqueria_menu)

            if price is not None:
                total += price
                print(f"Total: ${total:.2f}")
            else:
                print("not on menu")

        except EOFError:
            print()
            break


def get_item_price(user_entry: str, menu: dict[str, float]) -> float | None:
    """
    Return the price for user_entry in menu case-insensitively, or None.
    """
    normalized_input = user_entry.strip().lower()
    for product, price in menu.items():
        if product.lower() == normalized_input:
            return price
    return None


if __name__ == "__main__":
    main()
