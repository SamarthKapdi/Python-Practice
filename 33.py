def rate(item, qty):
    d1 = {
        1: ['pizza', 240],
        2: ['burger', 50],
        3: ['pizza', 100],
        4: ['pasta', 80],
        5: ['fries', 40],
        6: ['sandwich', 60]
    }
    try:
        name, price = d1[item]
        return name, price * qty
    except KeyError:
        return None, None

print('''
      ----------------------------------
             welcome to the hotel
      ----------------------------------
                   menu card
            code    menu      rate
            1       pizza     240
            2       burger    120
            3       pasta     150
            4       sandwich  100
            5       fries     90
      ----------------------------------

      ''')

orders = []
total = 0

while True:
    item_code = int(input('Enter the item code (0 to finish): '))
    if item_code == 0:
        break
    qty = int(input('Enter the quantity: '))
    a, b = rate(item_code, qty)
    if a is not None:
        orders.append((a, qty, b))
        total += b
    else:
        print("Invalid item code!")

print()
print('-----------------------------------')
print('Order Summary:')
for name, qty, price in orders:
    print(f'Item Name: {name}, Quantity: {qty}, Total Rate: {price}')
print(f'Grand Total: {total}')
print('-----------------------------------')