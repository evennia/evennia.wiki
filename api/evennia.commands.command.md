
**Source:** [evennia/commands/command.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L0) | **[^up](evennia.commands)**

-------------------

The base Command class.

All commands in Evennia inherit from the 'Command' class in this module.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - _**[Command](evennia.commands.command#command)**_
- type (_builtin_)
  - _**[CommandMeta](evennia.commands.command#commandmeta)**_
- Sequence
  - newrange
- Exception
  - _**[InterruptCommand](evennia.commands.command#interruptcommand)**_
- newobject
  - [LockHandler](evennia.locks.lockhandler#lockhandler)
  - [lazy_property](evennia.utils.utils#lazy_property)

-------------------

*No functions found.*

-------------------

## Command
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L95)]


 > Base command

 > Usage:
  command [args]

 > This is the base command class. Inherit from this
 > to create new commands.

 > The cmdhandler makes the following variables available to the
 > command methods (so you can always assume them to be there):
 > self.caller - the game object calling the command
 > self.cmdstring - the command name used to trigger this command (allows
  you to know which alias was used, for example)
 > cmd.args - everything supplied to the command following the cmdstring
  (this is usually what is parsed in self.parse())
 > cmd.cmdset - the cmdset from which this command was matched (useful only
  seldomly, notably for help-type commands, to create dynamic
  help entries and lists)
 > cmd.obj - the object on which this command is defined. If a default command,
  this is usually the same as caller.
 > cmd.rawstring - the full raw string input, including any args and no parsing.

 > The following class properties can/should be defined on your child class:

 > key - identifier for command (e.g. "look")
 > aliases - (optional) list of aliases (e.g. ["l", "loo"])
 > locks - lock string (default is "cmd:all()")
 > help_category - how to organize this help entry in help system
  (default is "General")
 > auto_help - defaults to True. Allows for turning off auto-help generation
 > arg_regex - (optional) raw string regex defining how the argument part of
  the command should look in order to match for this command
  (e.g. must it be a space between cmdname and arg?)

 > (Note that if auto_help is on, this initial string is also used by the
 > system to create the help entry for the command, so it's a good idea to
 > format it similar to this one).  This behavior can be changed by
 > overriding the method 'get_help' of a command: by default, this
 > method returns cmd.__doc__ (that is, this very docstring, or
 > the docstring of your command).  You can, however, extend or
 > replace this without disabling auto_help.



### Command.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.




#### Command.lockhandler
 *Handler*

### Command.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L290)]

```python
access(self, srcobj, access_type="cmd", default=False)
```


 > This hook is called by the cmdhandler to determine if srcobj
 > is allowed to execute this command. It should return a boolean
 > value and is not normally something that need to be changed since
 > it's using the Evennia permission system directly.

#### Args:
 - **srcobj** (Object):  Object trying to gain permission
 - **access_type** (str, optional):  The lock type to check.
 - **default** (bool, optional):  The fallback result if no lock
  of matching `access_type` is found on this Command.

### Command.at_post_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L368)]

```python
at_post_cmd(self)
```


 > This hook is called after the command has finished executing
 > (after self.func()).

### Command.at_pre_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L359)]

```python
at_pre_cmd(self)
```


 > This hook is called before self.parse() on all commands.  If
 > this hook returns anything but False/None, the command
 > sequence is aborted.

### Command.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L335)]

```python
execute_cmd(self, raw_string, session=None, obj=None, **kwargs)
```


 > A shortcut of execute_cmd on the caller. It appends the
 > session automatically.

#### Args:
 - **raw_string** (str):  Execute this string as a command input.
 - **session** (Session, optional):  If not given, the current command's Session will be used.
 - **obj** (Object or Account, optional):  Object or Account on which to call the execute_cmd.
  If not given, self.caller will be used.

#### Kwargs:
Other keyword arguments will be added to the found command
object instace as variables before it executes.  This is
unused by default Evennia but may be used to set flags and
change operating paramaters for commands at run-time.

### Command.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L389)]

```python
func(self)
```


 > This is the actual executing part of the command.  It is
 > called directly after self.parse(). See the docstring of this
 > module for which object properties are available (beyond those
 > set in self.parse())

### Command.get_extra_info
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L414)]

```python
get_extra_info(self, caller, **kwargs)
```


 > Display some extra information that may help distinguish this
 > command from others, for instance, in a disambiguity prompt.

 > If this command is a potential match in an ambiguous
 > situation, one distinguishing feature may be its attachment to
 > a nearby object, so we include this if available.

#### Args:
 - **caller** (TypedObject):  The caller who typed an ambiguous
term handed to the search function.

#### Returns:
A string with identifying information to disambiguate the
object, conventionally with a preceding space.

### Command.get_help
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L436)]

```python
get_help(self, caller, cmdset)
```


 > Return the help message for this command and this caller.

 > By default, return self.__doc__ (the docstring just under
 > the class definition).  You can override this behavior,
 > though, and even customize it depending on the caller, or other
 > commands the caller can use.

#### Args:
 - **caller** (Object or Account):  the caller asking for help on the command.
 - **cmdset** (CmdSet):  the command set (if you need additional commands).

#### Returns:
 - **docstring** (str):  the help text to provide the caller for this command.

### Command.match
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L275)]

```python
match(self, cmdname)
```


 > This is called by the system when searching the available commands,
 > in order to determine if this is the one we wanted. cmdname was
 > previously extracted from the raw string by the system.

#### Args:
 - **cmdname** (str):  Always lowercase when reaching this point.

#### Returns:
 - **result** (bool):  Match result.

### Command.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L306)]

```python
msg(self, text=None, to_obj=None, from_obj=None, session=None, **kwargs)
```


 > This is a shortcut instead of calling msg() directly on an
 > object - it will detect if caller is an Object or an Account and
 > also appends self.session automatically if self.msg_all_sessions is False.

#### Args:
 - **text** (str, optional):  Text string of message to send.
 - **to_obj** (Object, optional):  Target object of message. Defaults to self.caller.
 - **from_obj** (Object, optional):  Source of message. Defaults to to_obj.
 - **session** (Session, optional):  Supply data only to a unique
  session (ignores the value of `self.msg_all_sessions`).

#### Kwargs:
 - **options** (dict):  Options to the protocol.
 - **any** (any):  All other keywords are interpreted as th
  name of send-instructions.

### Command.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L376)]

```python
parse(self)
```


 > Once the cmdhandler has identified this as the command we
 > want, this function is run. If many of your commands have a
 > similar syntax (for example 'cmd arg1 = arg2') you should
 > simply define this once and just let other commands of the
 > same form inherit from this. See the docstring of this module
 > for which object properties are available to use (notably
 > self.args).

### Command.set_aliases
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L255)]

```python
set_aliases(self, new_aliases)
```


 > Replace aliases with new ones.

#### Args:
 - **new_aliases** (str or list):  Either a ;-separated string
  or a list of aliases. These aliases will replace the
  existing ones, if any.

#### Notes:
This is necessary to use to make sure the optimization
caches are properly updated as well.

### Command.set_key
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L240)]

```python
set_key(self, new_key)
```


 > Update key.

#### Args:
 - **new_key** (str):  The new key.

#### Notes:
This is necessary to use to make sure the optimization
caches are properly updated as well.



-------------------

## CommandMeta
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L79)]


 > The metaclass cleans up all properties on the class



### CommandMeta.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L83)]

```python
__init__(cls, *args, **kwargs)
```










-------------------

## InterruptCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L456)]


 > Cleanly interrupt a command.











