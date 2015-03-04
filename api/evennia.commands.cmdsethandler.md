
**Source:** [evennia/commands/cmdsethandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L0) | **[^up](evennia.commands)**

-------------------

> CmdSethandler
> 
> The Cmdsethandler tracks an object's 'Current CmdSet', which is the
> current merged sum of all CmdSets added to it.
> 
> A CmdSet constitues a set of commands. The CmdSet works as a special
> intelligent container that, when added to other CmdSet make sure that
> same-name commands are treated correctly (usually so there are no
> doublets).  This temporary but up-to-date merger of CmdSet is jointly
> called the Current Cmset. It is this Current CmdSet that the
> commandhandler looks through whenever a player enters a command (it
> also adds CmdSets from objects in the room in real-time). All player
> objects have a 'default cmdset' containing all the normal in-game mud
> commands (look etc).
> 
> So what is all this cmdset complexity good for?
> 
> In its simplest form, a CmdSet has no commands, only a key name. In
> this case the cmdset's use is up to each individual game - it can be
> used by an AI module for example (mobs in cmdset 'roam' move from room
> to room, in cmdset 'attack' they enter combat with players).
> 
> Defining commands in cmdsets offer some further powerful game-design
> consequences however. Here are some examples:
> 
> As mentioned above, all players always have at least the Default
> CmdSet.  This contains the set of all normal-use commands in-game,
> stuff like look and @desc etc. Now assume our players end up in a dark
> room. You don't want the player to be able to do much in that dark
> room unless they light a candle. You could handle this by changing all
> your normal commands to check if the player is in a dark room. This
> rapidly goes unwieldly and error prone. Instead you just define a
> cmdset with only those commands you want to be available in the 'dark'
> cmdset - maybe a modified look command and a 'light candle' command -
> and have this completely replace the default cmdset.
> 
> Another example: Say you want your players to be able to go
> fishing. You could implement this as a 'fish' command that fails
> whenever the player has no fishing rod. Easy enough.  But what if you
> want to make fishing more complex - maybe you want four-five different
> commands for throwing your line, reeling in, etc? Most players won't
> (we assume) have fishing gear, and having all those detailed commands
> is cluttering up the command list. And what if you want to use the
> 'throw' command also for throwing rocks etc instead of 'using it up'
> for a minor thing like fishing?
> 
> So instead you put all those detailed fishing commands into their own
> CommandSet called 'Fishing'. Whenever the player gives the command
> 'fish' (presumably the code checks there is also water nearby), only
> THEN this CommandSet is added to the Cmdhandler of the player. The
> 'throw' command (which normally throws rocks) is replaced by the
> custom 'fishing variant' of throw. What has happened is that the
> Fishing CommandSet was merged on top of the Default ones, and due to
> how we defined it, its command overrules the default ones.
> 
> When we are tired of fishing, we give the 'go home' command (or
> whatever) and the Cmdhandler simply removes the fishing CommandSet
> so that we are back at defaults (and can throw rocks again).
> 
> Since any number of CommandSets can be piled on top of each other, you
> can then implement separate sets for different situations. For
> example, you can have a 'On a boat' set, onto which you then tack on
> the 'Fishing' set. Fishing from a boat? No problem!

-------------------

**Module functions**

- [import_cmdset](evennia.commands.cmdsethandler#import_cmdset)

-------------------

 **Module classes**

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[_EmptyCmdSet](evennia.commands.cmdsethandler#_emptycmdset)**_
    - _**[_ErrorCmdSet](evennia.commands.cmdsethandler#_errorcmdset)**_
  - _**[CmdSetHandler](evennia.commands.cmdsethandler#cmdsethandler)**_
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

_(classes found in this module are **bold**)_

-------------------

### import_cmdset

```python
import_cmdset(path, cmdsetobj, emit_to_obj=None, no_logging=False)
```
**Source:** [evennia/commands/cmdsethandler.py#L88](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L88)

> This helper function is used by the cmdsethandler to load a cmdset
> instance from a python module, given a python_path. It's usually accessed
> through the cmdsethandler's add() and add_default() methods.
> path - This is the full path to the cmdset object on python dot-form
> cmdsetobj - the database object/typeclass on which this cmdset is to be
>   assigned (this can be also channels and exits, as well as players
>   but there will always be such an object)
> emit_to_obj - if given, error is emitted to this object (in addition
>   to logging)
> no_logging - don't log/send error messages. This can be useful
>   if import_cmdset is just used to check if this is a
>   valid python path or not.
> function returns None if an error was encountered or path not found.



-------------------

## CmdSetHandler

**Source:** [evennia/commands/cmdsethandler.py#L156](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L156)

> The CmdSetHandler is always stored on an object, this object is supplied
> as an argument.
> 
> The 'current' cmdset is the merged set currently active for this object.
> This is the set the game engine will retrieve when determining which
> commands are available to the object. The cmdset_stack holds a history of
> all CmdSets to allow the handler to remove/add cmdsets at will. Doing so
> will re-calculate the 'current' cmdset.

### `__init__`

```python
__init__(self, obj, init_true=True)
```
**Source:** [evennia/commands/cmdsethandler.py#L168](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L168)

> This method is called whenever an object is recreated.
> 
> obj - this is a reference to the game object this handler
>   belongs to.





### CmdSetHandler.add

```python
add(self, cmdset, emit_to_obj=None, permanent=False)
```
**Source:** [evennia/commands/cmdsethandler.py#L280](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L280)

> Add a cmdset to the handler, on top of the old ones.
> Default is to not make this permanent, i.e. the set
> will not survive a server reset.
> 
> cmdset - can be a cmdset object or the python path to
>   such an object.
> emit_to_obj - an object to receive error messages.
> permanent - this cmdset will remain across a server reboot
> 
> Note: An interesting feature of this method is if you were to
> send it an *already instantiated cmdset* (i.e. not a class),
> the current cmdsethandler's obj attribute will then *not* be
> transferred over to this already instantiated set (this is
> because it might be used elsewhere and can cause strange effects).
> This means you could in principle have the handler
> launch command sets tied to a *different* object than the
> handler. Not sure when this would be useful, but it's a 'quirk'
> that has to be documented.

### CmdSetHandler.add_default

```python
add_default(self, cmdset, emit_to_obj=None, permanent=True)
```
**Source:** [evennia/commands/cmdsethandler.py#L323](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L323)

> Add a new default cmdset. If an old default existed,
> it is replaced. If permanent is set, the set will survive a reboot.
> cmdset - can be a cmdset object or the python path to
>   an instance of such an object.
> emit_to_obj - an object to receive error messages.
> permanent - save cmdset across reboots
> See also the notes for self.add(), which applies here too.

### CmdSetHandler.all

```python
all(self)
```
**Source:** [evennia/commands/cmdsethandler.py#L436](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L436)

> Returns the list of cmdsets. Mostly useful to check
> if stack if empty or not.

### CmdSetHandler.clear

```python
clear(self)
```
**Source:** [evennia/commands/cmdsethandler.py#L443](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L443)

> Removes all extra Command sets from the handler, leaving only the
> default one.

### CmdSetHandler.remove

```python
remove(self, cmdset=None)
```
**Source:** [evennia/commands/cmdsethandler.py#L360](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L360)

> Remove a cmdset from the  handler.
> 
> cmdset can be supplied either as a cmdset-key,
> an instance of the CmdSet or a python path
> to the cmdset. If no key is given,
> the last cmdset in the stack is removed. Whenever
> the cmdset_stack changes, the cmdset is updated.
> The default cmdset (first entry in stack) is never
> removed - remove it explicitly with delete_default.

### CmdSetHandler.remove_default

```python
remove_default(self)
```
**Source:** [evennia/commands/cmdsethandler.py#L415](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L415)

> This explicitly deletes the default cmdset. It's the
> only command that can.

### CmdSetHandler.has_cmdset

```python
has_cmdset(self, cmdset_key, must_be_default=False)
```
**Source:** [evennia/commands/cmdsethandler.py#L456](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L456)

> checks so the cmdsethandler contains a cmdset with the given key.
> must_be_default - only match against the default cmdset.

### CmdSetHandler.remove

```python
remove(self, cmdset=None)
```
**Source:** [evennia/commands/cmdsethandler.py#L360](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L360)

> Remove a cmdset from the  handler.
> 
> cmdset can be supplied either as a cmdset-key,
> an instance of the CmdSet or a python path
> to the cmdset. If no key is given,
> the last cmdset in the stack is removed. Whenever
> the cmdset_stack changes, the cmdset is updated.
> The default cmdset (first entry in stack) is never
> removed - remove it explicitly with delete_default.

### CmdSetHandler.remove_default

```python
remove_default(self)
```
**Source:** [evennia/commands/cmdsethandler.py#L415](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L415)

> This explicitly deletes the default cmdset. It's the
> only command that can.

### CmdSetHandler.reset

```python
reset(self)
```
**Source:** [evennia/commands/cmdsethandler.py#L466](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L466)

> Force reload of all cmdsets in handler. This should be called
> after _CACHED_CMDSETS have been cleared (normally by @reload).

### CmdSetHandler.update

```python
update(self, init_mode=False)
```
**Source:** [evennia/commands/cmdsethandler.py#L245](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdsethandler.py#L245)

> Re-adds all sets in the handler to have an updated
> current set.
> 
> init_mode is used right after this handler was
> created; it imports all permanent cmdsets from db.





