
----------------
|[evennia/commands/command.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L0) | **[^up](evennia.commands)** |
----------------

(_**bold**_ classes are found in this module)

   - object (_builtin_)
     - _**[Command](evennia.commands.command#command)**_
     - [LockHandler](evennia.locks.lockhandler#lockhandler)
     - [lazy_property](evennia.utils.utils#lazy_property)
   - type (_builtin_)
     - _**[CommandMeta](evennia.commands.command#commandmeta)**_

-------------------

> The base Command class.
> 
> All commands in Evennia inherit from the 'Command' class in this module.

-------------------

## Command

--------
|[evennia/commands/command.py#L90](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L90)|
--------

> Base command
> 
> Usage:
>   command [args]
> 
> This is the base command class. Inherit from this
> to create new commands.
> 
> The cmdhandler makes the following variables available to the
> command methods (so you can always assume them to be there):
> self.caller - the game object calling the command
> self.cmdstring - the command name used to trigger this command (allows
>   you to know which alias was used, for example)
> cmd.args - everything supplied to the command following the cmdstring
>   (this is usually what is parsed in self.parse())
> cmd.cmdset - the cmdset from which this command was matched (useful only
>   seldomly, notably for help-type commands, to create dynamic
>   help entries and lists)
> cmd.obj - the object on which this command is defined. If a default command,
>   this is usually the same as caller.
> 
> The following class properties can/should be defined on your child class:
> 
> key - identifier for command (e.g. "look")
> aliases - (optional) list of aliases (e.g. ["l", "loo"])
> locks - lock string (default is "cmd:all()")
> help_category - how to organize this help entry in help system
>   (default is "General")
> auto_help - defaults to True. Allows for turning off auto-help generation
> arg_regex - (optional) raw string regex defining how the argument part of
>   the command should look in order to match for this command
>   (e.g. must it be a space between cmdname and arg?)
> 
> (Note that if auto_help is on, this initial string is also used by the
> system to create the help entry for the command, so it's a good idea to
> format it similar to this one)

### `__init__`

```python
__init__(self, **kwargs)
```
--------
|[evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)|
--------

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.




#### Handler: `Command.lockhandler`

### Command.access

```python
access(self, srcobj, access_type="cmd", default=False)
```
--------
|[evennia/commands/command.py#L213](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L213)|
--------

> This hook is called by the cmdhandler to determine if srcobj
> is allowed to execute this command. It should return a boolean
> value and is not normally something that need to be changed since
> it's using the Evennia permission system directly.

### Command.at_post_cmd

```python
at_post_cmd(self)
```
--------
|[evennia/commands/command.py#L272](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L272)|
--------

> This hook is called after the command has finished executing
> (after self.func()).

### Command.at_pre_cmd

```python
at_pre_cmd(self)
```
--------
|[evennia/commands/command.py#L264](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L264)|
--------

> This hook is called before self.parse() on all commands.
> If this hook returns anything but False/None, the command
> sequence is aborted.

### Command.func

```python
func(self)
```
--------
|[evennia/commands/command.py#L291](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L291)|
--------

> This is the actual executing part of the command.
> It is called directly after self.parse(). See the docstring
> of this module for which object properties are available
> (beyond those set in self.parse())

### Command.match

```python
match(self, cmdname=None)
```
--------
|[evennia/commands/command.py#L202](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L202)|
--------

> This is called by the system when searching the available commands,
> in order to determine if this is the one we wanted. cmdname was
> previously extracted from the raw string by the system.
> 
> cmdname (str) is always lowercase when reaching this point.

### Command.msg

```python
msg(self, msg="", to_obj=None, from_obj=None, sessid=None, all_sessions=False, **kwargs)
```
--------
|[evennia/commands/command.py#L222](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L222)|
--------

> This is a shortcut instad of calling msg() directly on an object - it
> will detect if caller is an Object or a Player and also appends
> self.sessid automatically.
> 
> msg - text string of message to send
> to_obj - target object of message. Defaults to self.caller
> from_obj - source of message. Defaults to to_obj
> data - optional dictionary of data
> sessid - supply data only to a unique sessid (normally not used -
>   this is only potentially useful if to_obj is a Player object
>   different from self.caller or self.caller.player)
> all_sessions (bool) - default is to send only to the session
>   connected to the target object

### Command.parse

```python
parse(self)
```
--------
|[evennia/commands/command.py#L279](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L279)|
--------

> Once the cmdhandler has identified this as the command we
> want, this function is run. If many of your commands have
> a similar syntax (for example 'cmd arg1 = arg2') you should simply
> define this once and just let other commands of the same form
> inherit from this. See the docstring of this module for
> which object properties are available to use
> (notably self.args).



-------------------

## CommandMeta

--------
|[evennia/commands/command.py#L74](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L74)|
--------

> The metaclass cleans up all properties on the class

### `__init__`

```python
__init__(mcs=None, *args, **kwargs)
```
--------
|[evennia/commands/command.py#L78](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L78)|
--------

> 









