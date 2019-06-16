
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

- dict
  - defaultdict
- object
  - [Command](evennia.commands.command#command)
    - _**[CmdHelp](evennia.commands.default.help#cmdhelp)**_
    - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
      - _**[CmdSetHelp](evennia.commands.default.help#cmdsethelp)**_
  - [EvEditor](evennia.utils.eveditor#eveditor)
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [HelpEntry](evennia.help.models#helpentry)

-------------------

*No functions found.*

-------------------

## CmdHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L28)]


 *View help or a list of topics*

 *Usage:*
  help <topic or command>
  help list
  help all

 *This will search for help on commands and other*
 *topics related to the game.*



### CmdHelp.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdSetHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L293)]


 *Edit the help database.*

 *Usage:*
  @help[/switches] <topic>[[;alias;alias][,category[,locks]] [= <text>]

 *Switches:*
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

 *This command manipulates the help database. A help entry can be created,*
 *appended/merged to and deleted. If you don't assign a category, the*
 *"General" category will be used. If no lockstring is specified, default*
 *is to let everyone read the help file.*



### CmdSetHelp.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*









