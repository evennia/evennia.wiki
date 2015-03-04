
**Source:** [evennia/commands/default/general.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L0) | **[^up](evennia.commands.default)**

-------------------

> General Character commands usually availabe to all characters

-------------------

**Module functions**



-------------------

 **Module classes**

- [Command](evennia.commands.command#command)
  - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
    - _**[CmdAccess](evennia.commands.default.general#cmdaccess)**_
    - _**[CmdDesc](evennia.commands.default.general#cmddesc)**_
    - _**[CmdDrop](evennia.commands.default.general#cmddrop)**_
    - _**[CmdGet](evennia.commands.default.general#cmdget)**_
    - _**[CmdGive](evennia.commands.default.general#cmdgive)**_
    - _**[CmdHome](evennia.commands.default.general#cmdhome)**_
    - _**[CmdInventory](evennia.commands.default.general#cmdinventory)**_
    - _**[CmdLook](evennia.commands.default.general#cmdlook)**_
    - _**[CmdNick](evennia.commands.default.general#cmdnick)**_
    - _**[CmdPose](evennia.commands.default.general#cmdpose)**_
    - _**[CmdSay](evennia.commands.default.general#cmdsay)**_

_(classes found in this module are **bold**)_

-------------------



-------------------

## CmdAccess

**Source:** [evennia/commands/default/general.py#L437](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L437)

> show your current game access
> 
> Usage:
>   access
> 
> This command shows you the permission hierarchy and
> which permission groups you are a member of.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdAccess.func

```python
func(self)
```
**Source:** [evennia/commands/default/general.py#L452](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L452)

> Load the permission groups



-------------------

## CmdDesc

**Source:** [evennia/commands/default/general.py#L331](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L331)

> describe yourself
> 
> Usage:
>   desc <description>
> 
> Add a description to yourself. This
> will be visible to people when they
> look at you.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdDesc.func

```python
func(self)
```
**Source:** [evennia/commands/default/general.py#L346](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L346)

> add the description



-------------------

## CmdDrop

**Source:** [evennia/commands/default/general.py#L252](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L252)

> drop something
> 
> Usage:
>   drop <obj>
> 
> Lets you drop an object from your inventory into the
> location you are currently in.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdDrop.func

```python
func(self)
```
**Source:** [evennia/commands/default/general.py#L267](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L267)

> Implement command



-------------------

## CmdGet

**Source:** [evennia/commands/default/general.py#L205](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L205)

> pick up something
> 
> Usage:
>   get <obj>
> 
> Picks up an object from your location and puts it in
> your inventory.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdGet.func

```python
func(self)
```
**Source:** [evennia/commands/default/general.py#L220](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L220)

> implements the command.



-------------------

## CmdGive

**Source:** [evennia/commands/default/general.py#L292](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L292)

> give away something to someone
> 
> Usage:
>   give <inventory obj> = <target>
> 
> Gives an items from your inventory to another character,
> placing it in their inventory.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdGive.func

```python
func(self)
```
**Source:** [evennia/commands/default/general.py#L306](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L306)

> Implement give



-------------------

## CmdHome

**Source:** [evennia/commands/default/general.py#L15](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L15)

> move to your character's home location
> 
> Usage:
>   home
> 
> Teleports you to your home location.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdHome.func

```python
func(self)
```
**Source:** [evennia/commands/default/general.py#L29](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L29)

> Implement the command



-------------------

## CmdInventory

**Source:** [evennia/commands/default/general.py#L175](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L175)

> view inventory
> 
> Usage:
>   inventory
>   inv
> 
> Shows your inventory.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdInventory.func

```python
func(self)
```
**Source:** [evennia/commands/default/general.py#L190](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L190)

> check inventory



-------------------

## CmdLook

**Source:** [evennia/commands/default/general.py#L41](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L41)

> look at location or object
> 
> Usage:
>   look
>   look <obj>
>   look *<player>
> 
> Observes your location or objects in your vicinity.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdLook.func

```python
func(self)
```
**Source:** [evennia/commands/default/general.py#L57](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L57)

> Handle the looking.



-------------------

## CmdNick

**Source:** [evennia/commands/default/general.py#L86](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L86)

> define a personal alias/nick
> 
> Usage:
>   nick[/switches] <nickname> = [<string>]
>   alias             ''
> 
> Switches:
>   object   - alias an object
>   player   - alias a player
>   clearall - clear all your aliases
>   list     - show all defined aliases (also "nicks" works)
> 
> #### Examples:
>   nick hi = say Hello, I'm Sarah!
>   nick/object tom = the tall man
> 
> A 'nick' is a personal shortcut you create for your own use. When
> you enter the nick, the alternative string will be sent instead.
> The switches control in which situations the substitution will
> happen. The default is that it will happen when you enter a
> command. The 'object' and 'player' nick-types kick in only when
> you use commands that requires an object or player as a target -
> you can then use the nick to refer to them.
> 
> Note that no objects are actually renamed or changed by this
> command - the nick is only available to you. If you want to
> permanently add keywords to an object for everyone to use, you
> need build privileges and to use the @alias command.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdNick.func

```python
func(self)
```
**Source:** [evennia/commands/default/general.py#L121](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L121)

> Create the nickname



-------------------

## CmdPose

**Source:** [evennia/commands/default/general.py#L394](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L394)

> strike a pose
> 
> Usage:
>   pose <pose text>
>   pose's <pose text>
> 
> Example:
>   pose is standing by the wall, smiling.
>   -> others will see:
>   Tom is standing by the wall, smiling.
> 
> Describe an action being taken. The pose text will
> automatically begin with your name.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdPose.func

```python
func(self)
```
**Source:** [evennia/commands/default/general.py#L427](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L427)

> Hook function

### CmdPose.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/general.py#L414](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L414)

> Custom parse the cases where the emote
> starts with some special letter, such
> as 's, at which we don't want to separate
> the caller's name and the emote with a
> space.



-------------------

## CmdSay

**Source:** [evennia/commands/default/general.py#L356](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L356)

> speak as your character
> 
> Usage:
>   say <message>
> 
> Talk to those in your current location.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdSay.func

```python
func(self)
```
**Source:** [evennia/commands/default/general.py#L370](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L370)

> Run the say command





