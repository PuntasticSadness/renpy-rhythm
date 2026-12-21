define e = Character("Ethan")
define v = Character("Vince")
define l = Character("Lauren")




# define the song titles and their files
init python:
    # must be persistent to be able to record the scores
    # after adding new songs, please remember to delete the persistent data

    rhythm_game_songs = [
    Song('Choose Me', 'audio/ChooseME.mp3', 'audio/ChooseME.beatmap.txt'),
    ]

    # # init
    # if persistent.rhythm_game_high_scores:
    #     for song in songs:
    #         if not song in persistent.rhythm_game_high_scores:
    #             persistent.rhythm_game_high_scores[song] = (0, 0)

# map song name to high scores
default persistent.rhythm_game_high_scores = {
    song.name: (0, 0) for song in rhythm_game_songs
}

# the song that the player chooses to play, set in `choose_song_screen` below
default selected_song = None


label start:
    scene bg room
    show ethan neutral at left:
        zoom 0.45

    e "Man I'm so excited to go to this Pokemon rave"

    show lauren neutral at right:
        zoom 0.25

    l "Right?? I can't believe we won the ticket war!"

    e "Yeah we should probaboly head there early to get a good view"

    l "Sounds good! I'll drive!"

    hide ethan
    hide lauren
    scene bg outside

    "A drive later"
    scene bg rave

    show ethan w lauren at center:
        zoom 0.40
        

    e "Wow it's pretty crowded. I wonder if we're going to run into anyone we know"

    show vince happy at right:
        zoom 0.35

    v "Oh my god Ethan??"

    e "Huh? Vince...?"

    hide ethan
    hide vince
    show ethan w vince at left:
        zoom 0.60

    v "What are you doing here babe?"

    show lauren neutral at right:
        zoom 0.25

    l "Umm Ethan what the hell is this?"

    hide ethan
    show vince w ethan2 at center:
        zoom .45

    v "What do you think you're doing with my man?"
    
    l "YOUR MAN?"

    hide vince
    show vince w ethan at center:
        zoom 0.45

    e "I can explain-"


    l "Explain what? That you're a cheater?"

    hide vince
    show vince w ethan2 at center:
        zoom .45

    v "Let's be honest, he hasn't been yours since he stepped into Splash"

    l "Oh whatever! Ethan you have to choose"

    hide vince
    show vince w ethan2 at center:
        zoom 0.45

    e "Choose?"

    v "Who do you want as a rave bae?"

    v "Me?"

    hide Vince
    show vince w ethan at center:
        zoom .45

    v "or Lauren"

    hide Vince 
    hide Lauren 

    window hide
    call rhythm_game_entry_label
    
    show ethan laurenvince at center:
        zoom .40

    e "Why choose one when I can get both?"

    return

# a simpler way to launch the minigame 
label test:
    e "Welcome to the Ren'Py Rhythm Game! Ready for a challenge?"
    window hide
    $ quick_menu = False

    # avoid rolling back and losing chess game state
    $ renpy.block_rollback()

    $ song = Song('Isolation', 'audio/Isolation.mp3', 'audio/Isolation.beatmap.txt', beatmap_stride=2)
    $ rhythm_game_displayable = RhythmGameDisplayable(song)
    call screen rhythm_game(rhythm_game_displayable)

    # avoid rolling back and entering the chess game again
    $ renpy.block_rollback()

    # restore rollback from this point on
    $ renpy.checkpoint()

    $ quick_menu = True
    window show

    return