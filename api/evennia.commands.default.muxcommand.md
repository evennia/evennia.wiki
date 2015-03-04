
**Source:** [evennia/commands/default/muxcommand.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L0) | **[^up](evennia.commands.default)**

-------------------

> The command template for the default MUX-style command set. There
> is also an Player/OOC version that makes sure caller is a Player object.

-------------------

**Module functions**



-------------------

 **Module classes**

- object (_builtin_)
  - [Command](evennia.commands.command#command)
    - _**[MuxCommand](evennia.commands.default.muxcommand#muxcommand)**_
      - _**[MuxPlayerCommand](evennia.commands.default.muxcommand#muxplayercommand)**_

_(classes found in this module are **bold**)_

-------------------



-------------------

## MuxCommand

**Source:** [evennia/commands/default/muxcommand.py#L12](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L12)

> This sets up the basis for a MUX command. The idea
> is that most other Mux-related commands should just
> inherit from this and don't have to implement much
> parsing of their own unless they do something particularly
> advanced.
> 
> Note that the class's __doc__ string (this text) is
> used by Evennia to create the automatic help entry for
> the command, so make sure to document consistently here.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### MuxCommand.at_post_cmd

```python
at_post_cmd(self)
```
**Source:** [evennia/commands/default/muxcommand.py#L39](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L39)

> This hook is called after the command has finished executing
> (after self.func()).

### MuxCommand.at_pre_cmd

```python
at_pre_cmd(self)
```
**Source:** [evennia/commands/default/muxcommand.py#L33](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L33)

> This hook is called before self.parse() on all commands

### MuxCommand.func

```python
func(self)
```
**Source:** [evennia/commands/default/muxcommand.py#L131](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L131)

> This is the hook function that actually does all the work. It is called
> by the cmdhandler right after self.parser() finishes, and so has access
> to all the variables defined therein.

### MuxCommand.has_perm

```python
has_perm(self, srcobj=None)
```
**Source:** [evennia/commands/default/muxcommand.py#L24](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L24)

> This is called by the cmdhandler to determine
> if srcobj is allowed to execute this command.
> We just show it here for completeness - we
> are satisfied using the default check in Command.

### MuxCommand.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/muxcommand.py#L46](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L46)

> This method is called by the cmdhandler once the command name
> has been identified. It creates a new set of member variables
> that can be later accessed from self.func() (see below)
> 
> The following variables are available for our use when entering this
> method (from the command definition, and assigned on the fly by the
> cmdhandler):
>   self.key - the name of this command ('look')
>   self.aliases - the aliases of this cmd ('l')
>   self.permissions - permission string for this command
>   self.help_category - overall category of command
> 
>   self.caller - the object calling this command
>   self.cmdstring - the actual command name used to call this
>   (this allows you to know which alias was used,
>   for example)
>   self.args - the raw input; everything following self.cmdstring.
>   self.cmdset - the cmdset from which this command was picked. Not
>   often used (useful for commands like 'help' or to
>   list all available commands etc)
>   self.obj - the object on which this command was defined. It is often
>   the same as self.caller.
> 
> A MUX command has the following possible syntax:
> 
>   name[ with several words][/switch[/switch..]] arg1[,arg2,...] [[=|,] arg[,..]]
> 
> The 'name[ with several words]' part is already dealt with by the
> cmdhandler at this point, and stored in self.cmdname (we don't use
> it here). The rest of the command is stored in self.args, which can
> start with the switch indicator /.
> 
> This parser breaks self.args into its constituents and stores them in the
> following variables:
>   self.switches = [list of /switches (without the /)]
>   self.raw = This is the raw argument input, including switches
>   self.args = This is re-defined to be everything *except* the switches
>   self.lhs = Everything to the left of = (lhs:'left-hand side'). If
>   no = is found, this is identical to self.args.
>   self.rhs: Everything to the right of = (rhs:'right-hand side').
>   If no '=' is found, this is None.
>   self.lhslist - [self.lhs split into a list by comma]
>   self.rhslist - [list of self.rhs split into a list by comma]
>   self.arglist = [list of space-separated args (stripped, including '=' if it exists)]
> 
>   All args and list members are stripped of excess whitespace around the
>   strings, but case is preserved.



-------------------

## MuxPlayerCommand

**Source:** [evennia/commands/default/muxcommand.py#L166](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L166)

> This is an on-Player version of the MuxCommand. Since these commands sit
> on Players rather than on Characters/Objects, we need to check
> this in the parser.
> 
> Player commands are available also when puppeting a Character, it's
> just that they are applied with a lower priority and are always
> available, also when disconnected from a character (i.e. "ooc").
> 
> This class makes sure that caller is always a Player object, while
> creating a new property "character" that is set only if a
> character is actually attached to this Player and Session.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### MuxPlayerCommand.at_post_cmd

```python
at_post_cmd(self)
```
**Source:** [evennia/commands/default/muxcommand.py#L39](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L39)

> This hook is called after the command has finished executing
> (after self.func()).

### MuxPlayerCommand.at_pre_cmd

```python
at_pre_cmd(self)
```
**Source:** [evennia/commands/default/muxcommand.py#L33](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L33)

> This hook is called before self.parse() on all commands

### MuxPlayerCommand.func

```python
func(self)
```
**Source:** [evennia/commands/default/muxcommand.py#L131](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L131)

> This is the hook function that actually does all the work. It is called
> by the cmdhandler right after self.parser() finishes, and so has access
> to all the variables defined therein.

### MuxPlayerCommand.has_perm

```python
has_perm(self, srcobj=None)
```
**Source:** [evennia/commands/default/muxcommand.py#L24](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L24)

> This is called by the cmdhandler to determine
> if srcobj is allowed to execute this command.
> We just show it here for completeness - we
> are satisfied using the default check in Command.

### MuxPlayerCommand.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/muxcommand.py#L180](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L180)

> We run the parent parser as usual, then fix the result





