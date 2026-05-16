number_str = input("Nhap mot so thap phan: ")

float_value = float(number_str)

rounded_value = round(float_value, 1)

integer_value = int(round(rounded_value))

print("So sau khi lam tron va chuyen thanh so nguyen la:", integer_value)