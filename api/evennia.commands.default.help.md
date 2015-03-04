
**Source:** [evennia/commands/default/help.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L0) | **[^up](evennia.commands.default)**

-------------------

> The help command. The basic idea is that help texts for commands
> are best written by those that write the commands - the admins. So
> command-help is all auto-loaded and searched from the current command
> set. The normal, database-tied help system is used for collaborative
> creation of other help topics such as RP help or game-world aides.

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

```python
format_help_entry(title, help_text, aliases=None, suggested=None)
```
**Source:** [evennia/commands/default/help.py#L24](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L24)

> This visually formats the help entry.


### format_help_list

```python
format_help_list(hdict_cmds, hdict_db=None)
```
**Source:** [evennia/commands/default/help.py#L43](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L43)

> Output a category-ordered list. The input are the
> pre-loaded help files for commands and database-helpfiles
> resectively.



-------------------

## CmdHelp

**Source:** [evennia/commands/default/help.py#L63](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L63)

> view help or a list of topics
> 
> Usage:
>   help <topic or command>
>   help list
>   help all
> 
> This will search for help on commands and other
> topics related to the game.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdHelp.func

```python
func(self)
```
**Source:** [evennia/commands/default/help.py#L89](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L89)

> Run the dynamic help entry creator.

### CmdHelp.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/help.py#L82](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L82)

> input is a string containing the command or topic to match.



-------------------

## CmdSetHelp

**Source:** [evennia/commands/default/help.py#L159](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L159)

> edit the help database
> 
> Usage:
>   @help[/switches] <topic>[,category[,locks]] = <text>
> 
> Switches:
>   add    - add or replace a new topic with text.
>   append - add text to the end of topic with a newline between.
>   merge  - As append, but don't add a newline between the old
>   text and the appended text.
>   delete - remove help topic.
>   force  - (used with add) create help topic also if the topic
>   already exists.
> 
> #### Examples:
>   @sethelp/add throw = This throws something at ...
>   @sethelp/append pickpocketing,Thievery = This steals ...
>   @sethelp/append pickpocketing, ,attr(is_thief) = This steals ...
> 
> This command manipulates the help database. A help entry can be created,
> appended/merged to and deleted. If you don't assign a category, the
> "General" category will be used. If no lockstring is specified, default
> is to let everyone read the help file.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdSetHelp.func

```python
func(self)
```
**Source:** [evennia/commands/default/help.py#L191](https://github.com/evennia/evennia/blob/master/evennia/commands/default/help.py#L191)

> Implement the function





