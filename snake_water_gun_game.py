import random

# rules

# snake =-1
# gun =0
# water =1
#(your) (computer)
# snake water = u win as snake drink water
# snake gun = u loss as snake died 
# water gun = u win as gun drowns
# water snake = u loss
# gun snake = u win
# gun water = u loss

print("Simple Snake-Water-Gun game ")



your_dict ={
    "snake" :-1,
    "water": 1,
    "gun": 0,
}
reverse_dict={
    -1: "snake" ,
    1:"water",
    0: "gun",
}
your_choice = input("Enter Your Choice :")

if your_choice  not in your_dict:
    print("Invalid choice! Please choose only snake, water, or gun.")

user_choice = your_dict[your_choice]
computer_choice = random.choice([1,-1,0])

print(f"Your choice is {your_choice}\n computer choice is {reverse_dict[computer_choice]}")


if (computer_choice==user_choice):
    print("the match is tie")
else:
    if(user_choice==-1 and computer_choice==1):
        print("u win!")
    elif(user_choice==-1 and computer_choice==0):
        print("u lose!")
    elif(user_choice==1 and computer_choice==0):
        print("u win!")
    elif(user_choice==1 and computer_choice==-1):
        print("u lose!")
    elif(user_choice==0 and computer_choice==-1):
        print("u win!")
    elif(user_choice==0 and computer_choice==1):
        print("u lose!")
    else:
        print("Something is Wrong")



