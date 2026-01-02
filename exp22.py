print('Samarth Kapdi, 0863CS231141') 

# Menu card as dictionary
menu = {
    1: ['Samosa', 15],
    2: ['Kachori', 15],
    3: ['Jalebi', 20],
    4: ['Poha', 15],
    5: ['Tea', 10],
    6: ['Water', 20]
}

print("\n-----------------------------")
print("Welcome to Hotel")
print("-----------------------------")
print("Code   Item      Price")
print("-----------------------------")
for code, (name, price) in menu.items():
    print(f'{code:<6} {name:<9} {price}')
print('-----------------------------')

item_code = int(input('Enter item code: '))  
qty = int(input('Enter quantity: '))  

if item_code in menu:
    item_name, price = menu[item_code]
    total = price * qty  # Calculate total
    print('\n-----------------------------')
    print(f'Item Name : {item_name}')
    print(f'Quantity  : {qty}')
    print(f'Total Bill: Rs {total}')
    print('-----------------------------')
else:
    print('Invalid item code!')  
