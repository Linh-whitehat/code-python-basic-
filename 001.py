#viết chương trình kiểm tra số người dùng vừa nhập vào là âm hay dương
def check_number (n):
    if n > 0:
        return "Số bạn vừa nhập là số dương"
    elif n < 0:
        return "Số bạn vừa nhập là số âm"
    else:
        return "Số bạn vừa nhập là số 0 (không phải số dương cũng không phải số âm"
try:
    number = int(input("Mời bạn nhập vào một số: "))
    result = check_number(number)
    print(result)
except ValueError:
    print("Xin hãy nhập số hợp lệ!")