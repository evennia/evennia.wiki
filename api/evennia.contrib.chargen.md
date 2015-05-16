
**Source:** [evennia/contrib/chargen.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/chargen.py#L0) | **[^up](evennia.contrib)**

-------------------

Contribution - Griatch 2011

[Note - with the advent of MULTISESSION_MODE=2, this is not really
as necessary anymore - the ooclook and @charcreate commands in that
mode replaces this module with better functionality.]

This is a simple character creation commandset. A suggestion is to
test this together with menu_login, which doesn't create a Character
on its own. This shows some more info and gives the Player the option
to create a character without any more customizations than their name
(further options are unique for each game anyway).

Since this extends the OOC cmdset, logging in from the menu will
automatically drop the Player into this cmdset unless they logged off
while puppeting a Character already before.

Installation:

Read the instructions in contrib/examples/cmdset.py in
order to create a new default cmdset module for Evennia to use (copy
the template up one level, and change the settings file's relevant
variables to point to the cmdsets inside). If you already have such
a module you should of course use that.

Next import this module in your custom cmdset module and add the
following line to the end of OOCCmdSet's at_cmdset_creation():

   self.add(chargen.OOCCmdSetCharGen)

-------------------

**Module global variables**

- **CHARACTER_TYPECLASS**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [Command](evennia.commands.command#command)
    - _**[CmdOOCCharacterCreate](evennia.contrib.chargen#cmdooccharactercreate)**_
- [PlayerCmdSet](evennia.commands.default.cmdset_player#playercmdset)
  - _**[OOCCmdSetCharGen](evennia.contrib.chargen#ooccmdsetchargen)**_
- [CmdLook](evennia.commands.default.general#cmdlook)
  - _**[CmdOOCLook](evennia.contrib.chargen#cmdooclook)**_

-------------------

*No functions found.*

-------------------

## CmdOOCCharacterCreate
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/chargen.py#L130)]


 > creates a character

 > Usage:
  create <character name>

 > This will create a new character, assuming
 > the given character name does not already exist.



### CmdOOCCharacterCreate.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdOOCCharacterCreate.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/chargen.py#L144)]

```python
func(self)
```


 > Tries to create the Character object. We also put an
 > attribute on ourselves to remember it.



-------------------

## CmdOOCLook
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/chargen.py#L40)]


 > ooc look

 > Usage:
  look
  look <character>

 > This is an OOC version of the look command. Since a Player doesn't
 > have an in-game existence, there is no concept of location or
 > "self".

 > If any characters are available for you to control, you may look
 > at them with this command.



### CmdOOCLook.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdOOCLook.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/chargen.py#L61)]

```python
func(self)
```


 > Implements the ooc look command

 > We use an attribute _character_dbrefs on the player in order
 > to figure out which characters are "theirs". A drawback of this
 > is that only the CmdCharacterCreate command adds this attribute,
 > and thus e.g. player #1 will not be listed (although it will work).
 > Existence in this list does not depend on puppeting rights though,
 > that is checked by the @ic command directly.



-------------------

## OOCCmdSetCharGen
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/chargen.py#L187)]


 > Extends the default OOC cmdset.



### OOCCmdSetCharGen.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L160)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

#### Args:
 - **cmdsetobj** (Session, Player, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Player
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### OOCCmdSetCharGen.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/chargen.py#L191)]

```python
at_cmdset_creation(self)
```


 > Install everything from the default set, then overload





