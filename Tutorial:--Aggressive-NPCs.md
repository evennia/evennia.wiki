[](A tutorial on making NPC's do things (like attack) when a character enters.)

This tutorial shows a few small additions that can be made to make NPC's aggressive or do other things when a character enters the same location.

Instead of having each NPC running a script which is constantly on the lookout for a Character, it instead uses a couple of existing hooks to have the NPC informed when a Character enters.

It is assumed that you have already created custom room and character typeclasses, please see [Tutorial: Basic Game](https://github.com/evennia/evennia/wiki/Tutorial%20for%20basic%20MUSH%20like%20game) if you haven't already done this.

To begin with, we need to create an NPC typeclass

```python
#game/gamesrc/objects/npc.py

from game.gamesrc.objects.character import Character as PlayerCharacter

class Npc(PlayerCharacter):
    """
    A NPC typeclass which extends the player class.
    """
    def char_entered(self, character):
        #simple "is_aggressive check"  Can be expanded upon later
        if self.db.is_aggressive:
            self.execute_cmd("say Graaaaah, die %s" % character)
        else:
            self.execute_cmd("say Greetings %s"% character)
```
The NPC's char_entered is called by the room that the NPC is in when a player enters.  You'll notice that right now, the NPC merely speaks, it is expected that you will modify this behaviour as appropriate for your needs.

Now your room typeclass needs to have the following added:

```python
#game/gamesrc/objects/room.py

from ev import utils
from game.gamesrc.objects.character import Character
from game.gamesrc.objects.npc import Npc

    def at_object_receive(self, obj, source_location):
        if utils.inherits_from(obj, Npc): #an NPC has entered
            pass
        else:
            if utils.inherits_from(obj, Character): 
                #A PC has entered, NPC is caught above and should not get here
                self.execute_cmd('look')
                already_here = self.contents
                for item in already_here:
                    if utils.inherits_from(item, Npc): 
                        #An NPC is in the room
                        item.char_entered(obj)
```

Take particular note of the inherits at the top of this section, you'll need to ensure that they correctly point to your DefaultCharacter class as well as the newly created Npc.

What this code does, is ignore other NPCs entering, then if it is a character that has entered (and not another object that may have been dropped) it will search through all the objects in it's contents.  If it finds an NPC, it will call char_entered on the NPC which we create above.

You'll also see that I have added a 'look' into this code, this is because by default, the at_object_receive is carried out before the characters at_after_move which, we will now overload.  This meant that a character entering would see the NPC perform it's actions before the 'look' command.

```python
#game/gamesrc/objects/character.py

    def at_after_move(self, source_location):
        "Default is to look around after a move 
        NOTE:  This has been moved to room.at_object_receive"
        #self.execute_cmd('look')
        pass
```

Now that's done, let's create an NPC and make it aggressive.
```
@reload
@create/drop aggronpc:game.gamesrc.objects.npc.Npc
```

Now when you enter the aggressive NPC's location, it will perform it's non-aggressive action.

```
@set aggronpc/is_aggressive = True
```

Now it will perform it's aggressive action.