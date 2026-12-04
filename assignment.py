def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 6:
        raise ValueError("amount must be from 1 to 6")
    return amount


def sell(stock, tea, amount):
    left = stock[tea]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[tea] -= amount


def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'tea: amount'")
    tea = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, tea, amount)
    sale_record = (tea, amount)
    return sale_record


stock = {"green": 4, "black": 4, "herbal": 3, "fruit": 6}
sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        sale_record = handle_line(stock, line)
        tea, amount = sale_record
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown tea {error}")
    else:
        sold[tea] = sold.get(tea, 0) + amount
        accepted += 1
        print(f"{line} -> sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if sold:
    print("Sold:")
    for tea, amount in sold.items():
        print(f"  {tea}: {amount}")
    best = max(sold, key=sold.get)
    print(f"Best seller: {best} ({sold[best]} boxes)")
else:
    print("Sold: none")

out_of_stock = []
for tea, amount in stock.items():
    if amount == 0:
        out_of_stock.append(tea)

if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")
