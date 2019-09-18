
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

- Exception
  - _**[InterruptCommand](evennia.commands.command#interruptcommand)**_
- object
  - range
  - _**[Command](evennia.commands.command#command)**_
  - [LockHandler](evennia.locks.lockhandler#lockhandler)
  - [EvTable](evennia.utils.evtable#evtable)
  - [lazy_property](evennia.utils.utils#lazy_property)
- str
  - [ANSIString](evennia.utils.ansi#ansistring)
- type
  - _**[CommandMeta](evennia.commands.command#commandmeta)**_

-------------------

*No functions found.*

-------------------

## Command
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L100)]


 *Base command*

 *Usage:*
  command [args]

 *This is the base command class. Inherit from this*
 *to create new commands.*

 *The cmdhandler makes the following variables available to the*
 *command methods (so you can always assume them to be there):*
 *self.caller - the game object calling the command*
 *self.cmdstring - the command name used to trigger this command (allows*
  you to know which alias was used, for example)
 *cmd.args - everything supplied to the command following the cmdstring*
  (this is usually what is parsed in self.parse())
 *cmd.cmdset - the cmdset from which this command was matched (useful only*
  seldomly, notably for help-type commands, to create dynamic
  help entries and lists)
 *cmd.obj - the object on which this command is defined. If a default command,*
  this is usually the same as caller.
 *cmd.rawstring - the full raw string input, including any args and no parsing.*

 *The following class properties can/should be defined on your child class:*

 *key - identifier for command (e.g. "look")*
 *aliases - (optional) list of aliases (e.g. ["l", "loo"])*
 *locks - lock string (default is "cmd:all()")*
 *help_category - how to organize this help entry in help system*
  (default is "General")
 *auto_help - defaults to True. Allows for turning off auto-help generation*
 *arg_regex - (optional) raw string regex defining how the argument part of*
  the command should look in order to match for this command
  (e.g. must it be a space between cmdname and arg?)

 *(Note that if auto_help is on, this initial string is also used by the*
 *system to create the help entry for the command, so it's a good idea to*
 *format it similar to this one).  This behavior can be changed by*
 *overriding the method 'get_help' of a command: by default, this*
 *method returns cmd.__doc__ (that is, this very docstring, or*
 *the docstring of your command).  You can, however, extend or*
 *replace this without disabling auto_help.*



### Command.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L169)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*




#### Command.lockhandler
 *Handler*



-------------------

## CommandMeta
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L84)]


 *The metaclass cleans up all properties on the class*



### CommandMeta.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L88)]

```python
__init__(cls, *args, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## InterruptCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L625)]


 *Cleanly interrupt a command.*











