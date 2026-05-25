id_patient = input('Nhập mã bệnh nhân: ');

body_temperature = float(input('Nhiệt độ của bệnh nhân: '));

heart_rate = int(input('Nhịp tim của bệnh nhân:'));

print('====Kết quả chuẩn hóa dữ liệu====');
print('Mã bệnh nhân:',id_patient);

print('Nhiệt độ bệnh nhân',body_temperature,'độ c');
print('=> Kiểu dữ liệu hệ thống ghi nhận: ',type(body_temperature));

print('Nhịp tim: ',heart_rate,'nhịp/phút');
print('=> Kiểu dữ liệu hệ thống ghi nhận: ',type(heart_rate));

print('==================================================');
print('Thông báo: Dữ liệu hợp lệ. Màn hình monitor đã sẵn sàng kết nối !');