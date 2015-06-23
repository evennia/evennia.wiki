
**Source:** [evennia/commands/default/general.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L0) | **[^up](evennia.commands.default)**

-------------------

General Character commands usually availabe to all characters

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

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

-------------------

*No functions found.*

-------------------

## CmdAccess
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L445)]


 > show your current game access

 > Usage:
  access

 > This command shows you the permission hierarchy and
 > which permission groups you are a member of.



### CmdAccess.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdAccess.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L460)]

```python
func(self)
```


 > Load the permission groups



-------------------

## CmdDesc
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L339)]


 > describe yourself

 > Usage:
  desc <description>

 > Add a description to yourself. This
 > will be visible to people when they
 > look at you.



### CmdDesc.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdDesc.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L354)]

```python
func(self)
```


 > add the description



-------------------

## CmdDrop
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L260)]


 > drop something

 > Usage:
  drop <obj>

 > Lets you drop an object from your inventory into the
 > location you are currently in.



### CmdDrop.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdDrop.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L275)]

```python
func(self)
```


 > Implement command



-------------------

## CmdGet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L213)]


 > pick up something

 > Usage:
  get <obj>

 > Picks up an object from your location and puts it in
 > your inventory.



### CmdGet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdGet.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L228)]

```python
func(self)
```


 > implements the command.



-------------------

## CmdGive
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L300)]


 > give away something to someone

 > Usage:
  give <inventory obj> = <target>

 > Gives an items from your inventory to another character,
 > placing it in their inventory.



### CmdGive.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdGive.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L314)]

```python
func(self)
```


 > Implement give



-------------------

## CmdHome
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L15)]


 > move to your character's home location

 > Usage:
  home

 > Teleports you to your home location.



### CmdHome.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdHome.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L29)]

```python
func(self)
```


 > Implement the command



-------------------

## CmdInventory
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L183)]


 > view inventory

 > Usage:
  inventory
  inv

 > Shows your inventory.



### CmdInventory.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdInventory.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L198)]

```python
func(self)
```


 > check inventory



-------------------

## CmdLook
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L41)]


 > look at location or object

 > Usage:
  look
  look <obj>
  look *<player>

 > Observes your location or objects in your vicinity.



### CmdLook.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdLook.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L57)]

```python
func(self)
```


 > Handle the looking.



-------------------

## CmdNick
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L86)]


 > define a personal alias/nick

 > Usage:
  nick[/switches] <nickname> [= [<string>]]
  alias             ''

 > Switches:
  object   - alias an object
  player   - alias a player
  clearall - clear all your aliases
  list     - show all defined aliases (also "nicks" works)

#### Examples:
  nick hi = say Hello, I'm Sarah!
  nick/object tom = the tall man
  nick hi              (shows the nick substitution)
  nick hi =            (removes nick 'hi')

 > A 'nick' is a personal shortcut you create for your own use. When
 > you enter the nick, the alternative string will be sent instead.
 > The switches control in which situations the substitution will
 > happen. The default is that it will happen when you enter a
 > command. The 'object' and 'player' nick-types kick in only when
 > you use commands that requires an object or player as a target -
 > you can then use the nick to refer to them.

 > Note that no objects are actually renamed or changed by this
 > command - the nick is only available to you. If you want to
 > permanently add keywords to an object for everyone to use, you
 > need build privileges and to use the @alias command.



### CmdNick.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdNick.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L123)]

```python
func(self)
```


 > Create the nickname



-------------------

## CmdPose
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L402)]


 > strike a pose

 > Usage:
  pose <pose text>
  pose's <pose text>

#### Example:
  pose is standing by the wall, smiling.
  -> others will see:
  Tom is standing by the wall, smiling.

 > Describe an action being taken. The pose text will
 > automatically begin with your name.



### CmdPose.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdPose.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L435)]

```python
func(self)
```


 > Hook function

### CmdPose.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L422)]

```python
parse(self)
```


 > Custom parse the cases where the emote
 > starts with some special letter, such
 > as 's, at which we don't want to separate
 > the caller's name and the emote with a
 > space.



-------------------

## CmdSay
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L364)]


 > speak as your character

 > Usage:
  say <message>

 > Talk to those in your current location.



### CmdSay.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdSay.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L378)]

```python
func(self)
```


 > Run the say command





