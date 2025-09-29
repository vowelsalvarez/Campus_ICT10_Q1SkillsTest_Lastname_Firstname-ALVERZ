from pyscript import document

def order(event):
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    number = document.getElementById("number").value

    total = 0
    if document.getElementById("matcha").checked:
        total += 200
    if document.getElementById("strawberry").checked:
        total += 170
    if document.getElementById("cheese").checked:
        total += 160
    if document.getElementById("espresso").checked:
        total += 120
    if document.getElementById("frappe").checked:
        total += 160
    if document.getElementById("cookie").checked:
        total += 120

    result = f"""
Order Confirmation

Order for: {name}
Address: {address}
Phone number: {number}
Total: ₱{total}
"""
    document.getElementById("order1").innerText = result

