
----------------
|[evennia/commands/cmdset.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L0) | **[^up](evennia.commands)** |
----------------

(_**bold**_ classes are found in this module)

   - UserDict
     - WeakKeyDictionary
   - object (_builtin_)
     - _**[CmdSet](evennia.commands.cmdset#cmdset)**_
   - type (_builtin_)
     - _**[_CmdSetMeta](evennia.commands.cmdset#_cmdsetmeta)**_

-------------------

> A cmdset holds a set of commands available to the object or to other
> objects near it. All the commands a player can give (look, @create etc)
> are stored as the default cmdset on the player object and managed using the
> CmdHandler object (see cmdhandler.py).
> 
> The power of having command sets in CmdSets like this is that CmdSets
> can be merged together according to individual rules to create a new
> on-the-fly CmdSet that is some combination of the
> previous ones. Their function are borrowed to a large parts from mathematical
> Set theory, it should not be much of a problem to understand.
> 
> See CmdHandler for practical examples on how to apply cmdsets
> together to create interesting in-game effects.

-------------------

## CmdSet

--------
|[evennia/commands/cmdset.py#L44](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L44)|
--------

> This class describes a unique cmdset that understands priorities. CmdSets
> can be merged and made to perform various set operations on each other.
> CmdSets have priorities that affect which of their ingoing commands
> gets used.
> 
>   In the examples, cmdset A always have higher priority than cmdset B.
> 
>   key - the name of the cmdset. This can be used on its own for game
>   operations
> 
>  - **mergetype** (partly from Set theory): 
> 
>   Union -    The two command sets are merged so that as many
>   commands as possible of each cmdset ends up in the
>   merged cmdset. Same-name commands are merged by
>   priority.  This is the most common default.
>   Ex: A1,A3 + B1,B2,B4,B5 = A1,B2,A3,B4,B5
>   Intersect - Only commands found in *both* cmdsets
>   (i.e. which have same names) end up in the merged
>   cmdset, with the higher-priority cmdset replacing the
>   lower one.  Ex: A1,A3 + B1,B2,B4,B5 = A1
>   Replace -   The commands of this cmdset completely replaces
>   the lower-priority cmdset's commands, regardless
>   of if same-name commands exist.
>   Ex: A1,A3 + B1,B2,B4,B5 = A1,A3
>   Remove -    This removes the relevant commands from the
>   lower-priority cmdset completely.  They are not
>   replaced with anything, so this in effects uses the
>   high-priority cmdset as a filter to affect the
>   low-priority cmdset.
>   Ex: A1,A3 + B1,B2,B4,B5 = B2,B4,B5
> 
>   Note: Commands longer than 2 characters and starting
>   with double underscrores, like '__noinput_command'
>   are considered 'system commands' and are
>   excempt from all merge operations - they are
>   ALWAYS included across mergers and only affected
>   if same-named system commands replace them.
> 
> priority- All cmdsets are always merged in pairs of two so that
>   the higher set's mergetype is applied to the
>   lower-priority cmdset. Default commands have priority 0,
>   high-priority ones like Exits and Channels have 10 and 9.
>   Priorities can be negative as well to give default
>   commands preference.
> 
> duplicates - determines what happens when two sets of equal
>   priority merge. Default has the first of them in the
>   merger (i.e. A above) automatically taking
>   precedence. But if allow_duplicates is true, the
>   result will be a merger with more than one of each
>   name match.  This will usually lead to the player
>   receiving a multiple-match error higher up the road,
>   but can be good for things like cmdsets on non-player
>   objects in a room, to allow the system to warn that
>   more than one 'ball' in the room has the same 'kick'
>   command defined on it, so it may offer a chance to
>   select which ball to kick ...  Allowing duplicates
>   only makes sense for Union and Intersect, the setting
>   is ignored for the other mergetypes.
> 
> key_mergetype (dict) - allows the cmdset to define a unique
>   mergetype for particular cmdsets.  Format is
>   {CmdSetkeystring:mergetype}. Priorities still apply.
>   Example: {'Myevilcmdset','Replace'} which would make
>   sure for this set to always use 'Replace' on
>   Myevilcmdset no matter what overall mergetype this set
>   has.
> 
> no_objs  - don't include any commands from nearby objects
>   when searching for suitable commands
> no_exits  - ignore the names of exits when matching against
>   commands
> no_channels   - ignore the name of channels when matching against
>   commands (WARNING- this is dangerous since the
>   player can then not even ask staff for help if
>   something goes wrong)

### `__init__`

```python
__init__(self, cmdsetobj=None, key=None)
```
--------
|[evennia/commands/cmdset.py#L143](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)|
--------

> Creates a new CmdSet instance.
> 
> cmdsetobj - this is the database object to which this particular
>   instance of cmdset is related. It is often a character but
>   may also be a regular object.





### CmdSet.add

```python
add(self, cmd=None)
```
--------
|[evennia/commands/cmdset.py#L332](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L332)|
--------

> Add a command, a list of commands or a cmdset to this cmdset.
> 
> Note that if cmd already exists in set,
> it will replace the old one (no priority checking etc
> at this point; this is often used to overload
> default commands).
> 
> If cmd is another cmdset class or -instance, the commands
> of that command set is added to this one, as if they were part
> of the original cmdset definition. No merging or priority checks
> are made, rather later added commands will simply replace
> existing ones to make a unique set.

### CmdSet.at_cmdset_creation

```python
at_cmdset_creation(self)
```
--------
|[evennia/commands/cmdset.py#L456](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L456)|
--------

> Hook method - this should be overloaded in the inheriting
> class, and should take care of populating the cmdset
> by use of self.add().

### CmdSet.count

```python
count(self)
```
--------
|[evennia/commands/cmdset.py#L408](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L408)|
--------

> Return number of commands in set

### CmdSet.get

```python
get(self, cmd=None)
```
--------
|[evennia/commands/cmdset.py#L397](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L397)|
--------

> Return the command in this cmdset that matches the
> given command. cmd may be either a command instance or
> a key string.

### CmdSet.get_all_cmd_keys_and_aliases

```python
get_all_cmd_keys_and_aliases(self, caller=None)
```
--------
|[evennia/commands/cmdset.py#L441](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L441)|
--------

> Returns a list of all command keys and aliases
> available in this cmdset. If caller is given, the
> commands is checked for access on the "call" type
> before being returned.

### CmdSet.get_system_cmds

```python
get_system_cmds(self)
```
--------
|[evennia/commands/cmdset.py#L412](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L412)|
--------

> Return system commands in the cmdset, defined as
> commands starting with double underscore __.
> These are excempt from merge operations.

### CmdSet.make_unique

```python
make_unique(self, caller=None)
```
--------
|[evennia/commands/cmdset.py#L421](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L421)|
--------

> This is an unsafe command meant to clean out a cmdset of
> doublet commands after it has been created. It is useful
> for commands inheriting cmdsets from the cmdhandler where
> obj-based cmdsets always are added double. Doublets will
> be weeded out with preference to commands defined on caller,
> otherwise just by first-come-first-served.

### CmdSet.remove

```python
remove(self, cmd=None)
```
--------
|[evennia/commands/cmdset.py#L389](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L389)|
--------

> Remove a command instance from the cmdset.
> cmd can be either a cmd instance or a key string.





