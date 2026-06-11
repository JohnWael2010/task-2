name=input("name:")
print("welcome "+ name +"." +"could you please enter the temp to chek if it is good or not ?")
temp =int(input())
if temp >= 30 :
    print("It's a hot day. Stay hydrated!")
elif 20 <= temp <= 29:
    print("It's a warm day. Enjoy the weather!")
elif 10 <= temp <= 19:
    print("It's a cool day. Wear a jacket!")
elif temp < 10:
    print("It's a cold day. Stay warm!")
print("=====================================================================")
numbers=list (range(1,21))
for num in numbers:
    if num % 3 == 0:
        print(num)
print("=====================================================================")
print("thx u for checking my task and i hope it impress u 😘😍")
