print("- BLOOD DONOR SCREENING SYSTEM --- ")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra diều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")

'''
Lỗi sai nằm ở toán tử logic or 
ở đầy người code đang đi kiểm tra điều kiện bị sai chính vì vậy 
khi so sánh sẽ gây ra lỗi logic 
sự khác biệt giữa toán tử and và or là 
toán tử and  mang nghĩa là và đúng khi và chỉ khi 2 vế của and đều đúng 
toán tử or mang nghĩa là hoặc đúng khi chỉ cần 1 trong 2 vế của or đúng 
vì vậy trong bài toán trên người dùng đnag sử dụng or nên khi đúng 1 trong 2 điều kiện thì
luôn trả về giá trị thỏa mãn 

'''