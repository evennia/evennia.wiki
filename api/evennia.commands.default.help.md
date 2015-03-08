
**Source:** [evennia/commands/default/help.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L0) | **[^up](evennia.commands.default)**

-------------------

The help command. The basic idea is that help texts for commands
are best written by those that write the commands - the admins. So
command-help is all auto-loaded and searched from the current command
set. The normal, database-tied help system is used for collaborative
creation of other help topics such as RP help or game-world aides.

-------------------

**Module global variables**

- **SEP**

-------------------

**Module functions**

- [format_help_entry](evennia.commands.default.help#format_help_entry)
- [format_help_list](evennia.commands.default.help#format_help_list)

-------------------

 **Module classes**

- dict (_builtin_)
  - defaultdict
- object (_builtin_)
  - [Command](evennia.commands.command#command)
    - _**[CmdHelp](evennia.commands.default.help#cmdhelp)**_
    - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
      - _**[CmdSetHelp](evennia.commands.default.help#cmdsethelp)**_
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [HelpEntry](evennia.help.models#helpentry)

_(classes found in this module are **bold**)_

-------------------

### format_help_entry
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L24)]

```python
format_help_entry(title, help_text, aliases=None, suggested=None)
```


 > This visually formats the help entry.


### format_help_list
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L43)]

```python
format_help_list(hdict_cmds, hdict_db=None)
```


 > Output a category-ordered list. The input are the
 > pre-loaded help files for commands and database-helpfiles
 > resectively.



-------------------

## CmdHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L63)]


 > view help or a list of topics

 > Usage:
  help <topic or command>
  help list
  help all

 > This will search for help on commands and other
 > topics related to the game.

('CmdHelp', '### CmdHelp.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdHelp.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L89)]

```python
func(self)
```


 > Run the dynamic help entry creator.

### CmdHelp.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L82)]

```python
parse(self)
```


 > input is a string containing the command or topic to match.



-------------------

## CmdSetHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L159)]


 > edit the help database

 > Usage:
  @help[/switches] <topic>[,category[,locks]] = <text>

 > Switches:
  add    - add or replace a new topic with text.
  append - add text to the end of topic with a newline between.
  merge  - As append, but don't add a newline between the old
  text and the appended text.
  delete - remove help topic.
  force  - (used with add) create help topic also if the topic
  already exists.

#### Examples:
  @sethelp/add throw = This throws something at ...
  @sethelp/append pickpocketing,Thievery = This steals ...
  @sethelp/append pickpocketing, ,attr(is_thief) = This steals ...

 > This command manipulates the help database. A help entry can be created,
 > appended/merged to and deleted. If you don't assign a category, the
 > "General" category will be used. If no lockstring is specified, default
 > is to let everyone read the help file.

('CmdSetHelp', '### CmdSetHelp.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdSetHelp.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L191)]

```python
func(self)
```


 > Implement the function





