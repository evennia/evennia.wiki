
**Source:** [evennia/commands/default/help.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L0) | **[^up](evennia.commands.default)**

-------------------

The help command. The basic idea is that help texts for commands
are best written by those that write the commands - the admins. So
command-help is all auto-loaded and searched from the current command
set. The normal, database-tied help system is used for collaborative
creation of other help topics such as RP help or game-world aides.

-------------------

**Module global variables**

- **HELP_MORE**
- **CMD_IGNORE_PREFIXES**

-------------------

**Module functions**

*No functions in this module.*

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
- newobject
  - [EvEditor](evennia.utils.eveditor#eveditor)

-------------------

*No functions found.*

-------------------

## CmdHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L28)]


 > View help or a list of topics

 > Usage:
  help <topic or command>
  help list
  help all

 > This will search for help on commands and other
 > topics related to the game.



### CmdHelp.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdHelp.check_show_help
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L134)]

```python
check_show_help(self, cmd, caller)
```


 > Helper method. If this return True, the given cmd
 > auto-help will be viewable in the help listing.
 > Override this to easily select what is shown to
 > the account. Note that only commands available
 > in the caller's merged cmdset are available.

#### Args:
 - **cmd** (Command):  Command class from the merged cmdset
 - **caller** (Character, Account or Session):  The current caller
  executing the help command.

### CmdHelp.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L182)]

```python
func(self)
```


 > Run the dynamic help entry creator.

### CmdHelp.msg_help
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L60)]

```python
msg_help(self, text)
```


 > messages text to the caller, adding an extra oob argument to indicate
 > that this is a help command result and could be rendered in a separate
 > help window

### CmdHelp.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L175)]

```python
parse(self)
```


 > input is a string containing the command or topic to match.

### CmdHelp.should_list_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L151)]

```python
should_list_cmd(self, cmd, caller)
```


 > Should the specified command appear in the help table?

 > This method only checks whether a specified command should
 > appear in the table of topics/commands.  The command can be
 > used by the caller (see the 'check_show_help' method) and
 > the command will still be available, for instance, if a
 > character type 'help name of the command'.  However, if
 > you return False, the specified command will not appear in
 > the table.  This is sometimes useful to "hide" commands in
 > the table, but still access them through the help system.

#### Args:
 - **cmd**:  the command to be tested.
 - **caller**:  the caller of the help system.

 > Return:
 - **True**:  the command should appear in the table.
 - **False**:  the command shouldn't appear in the table.



-------------------

## CmdSetHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L293)]


 > Edit the help database.

 > Usage:
  @help[/switches] <topic>[[;alias;alias][,category[,locks]] [= <text>]

 > Switches:
  edit - open a line editor to edit the topic's help text.
  replace - overwrite existing help topic.
  append - add text to the end of existing topic with a newline between.
  extend - as append, but don't add a newline.
  delete - remove help topic.

#### Examples:
  @sethelp throw = This throws something at ...
  @sethelp/append pickpocketing,Thievery = This steals ...
  @sethelp/replace pickpocketing, ,attr(is_thief) = This steals ...
  @sethelp/edit thievery

 > This command manipulates the help database. A help entry can be created,
 > appended/merged to and deleted. If you don't assign a category, the
 > "General" category will be used. If no lockstring is specified, default
 > is to let everyone read the help file.



### CmdSetHelp.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdSetHelp.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L324)]

```python
func(self)
```


 > Implement the function





