[](A tutorial on making NPC's do things (like attack) when a character enters.)

This tutorial shows the implementation of an NPC object that responds to characters entering their location. In this example the NPC has the option to respond aggressively or not, but any actions could be triggered this way.

One could imagine using a [Script](Scripts) that is constantly checking for newcomers. This would be highly inefficient (most of the time its check would fail). Instead we handle this on-demand by using a couple of existing object hooks to inform the NPC that a Character has entered.

It is assumed that you have already know how to creat custom room and character typeclasses, please see the [Basic Game tutorial](https://github.com/evennia/evennia/wiki/Tutorial%20for%20basic%20MUSH%20like%20game) if you haven't already done this.

What we will need is the following: 

- An NPC typeclass that can react when someone enters
- A custom [Room](Objects) typeclass that can tell the NPC that someone entered
- We will also tweak our default `Character` typeclass a little. 

To begin with, we need to create an NPC typeclass.

```python
#game/gamesrc/objects/npc.py

from game.gamesrc.objects.character import Character 
class Npc(Character):
    """
    A NPC typeclass which extends the player class.
    """
    def char_entered(self, character):
        """
         A simple is_aggressive check. 
         Can be expanded upon later.
        """       
        if self.db.is_aggressive:
            self.execute_cmd("say Graaah, die %s!" % character)
        else:
            self.execute_cmd("say Greetings, %s!"% character)
```

We will define our custom `Character` typeclass below. This new `char_entered` method we will make sure to call by the room that the NPC is in when a player enters.  You'll notice that right now, the NPC merely speaks. You can expand this part as you like and trigger all sorts of effects here (like combat code, fleeing, bartering or quest-giving) as your game design dictates.

Now your room typeclass needs to have the following added:

```python
#game/gamesrc/objects/room.py

from ev import utils
from game.gamesrc.objects.character import Character
from game.gamesrc.objects.npc import Npc

    # ... inside your Room typeclass ...
    def at_object_receive(self, obj, source_location):
        if utils.inherits_from(obj, Npc): #an NPC has entered
            pass
        else:
            if utils.inherits_from(obj, Character): 
                #A PC has entered, NPC is caught above
                # cause the character to look around
                self.execute_cmd('look')
                for item in self.contents:
                    if utils.inherits_from(item, Npc): 
                        #An NPC is in the room
                        item.char_entered(obj)
```

Take particular note of the inherits at the top of this section, you'll need to ensure that they correctly point to your default Character class as well as the newly created Npc.

What this code does, is ignore other NPCs entering, then if it is a character that has entered (and not another object that may have been dropped) it will search through all the objects in it's contents.  If it finds an NPC, it will call char_entered on the NPC which we create above.

You'll also see that I have added a 'look' into this code, this is because by default, the at_object_receive is carried out before the characters at_after_move which, we will now overload.  This meant that a character entering would see the NPC perform it's actions before the 'look' command.

```python
#game/gamesrc/objects/character.py

    # inside the character class
    def at_after_move(self, source_location):
        "Default is to look around after a move 
        NOTE:  This has been moved to room.at_object_receive"
        #self.execute_cmd('look')
        pass
```

Now that's done, let's create an NPC and make it aggressive.
```
@reload
@create/drop Orc:game.gamesrc.objects.npc.Npc
```

When you enter the aggressive NPC's location, it will default to using its peaceful action.

```
Orc says, "Greetings, <your name>!"
```

Now we turn on the aggressive mode (we do it manually but it could also be triggered by some sort of AI code). 

```
@set orc/is_aggressive = True
```

Now it will perform it's aggressive action whenever a character enters.

```
Orc says, "Graaah, die, <your name>!"
```
