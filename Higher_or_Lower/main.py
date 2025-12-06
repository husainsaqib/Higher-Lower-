#displat art
from art import logo 
from art import vs
from game_data import data
import random





def format_data(account):
    account_name=account["name"]
    account_prof=account["profession"]
    account_country=account["country"]
    return (f"{account_name},a {account_prof} from {account_country}")



def check_answer(user_guess,a_follower,b_follower):
    """Take a user's guess and the follower nand returns if they got it rightor not"""
    if a_follower>b_follower:
        return user_guess=="a"
    else:
        return user_guess=="b"





print(logo)
score=0
game_should_continue=True
account_b=random.choice(data)

while game_should_continue:
    #generate a random account

    #making account at position B become nexta ccount at position A
    account_a=account_b
    account_b=random.choice(data)
    
    if account_a==account_b:
        account_b=random.choice(data)


    print(f"Compare A: {format_data(account_a)}")
    print(vs)
    print(f"Compare B: {format_data(account_b)}")

    #ask user for  aguess
    guess=input("who has more followers? Type 'A' or 'B':").lower()


    #clear screen
    print("\n"*20)
    #check if user is correct
    #get follower count of each account
    a_follower_count=account_a["value"]
    b_folllower_count=account_b["value"]


    is_correct=check_answer(guess,a_follower_count,b_folllower_count)


    #give user feedback on thier guess
    #score keeping
    if is_correct:
        score+=1
        print(f"You're right! Current Score {score}")
    else:
        print(f"Sorry, that's wrong !Final Score {score}")
        game_should_continue=False

    #make code repeatable








#make game reportable