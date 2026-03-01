import random
import time
play = "yes"
while play == "yes":
    
    answer = 0
    bot = 0
    guess = 0
    count = 0
    level = 0
    while level != -2:
        level = int(input("你想要幾級難度?1最簡單,5最難"))
        if level == 1:
            answer = random.randint(1,100)
            top = 100
            break
        elif level == 2:
            answer = random.randint(1,200)
            top = 200
            break
        elif level == 3:
            answer = random.randint(1,300)
            top = 300
            break
        elif level == 4:
            answer = random.randint(1,500)
            top = 500
            break
        elif level == 5:
            answer = random.randint(1,1000)
            top = 1000
            break
        else:
            level = -1
            print("我們只接受1~5級喔，請重新輸入！")
    
    lives = int(input("數字是1~" + str(top) + "中的整數，你想要幾條命？"))
    time.sleep(0.5)
    print("遊戲開始！")

    while guess != answer:
        if lives - count == 0:
            print("答案是" + str(answer) + "，真可惜，遊戲結束！")
            break

        print("你現在有" + str(lives - count) + "條命")
        guess = int(input("在" + str(bot) + "到" + str(top) + "之間猜一個"))
        if guess > answer and guess <= top:
            top = guess
            count += 1
            continue
        elif guess < answer and guess >= bot:
            bot = guess
            count += 1
            continue
        elif guess > top or guess < bot:
            print("你輸入的數字不在範圍內，請重新輸入！")
            continue
        else:
            count += 1
            print("恭喜你猜對了！")
            print("在" + str(lives) + "條命裡，你用" + str(count) + "條命完成了")
                
            if (count / lives) <= 0.1:
                if lives >= 100:
                    print("你也對自己太沒自信了吧")
                else:
                    print("太棒了！五顆星星！")
            elif (count / lives) <= 0.3:
                print("完美，三顆星星！")
            elif (count / lives) <= 0.6:
                print("還不錯，兩顆星星！")
            elif (count / lives) <= 0.9:
                print("挺幸運的嘛，一顆星星！")
            else:
                if lives <= 5:
                    print("那你是跟鬼一樣")
                else:
                    print("上蒼保佑，菜就多練")
                    break
    play = input("wanna try again? yes or no")
    if play == "no":
        print("謝謝遊玩！")