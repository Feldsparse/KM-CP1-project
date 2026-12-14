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
dialouge = int(input("1. 'where am i?' 2. 'Get me out of here!' 3. 'I deserve this for being such a failure' 4. 'This is nice, i could get used to this' "))
if dialouge == 1:
    talk("'where am i?'")
elif dialouge == 2:
    talk("'Get me out of here!'")
elif dialouge == 3:
    talk("'I deserve this for being such a failure'")
elif dialouge == 4:
    talk("'This is nice. i could get used to this")
else:
    print("your mouth feels bloated and sickly and the thought of talking makes you want to vomit")
print("ancient reptilian brain: “you're all alone, no more exes, no more hangovers, no more looks of disdain. You'll never ever have to worry about anything any more baby")
dialouge = int(input( "1. “Never?” 2. “Ever?” 3. “What if i like those things” 4. “Just let me play the game"))
if dialouge == 1:
    talk("Never?")
elif dialouge == 2:
    talk("Ever?")
elif dialouge == 3:
    talk("What if i like those things?")
elif dialouge == 4:
    talk("Just let me play the game")
else:
    print("you remain silent")

if dialouge == 4:
    print("ancient reptilian brain: woah woah woah, slow you horses. we're not in a rush harry baby")
elif dialouge == 3:
    print("ancient reptilian brain: too bad we need to play the game.")
elif dialouge == 1 or 2:
    print("ancient reptilian brain: never ever ever baby")

print("ancient reptilian brain: besides you don't even know who you are")
talk("of course i do")
while True:
    archetype = int(input("i'm a Thinker: I solve my problems through logic and reasoning, but live in my own space separate from the people around me (int:5 psy:1 fys:2 mot:4)” 2. “Sensitive: I feel the streets and the people on them but am unstable (int:1 psy:5 fys:4 mot:2) 3. “Physical: I let my body do the talking. No need for me to be more smarter.(int:1 psy:2 fys:5  mot:4)” 4. “Custom: i… i don't remember"))
    if archetype == 1:
        int = 5
        psy = 1
        fys = 2
        mot = 4
        break
    elif archetype == 2:
        int = 1
        psy = 5
        fys = 4
        mot = 4
    elif archetype == 3:
        int = 1
        psy = 2
        fys = 5
        mot = 4
    elif archetype == 4:
        skill_points = 12
        print("ancient reptilian brain: that's okay, we can make it up")
        print("skill points: 12")
        while True:
            skill_int = int(input("how many points do you want to put into inteligence?"))