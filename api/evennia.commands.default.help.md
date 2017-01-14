
**Source:** [evennia/commands/default/help.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L0) | **[^up](evennia.commands.default)**

-------------------

The help command. The basic idea is that help texts for commands
are best written by those that write the commands - the admins. So
command-help is all auto-loaded and searched from the current command
set. The normal, database-tied help system is used for collaborative
creation of other help topics such as RP help or game-world aides.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [format_help_entry](evennia.commands.default.help#format_help_entry)
- [format_help_list](evennia.commands.default.help#format_help_list)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict (_builtin_)
  - defaultdict
- object (_builtin_)
  - [Command](evennia.commands.command#command)
    - _**[CmdHelp](evennia.commands.default.help#cmdhelp)**_
    - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
      - _**[CmdSetHelp](evennia.commands.default.help#cmdsethelp)**_
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [HelpEntry](evennia.help.models#helpentry)

-------------------

### format_help_entry
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L25)]

```python
format_help_entry(title, help_text, aliases=None, suggested=None)
```


 > This visually formats the help entry.


### format_help_list
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L44)]

```python
format_help_list(hdict_cmds, hdict_db)
```


 > Output a category-ordered list. The input are the
 > pre-loaded help files for commands and database-helpfiles
 > resectively.



-------------------

## CmdHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L64)]


 > view help or a list of topics

 > Usage:
  help <topic or command>
  help list
  help all

 > This will search for help on commands and other
 > topics related to the game.



### CmdHelp.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdHelp.check_show_help
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L91)]

```python
check_show_help(self, cmd, caller)
```


 > Helper method. If this return True, the given cmd
 > auto-help will be viewable in the help listing.
 > Override this to easily select what is shown to
 > the player. Note that only commands available
 > in the caller's merged cmdset are available.

#### Args:
 - **cmd** (Command):  Command class from the merged cmdset
 - **caller** (Character, Player or Session):  The current caller
  executing the help command.

### CmdHelp.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L108)]

```python
func(self)
```


 > Run the dynamic help entry creator.

### CmdHelp.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L84)]

```python
parse(self)
```


 > input is a string containing the command or topic to match.



-------------------

## CmdSetHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L179)]


 > edit the help database

 > Usage:
  @help[/switches] <topic>[[;alias;alias][,category[,locks]] = <text>

 > Switches:
  replace - overwrite existing help topic.
  append - add text to the end of existing topic with a newline between.
  extend - as append, but don't add a newline.
  delete - remove help topic.

#### Examples:
  @sethelp throw = This throws something at ...
  @sethelp/append pickpocketing,Thievery = This steals ...
  @sethelp/replace pickpocketing, ,attr(is_thief) = This steals ...

 > This command manipulates the help database. A help entry can be created,
 > appended/merged to and deleted. If you don't assign a category, the
 > "General" category will be used. If no lockstring is specified, default
 > is to let everyone read the help file.



### CmdSetHelp.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdSetHelp.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L208)]

```python
func(self)
```


 > Implement the function





