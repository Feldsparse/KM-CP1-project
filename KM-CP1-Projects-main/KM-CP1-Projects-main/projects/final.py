#charles M: final
import random
check_req = 0
check_pass = True
int = 0
psy = 0
fys = 0
dialouge = ""
skill_points = 0
def skill_checks(stat, req):
    global check_pass
    dice_1 = random.randint(1,6)
    dice_2 = random.randint(1,6)
    if dice_1 + dice_2 + stat >= req:
        check_pass = True
    elif dice_1 == 6 and dice_2 == 6:
        check_pass = True
    elif dice_1 == 1 and dice_2 == 1:
        check_pass = False
    else:
        check_pass = False
def talk(words):
    print(f"YOU: {words}")
#start
print("you wake up in a void  surrounded by cold inky blackness, as if you were at the bottom of the ocean")
dialouge = input("1. 'where am i?' 2. 'Get me out of here!' 3. 'I deserve this for being such a failure' 4. 'This is nice, i could get used to this' ")
if dialouge == 1:
    print("YOU: 'where am i?'")
elif dialouge == 2:
    print("YOU: 'Get me out of here!'")
elif dialouge == 3:
    print("YOU: 'I deserve this for being such a failure' ")
elif dialouge == 4:
    print("YOU: 'This is nice. i could get used to this")
else:
    print("your mouth feels bloated and sickly and the thought of talking makes you want to vomit")
print("ancient reptilian brain: “you're all alone, no more exes, no more hangovers, no more looks of disdain. You'll never ever have to worry about anything any more baby")
dialouge = input( "1. “Never?” 2. “Ever?” 3. “What if i like those things” 4. “Just let me play the game")
if dialouge == 1:
    talk("Never?")
elif dialouge == 2:
    talk("Ever?")
elif dialouge == 3:
    talk("What if i like those things?")
    