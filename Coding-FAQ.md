This FAQ page is for users to share their solutions to coding problems. Keep it brief and link to the docs if you can rather than too lengthy explanations. Don't forget to check if an answer already exists before answering - maybe you can clarify that answer rather than to make a new Q&A section. 

## Removing default commands
Q: How does one *remove* (not replace) e.g. the default `get` [Command](Commands) from the Character [Command Set](CmdSets)?

A: Go to `mygame/commands/default_cmdsets.py`. Find the `CharacterCmdSet` class. It has one method named `at_cmdset_creation`. At the end of that method, add the following line: `self.remove(default_cmds.CmdGet())`. See the [Adding Commands Tutorial](Adding Commands Tutorial) for more info. 

## Preventing use of exits based on a condition
Q: How does one keep a character from using any exit, if they meet a certain condition? (I.E. in combat, immobilized, etc.)

A: Go to `mygame/typclasses/characters.py`. Add the following code to the `Character` class:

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
Q: I have an object with a CommandSet on it that starts up an EvMenu instance.  How do I capture a reference to the object?

A: The best use case for this is an object that can exist in multiple instances.  (Vehicle control objects, workbenches, vendors, NPCs, etc...)  The initiating object may have attributes on it that are needed for reference within the menu.  (object inventory, virtual inventory attributes, statistics)

The best way is, to utilize the .ndb attribute handler on the calling character object.  Just before the call to the EvMenu in your command, simply perform an assignment similar to this:

```python

def func(self):
    # this assigns the reference to the object where the the command was initiated from.
    self.caller.ndb.needed_attribute = self.obj  
    EvMenu(...)

```

then, when needed you can simply call the reference and you have access to the object.

## Adding color to default Evennia Channels
Q: How do I add colors to the names of Evennia channels?

A: There is a helpful hook for modifying the prefix of a channel, meaning the text that is displayed before the user's channel interactions.  One solution is to create dictionary, (the settings.py file is a great location for this) with the Channel's name and the color scheme as key: value.  

Example:

```python
COLORS = {'Public': '|015Public|n',
          'Newbie': '|550N|n|551e|n|552w|n|553b|n|554i|n|555e|n',
          'Staff': '|010S|n|020t|n|030a|n|040f|n|050f|n'}
```

This example shows three channels.  Other channels can exist and will use the default color scheme.  To define the defaults, and to perform the search for advanced color schemes, simply edit the typeclasses/channels.py file and add the following code:

```python
from server.conf.settings import COLORS
def channel_prefix(self, msg, emit=False):
        prefix_string = ""
        if self.key in COLORS:
            prefix_string = "[%s] " % COLORS.get(self.key)
        else:
            prefix_string = "[%s] " % self.key
        return prefix_string
```