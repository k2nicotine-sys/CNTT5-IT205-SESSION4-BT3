print('--- HỆ THỐNG KIỂM TOÁN CA RIKKEI STORE ---')

total_bill = int(input('Nhập số lượng hóa đơn trong ca: '))
max_bill = 0
min_bill = 999999999

for i in range(1, total_bill + 1):

    bill = int(input(f'Nhập giá trị hóa đơn thứ {i}: '))
    if bill > max_bill:
        max_bill = bill

    if bill < min_bill:
        min_bill = bill
        
print('--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---')
print('Hóa đơn có giá trị cao nhất:', max_bill, 'VND')
print('Hóa đơn có giá trị thấp nhất:', min_bill, 'VND')