invoice = int(input('Khách hàng 1 - Nhập giá trị hóa đơn: '));
count_invoice = 1;
count_big = 0;
total_revenue = invoice;
if invoice >= 1000000:
    count_big = 1;
conform = input('Có muốn nhập tiếp không? (C/K): ');
while conform.strip().lower() == 'c':
    count_invoice += 1;
    invoice = int(input(f'Khách hàng {count_invoice} - Nhập giá trị hóa đơn: '));
    total_revenue += invoice;
    if invoice >= 1000000:
        count_big += 1;
    conform = input('Có muốn nhập tiếp không? (C/K): ');

rate = (count_big / count_invoice)* 100;

print('\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---');
print(f'Tổng số hóa đơn đã xử lý: {count_invoice} hóa đơn.');
print(f'Tổng doanh thu ngày hôm nay: {total_revenue} VND.');
print(f'Số hóa đơn lớn (>= 1000000 VND): {count_big} hóa đơn.')
print(f'Tỷ lệ hóa đơn lớn đạt: {rate}% trên tổng số đơn hàng.')