
**Source:** [evennia/contrib/menu_login.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L0) | **[^up](evennia.contrib)**

-------------------

Menu-driven login system

Contribution - Griatch 2011


This is an alternative login system for Evennia, using the
contrib.menusystem module. As opposed to the default system it doesn't
use emails for authentication and also don't auto-creates a Character
with the same name as the Player (instead assuming some sort of
character-creation to come next).


Install is simple:

To your settings file, add/edit the line:

CMDSET_UNLOGGEDIN = "contrib.menu_login.UnloggedInCmdSet"

That's it. Reload the server and try to log in to see it.

You will want to change the login "graphic", which defaults to give
information about commands which are not used in this version of the
login. You can change the screen used by editing
`mygame/server/conf/connection_screens.py`.

-------------------

**Module global variables**

- **CMD_LOGINSTART**
- **MULTISESSION_MODE**
- **CMD_NOMATCH**
- **CMD_NOINPUT**
- **LOGIN_SCREEN_HELP**
- **CONNECTION_SCREEN_MODULE**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[UnloggedInCmdSet](evennia.contrib.menu_login#unloggedincmdset)**_
  - [Command](evennia.commands.command#command)
    - _**[CmdBackToStart](evennia.contrib.menu_login#cmdbacktostart)**_
    - _**[CmdPasswordCreate](evennia.contrib.menu_login#cmdpasswordcreate)**_
    - _**[CmdPasswordCreateBack](evennia.contrib.menu_login#cmdpasswordcreateback)**_
    - _**[CmdPasswordSelect](evennia.contrib.menu_login#cmdpasswordselect)**_
    - _**[CmdPasswordSelectBack](evennia.contrib.menu_login#cmdpasswordselectback)**_
    - _**[CmdUnloggedinLook](evennia.contrib.menu_login#cmdunloggedinlook)**_
    - _**[CmdUnloggedinQuit](evennia.contrib.menu_login#cmdunloggedinquit)**_
    - _**[CmdUsernameCreate](evennia.contrib.menu_login#cmdusernamecreate)**_
    - _**[CmdUsernameSelect](evennia.contrib.menu_login#cmdusernameselect)**_
  - [MenuNode](evennia.contrib.menusystem#menunode)
  - [MenuTree](evennia.contrib.menusystem#menutree)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ObjectDB](evennia.objects.models#objectdb)
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

-------------------

*No functions found.*

-------------------

## CmdBackToStart
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L61)]


 > Step back to node0



### CmdBackToStart.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdBackToStart.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L68)]

```python
func(self)
```


 > Execute the command



-------------------

## CmdPasswordCreate
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L192)]


 > Handle the creation of a password. This also creates the actual Player/User object.



### CmdPasswordCreate.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdPasswordCreate.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L197)]

```python
func(self)
```


 > Execute  the command



-------------------

## CmdPasswordCreateBack
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L181)]


 > Step back from the password creation



### CmdPasswordCreateBack.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdPasswordCreateBack.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L186)]

```python
func(self)
```


 > Execute the command



-------------------

## CmdPasswordSelect
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L109)]


 > Handles the entering of a password and logs into the game.



### CmdPasswordSelect.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdPasswordSelect.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L116)]

```python
func(self)
```


 > Execute the command



-------------------

## CmdPasswordSelectBack
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L96)]


 > Steps back from the Password selection



### CmdPasswordSelectBack.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdPasswordSelectBack.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L103)]

```python
func(self)
```


 > Execute the command



-------------------

## CmdUnloggedinLook
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L336)]


 > An unloggedin version of the look command. This is called by the server
 > when the player first connects. It sets up the menu before handing off
 > to the menu's own look command..



### CmdUnloggedinLook.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnloggedinLook.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L347)]

```python
func(self)
```


 > Execute the menu



-------------------

## CmdUnloggedinQuit
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L272)]


 > We maintain a different version of the quit command
 > here for unconnected players for the sake of simplicity. The logged in
 > version is a bit more complicated.



### CmdUnloggedinQuit.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnloggedinQuit.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L282)]

```python
func(self)
```


 > Simply close the connection.



-------------------

## CmdUsernameCreate
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L152)]


 > Handle the creation of a valid username



### CmdUsernameCreate.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUsernameCreate.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L159)]

```python
func(self)
```


 > Execute the command



-------------------

## CmdUsernameSelect
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L73)]


 > Handles the entering of a username and
 > checks if it exists.



### CmdUsernameSelect.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUsernameSelect.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L81)]

```python
func(self)
```


 > Execute the command



-------------------

## UnloggedInCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L326)]


 > Cmdset for the unloggedin state



### UnloggedInCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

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





### UnloggedInCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menu_login.py#L331)]

```python
at_cmdset_creation(self)
```


 > Called when cmdset is first  created





