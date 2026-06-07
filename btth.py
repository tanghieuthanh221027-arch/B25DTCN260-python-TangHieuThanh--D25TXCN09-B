import random

name = input('Nhập tên bệnh nhân : ')
gender = input('Nhập giới tính : ')
year_of_birth = int(input('Nhập năm sinh : '))
phone_number = input('Nhập số điện thoại : ')
email = input('Nhập email : ')
symptom = input('Triệu chứng ban đầu : ')
expense = float(input('Chi phí khám : '))

print('-- THẺ BỆNH NHÂN --')
print(f'Mã BN : ' , 'BN' , year_of_birth , random.randint(100 , 999))
print(f'Tên : ' , name , type(name))
print(f'Giới tính : ' , gender , type(gender))
print(f'Năm sinh : ' , year_of_birth , type(year_of_birth))
print(f'Điện thoại : ' , phone_number , type(phone_number))
print(f'Email : ' , email , type(email))
print(f'Triệu chứng : ' , symptom , type(symptom))
print(f'Chi phí' , expense , type(expense))