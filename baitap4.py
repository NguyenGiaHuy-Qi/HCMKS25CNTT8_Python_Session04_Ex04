live = 0
win = 36
for turn in range(1,6):
    guess = int(input("Nhập số của bạn:"))
    live += 1
    if guess  == win:
        print("Chúc mừng bạn đã đoán đúng số")
        break
    elif guess < win:
        print("Số bạn đoán quá thấp")
    else:
        print("Số bạn đoán quá cao")
    if live == 5:
        print("Bạn đã hết lượt chơi, số đúng là: ", win)    
