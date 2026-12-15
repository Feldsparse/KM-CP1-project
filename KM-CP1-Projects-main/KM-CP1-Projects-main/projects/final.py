#charles M: final
import random
check_req = 0
check_pass = True
inte = 1
psy = 1
fys = 1
mot = 1
location = ""
dialouge = ""
skill_points = 0
alcoholl = 0
inventory = []
def actions():
    global action
    action = input("1. inspect/interact with the room. 2. inventory")

tie = True
tie_wear = False
fan = True
bottles = True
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


def alcohol():
    global alcohol
    if alcoholl > 0:
        psy += 1
        int += 1
        print("you tast the sweet refressing syrup on your tongue")
    else:
        print("you have no alcohol")

#start
print("you wake up in a void  surrounded by cold inky blackness, as if you were at the bottom of the ocean")
dialouge = input("1. 'where am i?' 2. 'Get me out of here!' 3. 'I deserve this for being such a failure' 4. 'This is nice, i could get used to this' ")
if dialouge == "1":
    talk("'where am i?'")
elif dialouge == "2":
    talk("'Get me out of here!'")
elif dialouge == "3":
    talk("'I deserve this for being such a failure'")
elif dialouge == "4":
    talk("'This is nice. i could get used to this")
else:
    print("your mouth feels bloated and sickly and the thought of talking makes you want to vomit")
print("ancient reptilian brain: “you're all alone, no more exes, no more hangovers, no more looks of disdain. You'll never ever have to worry about anything any more baby")
dialouge = input( "1. “Never?” 2. “Ever?” 3. “What if i like those things” 4. “Just let me play the game")
if dialouge == "1":
    talk("Never?")
elif dialouge == "2":
    talk("Ever?")
elif dialouge == "3":
    talk("What if i like those things?")
elif dialouge == "4":
    talk("Just let me play the game")
else:
    print("you remain silent")

if dialouge == "4":
    print("ancient reptilian brain: woah woah woah, slow you horses. we're not in a rush harry baby")
elif dialouge == "3":
    print("ancient reptilian brain: too bad we need to play the game.")
elif dialouge == "1" or "2":
    print("ancient reptilian brain: never ever ever baby")

print("ancient reptilian brain: besides you don't even know who you are")
talk("of course i do")
while True:
    archetype = input("i'm a Thinker: I solve my problems through logic and reasoning, but live in my own space separate from the people around me (int:5 psy:1 fys:2 mot:4)” 2. “Sensitive: I feel the streets and the people on them but am unstable (int:1 psy:5 fys:4 mot:2) 3. “Physical: I let my body do the talking. No need for me to be more smarter.(int:1 psy:2 fys:5  mot:4)” 4. “Custom: i… i don't remember")
    if archetype == "1":
        inte = 5
        psy = 1
        fys = 2
        mot = 4
        health = fys
        moral = psy
        break
    elif archetype == "2":
        inte = 1
        psy = 5
        fys = 4
        mot = 4
        health = fys
        moral = psy
        break
    elif archetype == "3":
        inte = 1
        psy = 2
        fys = 5
        mot = 4
        health = fys
        moral = psy
        break
    elif archetype == "4":
        skill_points = 12
        print("ancient reptilian brain: that's okay, we can make it up")
        print("skill points: 12")
        while True:
            try:
                skill_int = int(input("how many points do you want to put into inteligence? "))
            except:
                print("ancient reptilian brain: please harrier, now is not the time for jokes")
            else:
                    if skill_points > 0:
                        print(f"skill points: {skill_points}")
                        inte = skill_int
                        skill_points -= skill_int
                        if skill_points < 0:
                            print("ancient reptilian brain: you know you can't do all that, so don't lie to yourself")
                        else:
                            break
                    else:
                        break
        while True:
            try:
                skill_psy = int(input("how many points do you want to put into psyche? "))
            except:
                print("ancient reptilian brain: please harrier, now is not the time for jokes")
            else:
                    if skill_points > 0:
                        print(f"skill points: {skill_points}")
                        mot = skill_psy
                        skill_points -= skill_psy
                        if skill_points < 0:
                            print("ancient reptilian brain: you know you can't do all that, so don't lie to yourself")
                            skill_points += skill_psy
                        else:
                            break
                    else:
                        break
        while True:
            try:
                skill_fys = int(input("how many points do you want to put into physique? "))
            except:
                print("ancient reptilian brain: please harrier, now is not the time for jokes")
            else:
                    if skill_points > 0:
                        print(f"skill points: {skill_points}")
                        fys = skill_fys
                        skill_points -= skill_fys
                        if skill_points < 0:
                            print("ancient reptilian brain: you know you can't do all that, so don't lie to yourself")
                            skill_points += skill_fys
                        else:
                            break
                    else:
                        break
        while True:
            try:
                skill_mot = int(input("how many points do you want to put into moterics? "))
            except:
                print("ancient reptilian brain: please harrier, now is not the time for jokes")
            else:
                    if skill_points > 0:
                        print(f"skill points: {skill_points}")
                        mot = skill_mot
                        skill_points -= skill_mot
                        if skill_points < 0:
                            print("ancient reptilian brain: you know you can't do all that, so don't lie to yourself")
                            skill_points += skill_mot
                        else:
                            break
                    else:
                        break
    else:
        print("ancient reptilian brain: c'mon harry, don't give me the cold shoulder")
    health = fys
    moral = psy
    break

print("you feel your head split open in pain with your scream reaking of vomit and sour alcohol wafts out of it")
dialouge = input("1. oh god, this was a mistake.  2. kill me, just let me go back  3. ough that must have been some bender  4. AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAHHHHHHHHHHHHHHHHHHHHHHHHH")
if dialouge == "1":
    talk("oh god, this was a mistake")
elif dialouge == "2":
    talk("kill me, just let me go back")
elif dialouge == "3":
    talk("ough that must have been some bender")
elif dialouge == "4":
    talk("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAHHHHHHHHHHHHHHHHHHHHHHHHH")
else:
    print("you blink several times in confusion")
print("after your little outburst, you look around to see you are in a hotel room, a very dirty one at that. bottles, cigarette butts, and mysterious substances are everywhere. on top of that your tie is on a fan that is slowly spinning")
if fys >= 3:
    print("you should pick up a bottle and lap up that delicious nectar of the gods")
location = "room"
while True:
    if location == "room":
        actions()
        if action == "1":
            print("there is a ceiling fan, empty bottles, your bed, and the door")
            actionn = input("1. inspect the fan.   2. inspect the bottles.    3. leave.      4.screw the case. go to sleep(end game early)")
            if actionn == "1":
                if fan == True and tie == True:
                    print("the fan is on and slowly spinning, your tie slowly drifts behind it, the knot reminding you of a noose.")
                    input("1. try to get the tie. mot[9]    2.turn the fan off    3. turn on the lights")
                    if input == "1":
                        skill_checks(mot, 9)
                        if check_pass == True:
                            print("somehow you manage to perfectly get the tie down despite the moving fan")
                            inventory.append("tie")
                            tie = False
                            print("uh oh, i am out of time so looks like this is the end of the game, maybe i'll finish it someday")
                        if check_pass == False:
                            print("you jump up for the tie and completely whiff it falling flat on your back, -1 health")
                            health -= 1
                            if health == 0:
                                print("BREAKING NEWS: cop dies in tie related accident")
                                exit()
                    elif input == "2":
                        print("your reach up and pull the cable, the tie should be easier to get now")
                        fan = False
                    elif input == "3":
                        print("that was a major mistake, it feels like the sun is getting directly into your eyes and your head is being smashed with a sledgehammer")
                        health -= 1
                        if health == 0:
                            print("BREAKING NEWS: cop dies in tie related accident")
                            exit()
                elif fan == False and tie == True:
                    print("the fan is off and your tie slowly sways in the wind from an open window, it looks really ugly.")
                    input("1. try to get the tie. mot[6]    2.turn on the lights")
                    if input == "1":
                        skill_checks(mot, 6)
                        if check_pass == True:
                            print("it's much easier to get the tie now that the fan is off, you grab it and put it around your neck, it's horrific pattern on full display.")
                            print("tie: 'THIS IS A MOMENT OF GREAT IMPORTANCE, I AM THE TIE OF DESTINY, I WILL BE YOUR GUIDE THROUGH THIS WORLD OF DARKNESS AND DESPAIR BRATAN'")
                            print("you feel a sense of accomplishment, but also a sense of dread as you realize you have to wear this tie for the rest of your life")
                            inventory.append("tie")
                            tie = False
                            tie_wear = True
                            print("uh oh, i am out of time so looks like this is the end of the game, maybe i'll finish it someday")
                        if check_pass == False:
                            print("you jump up for the tie and completely whiff it falling flat on your back, -1 health")
                            health -= 1
                            if health == 0:
                                print("BREAKING NEWS: cop dies in tie related accident")
                                exit()
                    elif input == "2":
                        print("that was a major mistake, it feels like the sun is getting directly into your eyes and your head is being smashed with a sledgehammer")
                        health -= 1
                        if health == 0:
                            print("BREAKING NEWS: cop dies in tie related accident")
                            exit()
                elif fan == True and tie == False:
                    print("the fan is on and slowly spinning, your tie is around your neck.")
                    input("1. turn the fan off    2. turn on the lights")
                    if input == "1":
                        print("your reach up and pull the cable despite there being no tie to get.")
                        fan = False
                    elif input == "2":
                        print("that was a major mistake, it feels like the sun is getting directly into your eyes and your head is being smashed with a sledgehammer")
                        health -= 1
                        if health == 0:
                            print("BREAKING NEWS: cop dies in tie related accident")
                            exit()
                elif fan == False and tie == False:
                    print("the fan is off and your tie is around your neck.")
                    input("1. turn on the lights")
                    if input == "1":
                        print("that was a major mistake, it feels like the sun is getting directly into your eyes and your head is being smashed with a sledgehammer")
                        health -= 1
                        if health == 0:
                            print("BREAKING NEWS: cop dies in tie related accident")
                            exit()
            elif actionn == "2":
                if bottles == True:
                    print("there are several empty bottles on the floor, some of them are broken and some of them are full of mysterious substances")
                    input("1. pick up a bottle[int]    2. leave the bottles alone")
                    if input == "1":
                        skill_checks(inte, 3)
                        if check_pass == True:
                            print("you scan the bottles and find one that is full, not broken, and not open. you put it in your pocket for latter use")
                            alcoholl += 1
                            bottles = False
                        elif check_pass == False:
                            print("you look around and decide that the bottles are probably all empty and broken, you leave them alone")
                        print("you leave the bottles alone, but you can't help but feel like you're missing out on something")
                elif bottles == False:
                    print("there are no more bottles to drink from, you should have drank one when you had the chance")
            elif actionn == "3":
                print("you leave the room and find yourself in a hallway, there are several doors and a staircase leading down")
                location = "hallway"
            elif actionn == "4":
                print("you lie down on the bed and close your eyes, you feel a sense of peace and calm wash over you.")
                print("LAZY COP FIRED: lazy cop fired for sleeping on the job")
                exit()
            else:
                print("you can't do that right now")
        if action == "2":
            print("you open your inventory and see the following items:")
            for item in inventory:
                print(item)
                input("do you want to use any of these items? (y/n)")
                if input == "y":
                    item_use = input("which item do you want to use?")
                    if item_use in inventory:
                        if item_use == "tie":
                            print("TIE: 'WE SHOULD GO FIND A PLACE TO HIDE, I DON'T THINK THEY'RE GOING TO STOP UNTIL THEY GET US BRATAN'")
                            print("LOGIC: 'there is noone to hide from, this tie is clearly insane, we should get rid of it before it gets us killed'")
                            tie_wear = True
                        elif item_use == "bottle":
                            alcohol()
                        else:
                            print("you can't use that item right now")
                    else:
                        print("you don't have that item in your inventory")
    if location == "hallway":
        print("you are in a hallway, there are several doors a staircase leading down, and a woman smoking a cigarette she looks at you with an expression that is hard to read, but you can tell she doesn't hate you")
        print("MISS ORANJE DISCO DANCER: 'it's a pleasure, officer'")
        actions()
        if actionn == 1:
            print("there is your door, another door, a staircase leading down, and a woman smoking a cigarette")
            if actionn == "1":
                print("you inspect your door and find that it is locked, you can't get in")
#i'm ending it here. the fan is a boss because it can kill you. am i making something up because i realized that my scaled down version of a scaled down project is still too big? yep frankly i'm not sure if you will even be testing my code because it was late but i'd take anything over failing this class
