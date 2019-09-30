
**Source:** [evennia/commands/cmdsethandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L0) | **[^up](evennia.commands)**

-------------------

CmdSethandler

The Cmdsethandler tracks an object's 'Current CmdSet', which is the
current merged sum of all CmdSets added to it.

A CmdSet constitues a set of commands. The CmdSet works as a special
intelligent container that, when added to other CmdSet make sure that
same-name commands are treated correctly (usually so there are no
doublets).  This temporary but up-to-date merger of CmdSet is jointly
called the Current Cmset. It is this Current CmdSet that the
commandhandler looks through whenever an account enters a command (it
also adds CmdSets from objects in the room in real-time). All account
objects have a 'default cmdset' containing all the normal in-game mud
commands (look etc).

So what is all this cmdset complexity good for?

In its simplest form, a CmdSet has no commands, only a key name. In
this case the cmdset's use is up to each individual game - it can be
used by an AI module for example (mobs in cmdset 'roam' move from room
to room, in cmdset 'attack' they enter combat with accounts).

Defining commands in cmdsets offer some further powerful game-design
consequences however. Here are some examples:

As mentioned above, all accounts always have at least the Default
CmdSet.  This contains the set of all normal-use commands in-game,
stuff like look and @desc etc. Now assume our players end up in a dark
room. You don't want the player to be able to do much in that dark
room unless they light a candle. You could handle this by changing all
your normal commands to check if the player is in a dark room. This
rapidly goes unwieldly and error prone. Instead you just define a
cmdset with only those commands you want to be available in the 'dark'
cmdset - maybe a modified look command and a 'light candle' command -
and have this completely replace the default cmdset.

Another example: Say you want your players to be able to go
fishing. You could implement this as a 'fish' command that fails
whenever the account has no fishing rod. Easy enough.  But what if you
want to make fishing more complex - maybe you want four-five different
commands for throwing your line, reeling in, etc? Most players won't
(we assume) have fishing gear, and having all those detailed commands
is cluttering up the command list. And what if you want to use the
'throw' command also for throwing rocks etc instead of 'using it up'
for a minor thing like fishing?

So instead you put all those detailed fishing commands into their own
CommandSet called 'Fishing'. Whenever the player gives the command
'fish' (presumably the code checks there is also water nearby), only
THEN this CommandSet is added to the Cmdhandler of the account. The
'throw' command (which normally throws rocks) is replaced by the
custom 'fishing variant' of throw. What has happened is that the
Fishing CommandSet was merged on top of the Default ones, and due to
how we defined it, its command overrules the default ones.

When we are tired of fishing, we give the 'go home' command (or
whatever) and the Cmdhandler simply removes the fishing CommandSet
so that we are back at defaults (and can throw rocks again).

Since any number of CommandSets can be piled on top of each other, you
can then implement separate sets for different situations. For
example, you can have a 'On a boat' set, onto which you then tack on
the 'Fishing' set. Fishing from a boat? No problem!

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [import_cmdset](evennia.commands.cmdsethandler#import_cmdset)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[_EmptyCmdSet](evennia.commands.cmdsethandler#_emptycmdset)**_
    - _**[_ErrorCmdSet](evennia.commands.cmdsethandler#_errorcmdset)**_
  - _**[CmdSetHandler](evennia.commands.cmdsethandler#cmdsethandler)**_
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

-------------------

### import_cmdset
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L139)]

```python
import_cmdset(path, cmdsetobj, emit_to_obj=None, no_logging=False)
```


 *This helper function is used by the cmdsethandler to load a cmdset*
 *instance from a python module, given a python_path. It's usually accessed*
 *through the cmdsethandler's add() and add_default() methods.*
 *path - This is the full path to the cmdset object on python dot-form*

#### Args:
 - **path** (str):  The path to the command set to load.
 - **cmdsetobj** (CmdSet):  The database object/typeclass on which this cmdset is to be
  assigned (this can be also channels and exits, as well as accounts
  but there will always be such an object)
 - **emit_to_obj** (Object, optional):  If given, error is emitted to
  this object (in addition to logging)
 - **no_logging** (bool, optional):  Don't log/send error messages.
  This can be useful if import_cmdset is just used to check if
  this is a valid python path or not.
#### Returns:
 - **cmdset** (CmdSet):  The imported command set. If an error was
  encountered, `commands.cmdsethandler._ErrorCmdSet` is returned
  for the benefit of the handler.



-------------------

## CmdSetHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L265)]


 *The CmdSetHandler is always stored on an object, this object is supplied*
 *as an argument.*

 *The 'current' cmdset is the merged set currently active for this object.*
 *This is the set the game engine will retrieve when determining which*
 *commands are available to the object. The cmdset_stack holds a history of*
 *all CmdSets to allow the handler to remove/add cmdsets at will. Doing so*
 *will re-calculate the 'current' cmdset.*



### CmdSetHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L277)]

```python
__init__(self, obj, init_true=True)
```


 *This method is called whenever an object is recreated.*

#### Args:
 - **obj** (Object):  An reference to the game object this handler
  belongs to.
 - **init_true** (bool, optional):  Set when the handler is initializing
  and loads the current cmdset.









