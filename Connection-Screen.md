[](Describes how to change the connection screen you see when first logging on.)
When you first connect to your game you are greeted by Evennia's default connection screen. It welcomes you, gives you the server version and tells you how to connect. 

    
    ==============================================================
     Welcome to Evennia, version Beta-ra4d24e8a3cab+!
    
     If you have an existing account, connect to it by typing:
          connect <username> <password>
     If you need to create an account, type (without the <>'s):
          create <username> <password>
    
     If you have spaces in your username, enclose it in quotes.
     Enter help for more info. look will re-show this screen.
    ==============================================================

Effective, but not very exciting. You will most likely want to change this to be more unique for your game. 

You can customize the connection screen easily. 

If you want to keep the default screen but just want to change the name from the default "Evennia": 

1. If you want to use the default screen but just want to change the name, you can just change the name of the server. Edit `game/settings.py` and add `SERVERNAME = "YourGameName"`.
1. [Reload](Start Stop Reload) Evennia.

If you want the ability to change the entire connection screen: 

1. Find `game/gamesrc/conf/examples/connection_screens.py`. *Copy* this module *up* one level (to `game/gamesrc/conf/`).
1. Change `game/settings.py` and add the line `CONNECTION_SCREEN_MODULE="game.gamesrc.conf.connection_screens"`. This will tell Evennia to use your newly copied module instead of the default.
1. [Reload](Start Stop Reload) Evennia. Note that if you didn't change the module, nothing should have changed.

Evennia will look into this module and locate all *globally defined strings* (only). These strings are used as the text in your connection screen and shown to the user at startup. If more than one such string/screen is defined in the module, a random screen will be picked from among those available.

Evennia's default screen is imported as `DEFAULT_SCREEN` from `src.commands.connection_screen`. Remove the import at the top or redefine `DEFAULT_SCREEN` to get rid of the default. There is a commented-out example screen in the module that you can start from. You can define and import things as normal into the module, but remember that *all* global strings will be picked up and potentially used as a connection screen. 

### Further configuration

You can also customize the [Commands](Commands) available to use while the connection screen is shown (`connect`, `create` etc). These commands are a bit special since when the screen is running the player is not yet logged in. A command is made available at the login screen by adding them to the command set specified by `settings.CMDSET_UNLOGGEDIN`. The default commands are found in `src/commands/default/unloggedin.py`. See [Commands](Commands) and the tutorial section on how to add new commands to a default command set.
