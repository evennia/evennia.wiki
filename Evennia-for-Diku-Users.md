[](Introduction of Evennia for users of the Diku codebase)

Evennia represents a learning curve for those who used to code on [Diku](https://en.wikipedia.org/wiki/DikuMUD) type MUDs. The main reason for this learning curve is because you will have to get rid of C programming habits. Once you have hurdled the transition you will be welcomed by a game engine that allows you to spend more time programming the features of your game than trying to fix the bugs that got created by fixing other bugs. All the experienced Diku Coders will occasionally have flashbacks of memory leaks and random crashes that can be easily avoided in Evennia because of Pythons wonderful error catching system.

### Core Differences

The biggest and main difference between Evennia and any other major mud codebase is that Evennia is written purely in Python, and because Python is an interpreted language if anything doesn't go right in-game it normally doesn't bring the whole mud down. Unlike C favoured muds, even the most minor of bugs can bring an entire game to a standstill. Evennia has all game data is stored in a SQL database, as opposed to, Vanilla Diku type engines save everything in flat files which limits the potential of many extended features. 


### Some Familiar Things

Diku expresses the character object referenced normally by:

`struct char ch*` then all character-related fields can be accessed by `ch->`. In Evennia, one must pay attention to what object you are using, and when you are accessing another through back-handling, that you are accessing the right object. In Diku C, accessing character object is normally done by:

```
/* creating pointer of both character and room struct */

void(struct char ch*, struct room room*){
    int dam;
    if (ROOM_FLAGGED(room, ROOM_LAVA)){
        dam = 100
        ch->damage_taken = dam
    };
};
```

As an example for creating Commands in Evennia via the `from evennia import Command` the character object that calls the command is denoted by a class property as `self.caller`. In this example `self.caller` is essentially the 'object' that has called the Command, but most of the time it is a Player object. For a more familiar Diku feel, create a variable that becomes the player object as:

```
#mygame/commands/command.py

from evennia import Command

class CmdMyCmd(Command):
    """
    This is a Command Evennia Object
    """
    
    [...]

    def func(self):
        ch = self.caller
        # then you can access the player object directly by using the familiar ch.
        ch.msg("...")
        player_name = ch.name
        race = ch.db.race

```

As mentioned above, care must be taken what specific object you are working with. If focused on a room object and you need to access the player object:

```
#mygame/typeclasses/room.py

from evennia import DefaultRoom

class MyRoom(DefaultRoom):
    [...]

    def is_player_object(self):
        # a test to see if object is a player
        [...]

    def myMethod(self):
        #self.caller would not make any sense, since self refers to the object of 'DefaultRoom'
        # you must find the character obj first:
        for ch in self.contents:
            if ch = self.is_player_object():
                # now you can access the player object with ch:
                player_name = ch.name
                race = ch.db.race
```


## Emulating Evennia to Look and Feel Like A Diku/ROM

To emulate a Diku Mud on Evennia some work has to be done before hand. Since no data 




