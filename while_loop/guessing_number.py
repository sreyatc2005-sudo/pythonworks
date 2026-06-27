import random
db_number = random.randint(1,10)
while(True):
    user_input = int(input("guess a number...."))
    if user_input==db_number:
        print("yeah....won")
        break
    print("try again")
