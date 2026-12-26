# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
# Characters in the game:
# 1. Female MC - Bethany Schwartz
# 2. Male Character - Harry Reading
# 3. Santa Claus - Making special appearances when necessary.

define b = Character('Bethany', color='#e93b01')
define h = Character('Harry', color='#46a3fb', image="harry")
define s = Character('Santa', color='#6ae307')
define m = Character("Manager S", color="#6ae307")



#declaring a variable
default dmg_effect = 0
default persistent.good_ending = False
default persistent.bad_ending = False

#default sshake = Shake((0, 0, 0, 0), 1.0, dist=15)

## adding images I will put list of images that must be in the game (I think I have to draw a lot)
image fireplace:
    "fire1.png"
    0.4
    "fire2.png"
    0.4
    repeat 

image bg_lr:
    "bg_test_lr.png"

image news:
    "news.png"

image santa:
    "santa_1.png"

image parkingLot:
    "ParkingLot.png"

image resto:
    "restaurant.png"


#this is the snow stuff
image snow = Fixed(
    SnowBlossom("images/snow1.png", count=90, border=20, xspeed=(10,35), yspeed=(35, 70), fast=True),
    SnowBlossom("images/snow2.png", count=30, border=20, xspeed=(25,70), yspeed=(110, 170), fast=True)
)

#this is for adding life to the living room place

image firelight = Solid("#ff9a3c")

transform fire_flicker:
    blend "add"
    alpha 0.0
    block:
        linear 0.4 alpha 0.18
        linear 0.25 alpha 0.08
        linear 0.5 alpha 0.12
        linear 0.35 alpha 0.12
        repeat

transform move_to_center:
    yalign -1.0
    linear 1.0 yalign 0.5
    xalign 0.5

label day_card(txt):
    scene black with fade
    centered "{size=70}[txt]{/size}"
    return


# The game starts here.

label start:

    call day_card("24th December\n{size=40}Christmas Eve{/size}") from _call_day_card
    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg_lr with fade
    show fireplace
    show firelight at fire_flicker
    play music "livingroom.ogg"

    #TODO maybe add some fire crackling sound and some jazz music going.
    play sound "fireplace.ogg" volume 0.7 loop
    "You were sitting near the fireplace, basking that warm fire."
    "As you were skimming through the book that you have been postponing for a while, you realize something"
    "You get sad from that realization."
    "YOU ARE ALONE!!! ALL YOUR FRIENDS ARE OUT THERE WITH THEIR PARTNERS."
    "LEAVING YOU ALONE!!"
    "And you don't know why. So you stood up, put the out the fire and start to make your way to your bed."
    hide fireplace
    hide firelight
    stop sound

    # TODO this would be funny if the music keeps going during this thing even if the fire crankling goes out.
    "As you were about to set off, a loud {b}THUD{/b} sound came above you." with vpunch

    "It was coming from the fireplace..."

    "You were a bit scared..."

    "Suddenly a red and white figure falls and lands on top of the fireplace."

    "YYYAAAAAAAA OUUUUUCCCCCHHHHHHH!!!!!!!!" with hpunch # add a screen shake effect

    "The figure screamed and started dusting itself off."

    "You just stood there... figuring out who is it??"

    # This ends the game.
    

    jump start_menu


label start_menu:

    menu: 
        b "Who is it, at this hour of the night"

        "The Orange Guy":
            #show trump with pointing fingers at you
            show theorangeguy with moveinbottom
            "Hello young lady, You know me very well."
            #make trump do the 6 7 meme gesture
            "I'm a 67th president of the United States of Maralago"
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
            hide theorangeguy
            jump start_menu

        "Mickey Mouse apparently":
            #show Mickey Mouse
            show mickey at truecenter
            "Ha Haaaa, fuck you... you really thought I would be that dumb to make a shitty entrance."
            "Yes, I am that dumb..."
            "Well it was nice meeting you again, ever since you brought back my species, thanks to your technology."
            "Anyways see yaaaa."
            "Gonna go back to Clubhouse, No diddy. ha haaaaaaaaa...."
            #hide mickey mouse
            hide mickey
            jump start_menu

        "Santa...":
            show santa with moveinbottom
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

            "WHO MIGHT BE THIS GUY?? You are nervous and excited at the same time."
            "Excited cause its Santa himself setting you up with a date, but nervous because you don't know how that guy will be or what would happen."
            
            "Before you leave Santa says something..."
            s "Don't worry about the reservation. Let's just say I pulled some strings to get you a VIP table and whatever you order will be on the house."
            s "Expect warm welcome from our dearest managers."

            #hide santa
            hide santa
            jump day_25

    #hide every sprite or images to reset the screen for next day.

    jump start_menu
        


label day_25:

    call day_card("25th December\n{size=40}C̷h̷r̷i̷s̷t̷m̷a̷s̷  THE BIG DATE!!{/size}") from _call_day_card_1
    #show open roads (image with motion blur probably)
    show snowroad with fade
    show snow
    "You are on your way to the date."
    "You follow the GPS to the location Santa selected."
    "Even though the city roads were filled with thick snow, you try your best to arrive there on time."
    "You put on the best dress. You put on the best makeup. To elevate the beauty."
    "This is your chance. Maybe your last chance. It is either make it or break it."
    "{b}'I might on a good spot since I'm looking the part of being on a big date.'{/b} You thought."
    hide snowroad with dissolve
    # TODO switch the scene to a random parking spot (image with motion blur probably)
    scene parkingLot with fade
    stop music
    "As you reached to the parking spot, someone else swooshed beside you and took it."
    "Frustrated, you got out of car and darted your eyes on the person responsible for it."
    "It was a guy, tall, silver hair, pale white skin."
    b "Utterly British."
    #show harry at truecenter
    show harry looking at truecenter
    "You say it to yourself."
    "He is wearing a white tuxedo, almost mimicking the Bond's fashion."
    "He was a big tennis player. Rookie. Numerous Championship Titles in his name."
    "But he grew quite arrogant. He became rude to everyone. Something happened 5 years ago to him."
    "You heard about it in the news."

    # TODO show harry sprite 
    h speaking "Hey it is your fault to be so slow."
    "He mocked."
    h speaking "The days of the turtle are gone, the rabbits are gonna rule the world."
    b "You speaking like you're one of those Playboy bunnies.."
    "This threw him off"
    h speaking "Now shoo away, look somewhere else. This spot is mine."
    #hide harry sprite
    hide harry

    "You get even more frustrated with a unique mantle piece you just came across."
    "But you calm yourself, cause Big S set you up a date."
    "You reversed your car and start looking for parking spot."
    show parkingLot with pixellate
    "You had to be quick cause it was getting late for your date."
    "'Shit it rhymes', you thought again."
    "Luckily you do find one, but is quite far from the front entrance of the restaurant."

    b "It is fine, I just have to walk from here to there, CAREFULLY. remind me not to skate on ice with heels."
    #hide parkingLot with dissolve


    scene resto with fade
    play sound "resto.ogg" volume 0.6 loop
    "As you approach the restaurant, the tension keeps rising."
    "WHO WILL BE THIS GUY? HOW IS HE GONNA LOOK LIKE?"
    "It keeps troubling you, but you constantly assure yourself that it might be a good guy."

    # TODO add the restaurant image with people chattering sound effect = DONE
    # TODO make a manager silhouette image with a hint of red, white and green I believe
    "At the entrance, you tell the manager about the table number and leads you to your table..."
    "Much to your surprise, the guy you met earlier at the parking lot is sitting at your table."

    #show harry at truecenter
    "Same guy, silver hair, white Bond tuxedo, distinguishly British."
    show harry looking 
    "He looked at you, with a shock in his eye like he just witness something horrifying."
    "You too do the same reaction as him. You both stood up staring at each other for a good minute."
    b "YOU!!!"
    h shocked "YOU!!!"

    b "What are you doing here? Why are you sitting at my table? This is my table, I have date today."
    h speaking "I should be the one asking. I'm here too for my date with a beaut."

    b "Yeah keep dreaming about it. No girl will pay attention to you."

    #this is where the manager comes in, show the manager with fade
    "The manager of the restaurant rushes to check what the ruckus is all about. He looks through his registry and..."
    "apparently you both are each other's date."

    b "THIS GUY!!!"
    h "THIS WOMAN!!!"

    "The manager chuckles.."
    m "Well it is up to you guys to act like adults."
    m "Sort this out yourself. (laughs)"
    "This leaves and now you both sit down at the table, darting at each other's eyes with nothing but anger and hatred."

    "While you guys are plotting how to take the hatred to the next level."
    "The manager thinks to himself..."
    m "This will teach both of them a lesson, how to be humble and let go of their ego..."


    "So now you both still look at each other.."
    "Silence among you two.."
    "Everyone is having their dinner except you two.."

    "To break the ice, both open their mouth to say something"

    b "...."
    h "...."

    h "You go first."
    b "Well since you insist. Hey that rhymes again."
    b "So what do you do, beside taking other people's parking spot?"

    "He shrugs"
    h "I don't know if you live under a rock or dont' watch the news, I'm quite a big name in this world."
    h "People recognise me instantly wherever I go."
    # TODO show Harry with a smug face

    b "Oh yeah. Wanna test this theory??"
    h "What?"
    b "Let's see..."
    show harry looking
    "You go to a random couple's table and ask them, pointing at him, if they can recognise who he is."
    "Much to your suprise, they instantly recognised you and they started congratulating you for a milestone in science."
    "They tell you how much their daughters are inspired by you."
    "You thank them and go back to your table."

    h speaking "So what do you think??"
    b "No actually, they don't know who you are."
    #show harry with a frown look


    menu:
        h "Who are you?? Assistant to some random CEO??"

        "No, the CEO herself":
            h "woah, woah, woah, CEO. Why?? What?? How??"
            $ dmg_effect += 1
            h "I am talking to a CEO." with vpunch
            "He starts getting restless."

        "Yeah, something like that":
            h "Just what I thought."
            

        
    b "Now I don't know if you live under a rock or something, I'm the CEO of a big bio-tech company."
    b "We are researching on DNA cloning, genetic engineering and a top 5 leading females in STEM and Forbes 50 under 50 is sitting right in front of you."
    b "Let's just say, goverment is paying me for my job. I don't have to rely on ads or sponsors to fill the pocket."

    #show harry with big eyes, like a shocked look
    h shocked "Woah. Woah. Woah. This hurts, it is going in my latest entry of my journal before sleeping."

    menu:
        h "{b}Dear diary, a random lady claiming to be a CEO started acting hostile towards me on our date,s all I did was taking her parking spot.{/b}"

        "Maybe add something additional as well":
            b "Maybe an additional entry to your journal: Oh I couldn't stand this woman, she is way above my league. I can't try my luck." with vpunch
            #add like +2 dmg effect
            $ dmg_effect += 2 

        "Yeah keep doing that...":
            b "Yeah keep doing that and never focus on your tennis career." with hpunch
            #add like +1 dmg effect
            $ dmg_effect += 1 


    "He is speechless right now.."
    "He still can't believe he is actually on a date with a CEO.."  

    "The waiter comes to your table to get your order."
    h "Can I have a glass of Apple Cider?"

    "'That is weird' you think."
    "'Apple Cider?? we are in a big restaurant, surrounded by expensive wines and on top of that everything we order is on the house.'"
    "'And all he asks for is an apple cider?? APPLE CIDER!!!! WHAT A CHEAPSKATE."

    menu:
        h "Do you mind if I get an apple cider?"

        "Yes I do..." if dmg_effect >= 3:
            b "What kind of cheapskate are you??" with vpunch
            "He looks at you confused..."
            b "You are in such a big restaurant and all you order is this apple cider." with vpunch
            jump bad_ending

        
            
        "Oh no no...":
            #this is the path to good or neutral ending
            "He notices your confusion and clear the air."
            h "I don't drink alcohol."
            h "I'm actually quitting it, cause it ruined my tennis career and my relationships and it threw me into rock bottom."
            h "Apple cider is something I really like. Its a sode and tastes like apple."

    
    show harry smiling
    "Even thought you were digusted at first, you catch him smiling."
    "He shakes his head and goes back to his usual cold, nonchalant act."

    menu:
        "So tell me more about yourself":
            b "So tell me more about yourself, besides stealing parking spots."
            h "Will you stop bringing that up?? (chuckles)"
            b "I mean I could sue you, but the main point would be, will you have enough money to cover the legal cost?"
            "He chokes on his drink."
            

        "Order some food":
            "You order some food and it arrives quite earlier than usual."
            "After looking at your exquisite option, he does the same and eat it."


    "As you guys are having a feast..."
    "He wipes his mouth.."

    menu:
        h "So what do you guys actually do in the bio-tech firm?"

        "You know, the usuals":
            b "You know the usuals. We find something, we research on it."
            b "The government fund us and we continue working on it despite we are tired."
            h shocked"Oh wow, didn't know this much goes into it. Do you guys have any lab tests going or anything like that?"
            b "No unfortunately, right now we are jobless, I mean not jobless jobless. More like we don't know what to research on right now."
            b "If something struck in someone's mind, then we proceed to do it."

        "Sorry...":
            b "Sorry it is a government secret, can't say much about it."
            h speaking"Yeah I understand, when you're working on something big, you have a lot on your shoulders.."
            h "Almost more to give but less to show to the public. No worries about it."


    menu:
        "Ask further about the tennis?":
            jump good_ending

        "......":
            jump neutral_ending

    return



label bad_ending:

    
    b "What happened to your big egoistic attitude of being a major tennis player or is that all gone cause haven't achieved any title for the last 5 years."
    b "You fucking suck, dude..."
    "He gasped..."
    "He was getting furious."
    #"The manager too..."

    # TODO stop all the chattering and all, just need the player to focus on what is happening between these two
    h shocked "Oh yeah, since you wanna bring up what's happening with me for the past 5 years, why don't we fact check about you??"
    h "What about those illegal human trials you did where company killed almost 25 of the patients or your {b}GUINEA PIGS{/b} trying to clone a human. "
    h "Huh..."
    h "Do you have any drop of humanity left in you??"
    h "Or all you want is title, recognition and big name being this so called leading lady of STEM."
    h "Every kid going on saying, look I want to be just like her. Not looking at the reality that you are a bloody murderer."
    h speaking "HOW THE HELL DO YOU EVEN SLEEP AT NIGHT???"

    "You don't believe what he just said."
    "You hate to admit it, but it was actually the truth."
    scene black with fade
    call day_card("{size=36}The plot thickens..{/size}") from _call_day_card_2
    "5 years ago, after successful trial on cloning various species of animals even mythicals.."
    "You pulled some strings under the table to approve the test of cloning humans since none of the private investors were ready for it."
    "It was devastating to watch, even for you as well."
    "And yes, you couldn't sleep at night."

    "That's reason you couldn't sleep last night..."
    #maybe cue some random screams in the background, but low volume, don't wanna send our players in heaven
    play sound "badending_scream.ogg" volume 0.5
    "The bloodbath of those 25 patients, those screams, they still echo in your ears."

    # TODO shift the scene to the restaurant
    scene resto with fade
    "You both get off the table."
    "He just throws his chair aside and before leaving..."
    h "I hope you find peace with yourself and atone for your crimes."
    h "Because my dad was one of them in your petty little science experiment."

    "This shocks you even more..."
    "You just couldn't bear this much anymore..."
    
    # shift the scene to the parking lot
    "He cries and goes back to that parking spot."
    hide harry
    "That same parking spot where you just had a really funny banter, but now it turned into something you couldn't face it."
    "The manager observes the situation from a distance."
    "He couldn't believe what just happened..."
    "Heck, he couldn't believe what her dearest Bethany was doing on all those years."
    m "You could've told me..."
    "You, still in shock, look at the manager and it is Santa in disguise."
    "He looks disappointed. On this situation, on you, on himself."
    s "Maybe I should'nt have done this. Why kiddooo!!"
    s "25 of them died just so you could get recognition.."
    s "Why kiddo, just why..."
    "You tried to open your mouth, to say something."
    "But words just couldn't come out."
    "'I'm really sorry Santa' you said faintly."
    #hide the parking lot 


    "Few days later..."

    # TODO add a news placeholder image in the scene
    #now the scene shifts to a random TV news being played
    show news with fade
    "Welcome to Good Morning 7/11 and on today's headline..."
    "A famous tennis player found dead in an accident."
    "Forensics are claiming that he was intoxicated while driving at high speed."
    "Because it seems that the crash happened quite late at night."
    "Lost his grip, and the crash sent him off flying from his windshield."
    "His name was Harry Reading."
    "His sister said that after coming back home on Christmas, something happened to him"
    "Sister: 'It changed him, he just couldn't cope it, he went back to heavy drinking and didn't even showed to the tennis practice.'"
    "This year was supposed to be his comeback from his massive break after passing of his parents 5 years ago."

    "You listen closely to the news and it was the same guy you met on the date."
    "You just stood there, again, frozen up. But this time instead of anger, it was shame and hatred to yourself."
    hide news

    scene black with fade
    "You cleaned up, got ready, went straight to your office."
    "Your assistant brought some paperwork for you, but you ignored them."
    b "Julia, can you prepare a press meeting?"
    "Right now?"
    b "YES, RIGHT NOW!!!!"
    "You were ready to atone for your crime which took place 5 years ago."
    "It was crowded. They were surprised as to why would someone call an emergency press meeting."
    b "I would like to say something..."
    b "Something that happened five years ago..."

    "You told everything."
    "You knew this would sabotage your career, your reputation, your credibility among your friends, even your friendship with Papa S."
    "But at least you felt like what you did was right..."
    "So he could forgive you..."
    
    #scene black with fade
    centered "{i}ENDING 2: SANTA FAILED, BIG PLOT TWIST.{/i}"

    return

label good_ending:

    b "Tell me more about this tennis journey of yours."
    b "How did this happened? What urged you to get into tennis in the first place?"

    play sound "resto.ogg" volume 0.5 loop

    "He straighten himself, sitting straight. Its like he was preparing you for a journey."

    show harry blushing
    h "So I wasn't keen on becoming a tennis player."
    h "I always wanted to be an astrophysicist, space, outer earth species and galactic stuff interests me a lot."
    h "But my parents didn't had enough money to fund my tuition and no one was ready to give me a scholarship since I come from a different background, you know immigrants and all that stuff."
    h "But then I saw some lads playing this sport with something on their hand and hitting the ball with it."
    h "I really enjoyed it like it was chaotic but in a very controlled environment."
    h "I could see them doing this slicing motion with their racquets like it was trying to cut through air or something"
    h "and then that slicing motion makes the ball spin one side, but after the bounce it goes in a different direction."
    h "That was the single coolest thing I have ever watched in my entire life."
    h "The lads playing saw me watching them, so they called me on the tennis court."
    h "I was a bit scared at first but then there was this voice. I went there and I asked them"
    h "about this slicing motion they did and why would they do like that."
    h "They taught me everything about the basics of tennis. At that time I learned that this sport is called Tennis."
    h "They said the reason they got into tennis is same as mine: Chaotic but in a controlled environment."
    h "And after that I kept practicing, kept showing up on the court and those lads were very supportive."
    h "And unknowingly put my name on one of the local tournaments."
    h "I told them that I don't have shoes or a racquet to begin with."
    h "They gave the same racquet they used to teach me tennis for the first time."
    h "But it was quite lighter than the previous one, almost like I'm holding a knife, easy to make that slicing motion."
    h "And guess what I did well. A little too well."

    "As he was explaining about his upbringings, you continute to sense that he is becoming more and more open"
    "like the fake nonchalant act that he was putting up in the parking lot is slowly melting away."
    "You are starting to like him..."

    "He proceeds..."
    #show harry but with sad face looking somewhere else 
    h "But then, something happened 5 years ago, I lost my mum and dad, and the pain was so devastating"
    h "I resort to alcohol and drugs to numb it, but it derailed by tennis career."
    h "Luckily my sister came in to pull me out of the dirt and get me back in shape."
    h "So yeah, I'm gonna make a comeback at tennis..."
    h "I know I won't be able to play as well as I did the first time, but it will be good for me personally"
    h "knowing I'm back in tennis and will continue but this time with a new mindset and approach."


    h "That is enough rambling from my side.."
    h "Tell me more about yours"
    h "How did you get into this bio-tech and start your own company?"
    h "Because I have heard like it is genuinely harder to start a bio-tech company than a normal tech company."
    h "But still your own bio-tech company, do you even know how cool it sounds??"

    "You notice a child-like innocence like he wants to know the real you, not the CEO-you, the real you-you."
    "what make you -> YOU!!!"

    "You hesitate at first, but eventually give in and tell about yourself to him about your upbringing in quite a STEM-filed family."
    "You explain your mother was a doctor and your dad was a computer scientist and lo and behold, you happened to excel at both fields"
    "which specialises in biotechnology. You told him about this voice and this red and white silhouette encouraging you"
    "to apply in certain colleges cause it would guarantee her to become who she is now."

    "Harry was in shock.."
    #yes show harry with a shocked face with hpunch
    h looking "Wait I too remember the same thing happening to me when I was looking through the net,"
    h "watching them play tennis. There was this voice coming from a red and white silhouette"
    h "Telling me to go approach them, ask them about this sport and learn it."

    "You both were in awe because you both came across the same red and white silhouette who encouraged you both to pursue your destined profession."

    h "Wait so you're telling me Santa came to your house when you were applying for biotech-related colleges?"
    b "And you are telling me Santa came to you when you were observing how they play tennis?"

    h shocked "Wait, did you get any message or sign or did someone came into your house last night like around 11:55pm sharp?"
    b "Yeah, something like that, I didn't look at the time, but yeah that same red and white silhouette telling me he set up a date for me..."
    "......."
    "........"
    "........."

    # TODO you both point at each other but this time in a happy way
    b "WITH YOU??!!??!!??" with hpunch
    h shocked "WITH YOU??!!??!!??" with hpunch

    h smiling"What he came to your house?? Mayne he just send me a text from an unknown number"
    h "Why didn't he come talk to me. I was missing him so bad"

    #show harry laughing
    "You both laugh at your situation and reach the conclusion that Santa set you guys on a date."
    h "Man after all these years, now I knew where I went wrong and I will fix this."
    b "Same, all these years and we forget about ourselves when trying to achieve something."

    "Just as you guys realized what was happening, the manager shows up."
    "He asks you to leave the restaurant. It threw both you off, like what do you mean leave the restaurant."

    h "Wanna leave this place and go outside and walk on snow?? I know how to build a snowman."
    b "Oh yessss, sureeee. I always wanted to learn how to make a good snowman."

    "As you guys preparing to leave the restaurant, the manager catches up to you."
    "You both looked at him..."

    "The manager reveals his true self...."
    "It was Santa himself, cheering..."
    s "HO HO HO, WELL DONE KIDDDOOOOO!!!!"
    "The same voice, that same red and white silhouette, you both overjoyed and asked about him."

    s "I have been looking at you closely this whole time and saw how you both started to get easy on each other and try to learn to appreciate little things."
    s "It was hard for me to watch my childrean forget where they came from and having too much pride, to the point you forgot who you were to begin with."

    s "So I took the matter into my own hands and set you both on a blind date. To see how you navigate through this and learn to appreciate."

    s "You guys should've figure out when I said 'It is up to you guys to act like adults, you guys have to sort it out yourself' weird you didn't catch on."

    "You both looked at each other and gave an embarrassing look."
    "But Santa was happy, you both were happy."

    h "Would you like to build a snowman??"
    b "From up and above the stars??"

    h "Will you help me build a snowman forever??"
    b "Yes....."

    "you both rush to the nearest park whilst snowing.."

    #the santa look at the camera, same as Michael Scott in the final episode of The Office
    s "It is like your childrean grew up and now gonna spend rest of their lives with each other.."
    s "ahh that came out wrong.."



    "Few months later.."

    # TODO add a news image, same one but in a good way I believe
    #show the news tv image
    show news with fade
    "Good morning this is 7/11 coming with today's headline:"
    "Harry Reading, a rookie sensation with Championship title in his bag at young age,"
    "finally made his comeback after 5 years."
    "His track record went off due to personal circumstances. Luckily his sister and his lady luck helped him get his head straight in the game."
    "His lady luck is none other than Bethany: the CEO of big bio-tech company leading to alter the reality of mankind in aid to prevent early deaths."
    "She is also actively researching on a certain cloning technology, but that's the only news we got so far.."

    "Thank you so much for staying and we will take our leave..."
    hide news

    scene black
    "THANK YOU SO MUCH FOR PLAYING!!!"

    "Art, Producer, Director - Rainy"
    "Writer, Programmer, Sound - Euphorus"

    return


label neutral_ending:

    #just dim the audio of restaurant and just silence
    "You guys kept quiet for a very long time"
    "You wanted to say something more but afraid..."
    "He too, but couldn't"
    "After looking at each other's plates.."
    "you guys said your goodbyes, nothing happened."
    #show harry standing and his right hand up
    #show harry with his back turning towards the camera and 
    #hide harry with fade
    "It was just neutral."
    "Like it was supposed to be something big, you both seem to just drop the ball right there."
    "Maybe you should've said something, break the ice."
    "He could've done the same, but it just went nowhere."

    centered "{i}ENDING 3: NOTHING HAPPENED{/i}"

    return