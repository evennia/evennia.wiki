This FAQ page is for users to share their solutions to coding problems. Keep it brief and link to the docs if you can rather than too lengthy explanations. Don't forget to check if an answer already exists before answering - maybe you can clarify that answer rather than to make a new Q&A section. 

## Removing default commands
**Q:** How does one *remove* (not replace) e.g. the default `get` [Command](Commands) from the Character [Command Set](CmdSets)?

**A:** Go to `mygame/commands/default_cmdsets.py`. Find the `CharacterCmdSet` class. It has one method named `at_cmdset_creation`. At the end of that method, add the following line: `self.remove(default_cmds.CmdGet())`. See the [Adding Commands Tutorial](Adding Commands Tutorial) for more info. 

## Preventing use of exits based on a condition
**Q:** How does one keep a character from using any exit, if they meet a certain condition? (I.E. in combat, immobilized, etc.)

**A:** Go to `mygame/typclasses/characters.py`. Add the following code to the `Character` class:

```python
def at_before_move(self, destination):
    "Called just before trying to move"
    if self.db.cantmove: # replace with condition you want to test
        # tell the player why they can't move
        self.msg("Something is preventing you from moving!")
        return False
    return True
```

The `at_before_move()` hook is defined on the default character and is called by Evennia just before the Character tries to move - if it returns `False`, it keeps the player from moving. In this case, if the `cantmove` [Attribute](Attributes) was set on the Character. 

## Reference initiating object in an EvMenu command.
**Q:** I have an object with a CommandSet on it that starts up an EvMenu instance.  How do I capture a reference to the object?

**A:** The best use case for this is an object that can exist in multiple instances.  (Vehicle control objects, workbenches, vendors, NPCs, etc...)  The initiating object may have attributes on it that are needed for reference within the menu.  (object inventory, virtual inventory attributes, statistics)

The best way is, to utilize the .ndb attribute handler on the calling character object.  Just before the call to the EvMenu in your command, simply perform an assignment similar to this:

```python

def func(self):
    # this assigns the reference to the object where the the command was initiated from.
    self.caller.ndb.needed_attribute = self.obj  
    EvMenu(...)

```

then, when needed you can simply call the reference and you have access to the object.

## Adding color to default Evennia Channels
**Q:** How do I add colors to the names of Evennia channels?

**A:** There is a helpful hook for modifying the prefix of a channel, meaning the text that is displayed before the user's channel interactions. You could hardcode this in your Channel typeclass, another solution is to create a dictionary, e.g. in the `mygame/conf/settings.py` file, with the Channel's name mapping to its colored version: 

```python
# in mygame/conf/settings.py
COLORS = {'Public': '|015Public|n',
          'Newbie': '|550N|n|551e|n|552w|n|553b|n|554i|n|555e|n',
          'Staff': '|010S|n|020t|n|030a|n|040f|n|050f|n'}
```

This example shows three channels. To use these, simply edit `mygame/typeclasses/channels.py` and then `@reload`:

```python
from django.conf.settings import COLORS
# Add to the Channel class
def channel_prefix(self, msg, emit=False):
        prefix_string = ""
        if self.key in COLORS:
            prefix_string = "[%s] " % COLORS.get(self.key)
        else:
            prefix_string = "[%s] " % self.key
        return prefix_string
```
## Selectively turn off commands in a room
**Q:** I want certain commands to turn off in a given room. They should still work normally for staff..

**A:** This is done using a custom cmdset on a room [locked with the 'call' lock type](Locks). Only if this lock is passed will the commands on the room be made available to an object inside it. We will make sure only those of Here is an example of a room where certain commands are disabled.

```python
# in mygame/typeclasses/rooms.py

from evennia import default_commands, CmdSet

class CmdBlocking(default_commands.MuxCommand):
    # block commands give, get, inventory and drop
    key = "give"
    aliases = ["get", "inventory", "drop"]
    def func(self):
        self.caller("You cannot do that in this room.")

class BlockingCmdSet(CmdSet):
    key = "blocking_cmdset"
    # default commands have prio 0
    priority = 1
    def at_cmdset_creation(self):
        self.add(CmdBlocking())  

class BlockingRoom(Room):
    def at_object_creation(self):
        self.cmdset.add(BlockingCmdSet, permanent=True)
        # only share commands with players in the room that
        # are NOT Builders or higher
        self.locks.add("call:not perm(Builders)")
```
After `@reload`, make some `BlockingRooms` (or switch a room to it with `@typeclass`). Entering one will now replace the given commands for anyone that does not have the `Builders` or higher permission. Note that the 'call' lock is special in that even the superuser will be affected by it (otherwise superusers would always see other player's cmdsets and a game would be unplayable for superusers).

## Select Command based on a condition
**Q:** I want a command to be available only based on a condition. For example I want the "werewolf" command to only be available on a full moon, from midnight to three in-game time.

**A:** This is easiest accomplished by putting the "werewolf" command on the Character as normal, but to [lock](Locks) it with the "cmd" type lock. Only if the "cmd" lock type is passed will the command be available. 

```python
# in mygame/commands/command.py

from evennia import Command

class CmdWerewolf(Command):
    key = "werewolf"
    # lock full moon, between 00:00 (midnight) and 03:00.
    locks = "cmd:is_full_moon(0, 3)"
    def func(self):
        # ...
```
Add this to the [default cmdset as usual](Adding Command Tutorial). The `is_full_moon` [lock function](https://github.com/evennia/evennia/wiki/Locks#lock-functions) does not yet exist. We must create that:

```python
# in mygame/server/conf/lockfuncs.py

def is_full_moon(accessing_obj, accessed_obj, 
                 starthour, endhour, *args, **kwargs):
    # calculate if the moon is full here and
    # if current game time is between starthour and endhour
    # return True or False

```
After a `@reload`, the `werewolf` command will be available only at the right time, that is when the `is_full_moon` lock function returns True.