# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
# Characters in the game:
# 1. Female MC - Bethany Schwartz
# 2. Male Character - Harry Reading
# 3. Santa Claus - Making special appearances when necessary.

define b = Character('Bethany', color='#e93b01')
define h = Character('Harry', color='#46a3fb')
define s = Character('Santa', color='#ffffff')

## adding images I will put list of images that must be in the game (I think I have to draw a lot)


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    "You were sitting near the fireplace, basking that warm fire."

    "As you were skimming through the book that you have been postponing for a while, you realize something"

    "You get sad from that realization."

    "YOU ARE ALONE!!! ALL YOUR FRIENDS ARE OUT THERE WITH THEIR PARTNERS."

    "LEAVING YOU ALONE!!"

    "And you don't know why. So you stood up, put the out the fire and start to make your way to your bed."

    "As you were about to set off, a loud {b}THUD{/b} sound came above you."

    "It was coming from the fireplace..."

    "You were a bit scared..."

    "Suddenly a red and white figure falls and lands on top of the fireplace."

    "YYYAAAAAAAA OUUUUUCCCCCHHHHHHH!!!!!!!!" # add a screen shake effect

    "The figure screamed and started dusting itself off."

    "You just stood there... figuring out who is it??"

    # This ends the game.

    jump start_menu


label start_menu:

    menu: 
        b "Who is it, at this hour of the night"

        "The Orange Guy":
            #show trump with pointing fingers at you
            "Hello young lady, You know me very well."
            #make trump do the 6 7 meme gesture
            "I'm a 67th president of the United States of Marlago"
            #then go back to the usual pointing at you
            "I have heard about you and your company, very nice, very good"
            "Thank you for your service"
            b "Thanks Mr. President, it's an honor..."
            "And I also want to thank you for creating more clones of me."
            "So I could stay back home and keep enjoying grilled cheese and McDonalds Sprite."
            b "NO MR.PRESIDENT, NOT THE MCDONALDS SPRITEEEEEE......."
            b "YOU WILL DIEEEEE.... THAT'S WHAT HAPPENED TO ONE OF PICOLO'S FAMILY MEMBER...."
            "I don't care, and I won't care. I will have it anyways."
            "Bye byee..."
            #hide trump
            jump start_menu

        "Mickey Mouse apparently":
            #show Mickey Mouse
            "Ha Haaaa, fuck you... you really thought I would be that dumb to make a shitty entrance."
            "Yes, I am that dumb..."
            "Well it was nice meeting you again, ever since you brought back my species, thanks to your technology."
            "Anyways see yaaaa."
            "Gonna go back to Clubhouse, No diddy. ha haaaaaaaaa...."
            #hide mickey mouse
            jump start_menu

        "Santa...":
            s "HO HO HO, MERRY CHRISTMAS KIDDO!! HOW HAVE YOU BEEN??"
            s "LAST TIME WE MET, YOU WERE BUSY APPLYING FOR COLLEGES, WALKING IN YOUR PARENT'S STEPS."
            s "NOW LOOK AT YOU, ALL GROWN UP."
            b "Yeah, I knew it was you as soon as I smelled candy cane. How are you doing Papa S?"
            s "Ahhh you know kiddo, the usual 24 hour shift, getting gifts and taking care of my elves and my ride."
            s "But I see sadness in your eyes and I know why, so here's a christmas gift from your dearest Papa S."
            s "A DATE!!!"
            b "Say what!?!?"
            s "A date. I set you up a date with someone who is almost like you."
            b "Woah, woah, woah...."
            b "WOAHHHHHH, WOAHHHH WHAT THE......."
            s "Now now, don't trip and fall out of excitement or else you won't be able to go tomorrow."
            b "IT IS TOMORROW??? YIIIPPPPEEEEE"
            "You just can't hold it in you. Its like all the worries for finding the right partner is gone."
            "Because the Big S himself set you up with a guy."
            #hide santa
            jump day_25

    #hide every sprite or images to reset the screen for next day.

    jump start_menu
        


label day_25:

    jump neutral_ending



label bad_ending:

    return

label good_ending:

    return


label neutral_ending:

    return