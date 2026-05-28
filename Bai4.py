import random
answer = 0
count = 0

print("==============CHÀO MỪNG ĐẾN VỚI CHƯƠNG TRÌNH ĐOÁN SỐ MAY MẮN ====================")
lucky_number = random.randint(1,1000)
print(lucky_number)
print("BẠN CÓ 5 LƯỢT ĐOÁN ")
for i in range(1,6):
    answer = int(input(f"Lượt đoán thứ {i} của bạn là :"))
    if(answer == lucky_number):
        print("Chúc mừng ! Bạn đã đoán chính xác và nhận được phần quà đặc biệt !")
        break
    elif(answer > lucky_number):
        print("Đáp án của bạn lớn hơn con số may mắn !")
        count = count+1
    else:
        print("Đáp án của bạn nhỏ hơn con số may mắn !")
        count = count+1
        
if(count == 5):
    print("Bạn đã hết lượt , chúc may mắn lần sau !")
