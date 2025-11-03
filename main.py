from pyscript import document, display

def create_order(event=None):
    menu = document.getElementById("menu")
    options = menu.options
    items = []
    total = 0

    for option in options:
        if option.selected:
            items.append(option.text)
            total += float(option.value)

    name = document.getElementById("name").value.strip()
    address = document.getElementById("address").value.strip()
    contact = document.getElementById("contact").value.strip()

    if not name or not address or not contact:
        document.getElementById('output').innerHTML = "<b>Please fill out all customer details!</b>"
        return

    if not items:
        document.getElementById('output').innerHTML = "<b>Please select at least one item from the menu!</b>"
        return

    summary = (
        f"<b>Order for:</b> {name}<br>"
        f"<b>Address:</b> {address}<br>"
        f"<b>Contact number:</b> {contact}<br>"
        f"<b>Ordered items:</b> {', '.join(items)}<br>"
        f"<b>Total:</b> ₱{total:.2f}"
    )

    document.getElementById('output').innerHTML = summary
