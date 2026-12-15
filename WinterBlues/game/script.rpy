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
# 1. Living room with fireplace


# 2. Snow


# 3. Roads with thick snow


# 4. Santa Claus - thinking as red and white silhouette 


# 5. For the female character (it should be mostly first person, so nothing to draw, we chilling!)


# 6. The male character (Silver hair, white James Bond's tuxedo)


# 7. A crowded restaurant (but probably with motion blur, so just an image)


# 8. Parking lot (this too will be motion blur, so just an image)


# 9. The restaurant manager (with a hint of red and white silhouette to let the players know, it is Santa in disguise)


# 10. A TV with news report happening (I think this will be motion blur as well)


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show eileen happy

    # These display lines of dialogue.

    e "You've created a new Ren'Py game."

    e "Once you add a story, pictures, and music, you can release it to the world!"

    # This ends the game.

    return
