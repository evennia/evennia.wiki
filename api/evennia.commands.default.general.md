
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
- ValueError
  - [NickTemplateInvalid](evennia.typeclasses.attributes#nicktemplateinvalid)

-------------------

*No functions found.*

-------------------

## CmdAccess
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L462)]


 > show your current game access

 > Usage:
  access

 > This command shows you the permission hierarchy and
 > which permission groups you are a member of.



### CmdAccess.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdAccess.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L477)]

```python
func(self)
```


 > Load the permission groups



-------------------

## CmdDesc
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L356)]


 > describe yourself

 > Usage:
  desc <description>

 > Add a description to yourself. This
 > will be visible to people when they
 > look at you.



### CmdDesc.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdDesc.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L371)]

```python
func(self)
```


 > add the description



-------------------

## CmdDrop
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L277)]


 > drop something

 > Usage:
  drop <obj>

 > Lets you drop an object from your inventory into the
 > location you are currently in.



### CmdDrop.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdDrop.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L292)]

```python
func(self)
```


 > Implement command



-------------------

## CmdGet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L231)]


 > pick up something

 > Usage:
  get <obj>

 > Picks up an object from your location and puts it in
 > your inventory.



### CmdGet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdGet.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L246)]

```python
func(self)
```


 > implements the command.



-------------------

## CmdGive
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L317)]


 > give away something to someone

 > Usage:
  give <inventory obj> = <target>

 > Gives an items from your inventory to another character,
 > placing it in their inventory.



### CmdGive.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdGive.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L331)]

```python
func(self)
```


 > Implement give



-------------------

## CmdHome
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L16)]


 > move to your character's home location

 > Usage:
  home

 > Teleports you to your home location.



### CmdHome.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdHome.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L30)]

```python
func(self)
```


 > Implement the command



-------------------

## CmdInventory
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L203)]


 > view inventory

 > Usage:
  inventory
  inv

 > Shows your inventory.



### CmdInventory.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdInventory.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L218)]

```python
func(self)
```


 > check inventory



-------------------

## CmdLook
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L42)]


 > look at location or object

 > Usage:
  look
  look <obj>
  look *<player>

 > Observes your location or objects in your vicinity.



### CmdLook.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdLook.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L58)]

```python
func(self)
```


 > Handle the looking.



-------------------

## CmdNick
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L74)]


 > define a personal alias/nick

 > Usage:
  nick[/switches] <string> [= [replacement_string]]
  nick[/switches] <template> = <replacement_template>
  nick/delete <string> or number
  nick/test <test string>

 > Switches:
  inputline - replace on the inputline (default)
  object    - replace on object-lookup
  player    - replace on player-lookup
  delete    - remove nick by number of by index given by /list
  clearall  - clear all nicks
  list      - show all defined aliases (also "nicks" works)
  test      - test input to see what it matches with

#### Examples:
  nick hi = say Hello, I'm Sarah!
  nick/object tom = the tall man
  nick build $1 $2 = @create/drop $1;$2     - (template)
  nick tell $1 $2=@page $1=$2               - (template)

 > A 'nick' is a personal string replacement. Use $1, $2, ... to catch arguments.
 > Put the last $-marker without an ending space to catch all remaining text. You
 > can also use unix-glob matching:

  * - matches everything
  ? - matches a single character
  [seq] - matches all chars in sequence
  [!seq] - matches everything not in sequence

 > Note that no objects are actually renamed or changed by this command - your nicks
 > are only available to you. If you want to permanently add keywords to an object
 > for everyone to use, you need build privileges and the @alias command.



### CmdNick.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdNick.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L117)]

```python
func(self)
```


 > Create the nickname



-------------------

## CmdPose
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L419)]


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
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdPose.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L452)]

```python
func(self)
```


 > Hook function

### CmdPose.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L439)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L381)]


 > speak as your character

 > Usage:
  say <message>

 > Talk to those in your current location.



### CmdSay.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L154)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdSay.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L395)]

```python
func(self)
```


 > Run the say command





