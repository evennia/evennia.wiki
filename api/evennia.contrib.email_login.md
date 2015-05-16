
**Source:** [evennia/contrib/email_login.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L0) | **[^up](evennia.contrib)**

-------------------

Email-based login system

Evennia contrib - Griatch 2012


This is a variant of the login system that requires an email-address
instead of a username to login.

This used to be the default Evennia login before replacing it with a
more standard username + password system (having to supply an email
for some reason caused a lot of confusion when people wanted to expand
on it. The email is not strictly needed internally, nor is any
confirmation email sent out anyway).


Installation is simple:

To your settings file, add/edit the line:

```python
CMDSET_UNLOGGEDIN = "contrib.email-login.UnloggedinCmdSet"
```

That's it. Reload the server and try to log in to see it.

The initial login "graphic" will still not mention email addresses
after this change. The login splashscreen is taken from strings in
the module given by settings.CONNECTION_SCREEN_MODULE.

-------------------

**Module global variables**

- **CMD_LOGINSTART**
- **MULTISESSION_MODE**
- **CONNECTION_SCREEN_MODULE**
- **CONNECTION_SCREEN**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[UnloggedinCmdSet](evennia.contrib.email_login#unloggedincmdset)**_
- AbstractUser
  - [PlayerDB](evennia.players.models#playerdb)
- [Command](evennia.commands.command#command)
  - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
    - _**[CmdUnconnectedConnect](evennia.contrib.email_login#cmdunconnectedconnect)**_
    - _**[CmdUnconnectedCreate](evennia.contrib.email_login#cmdunconnectedcreate)**_
    - _**[CmdUnconnectedHelp](evennia.contrib.email_login#cmdunconnectedhelp)**_
    - _**[CmdUnconnectedLook](evennia.contrib.email_login#cmdunconnectedlook)**_
    - _**[CmdUnconnectedQuit](evennia.contrib.email_login#cmdunconnectedquit)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ChannelDB](evennia.comms.models#channeldb)
  - [ObjectDB](evennia.objects.models#objectdb)
  - [PlayerDB](evennia.players.models#playerdb)
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

-------------------

*No functions found.*

-------------------

## CmdUnconnectedConnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L60)]


 > Connect to the game.

 > Usage (at login screen):
  connect <email> <password>

 > Use the create command to first create an account before logging in.



### CmdUnconnectedConnect.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnconnectedConnect.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L73)]

```python
func(self)
```


 > Uses the Django admin api. Note that unlogged-in commands
 > have a unique position in that their `func()` receives
 > a session object instead of a `source_object` like all
 > other types of logged-in commands (this is because
 > there is no object yet before the player has logged in)



-------------------

## CmdUnconnectedCreate
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L120)]


 > Create a new account.

 > Usage (at login screen):
  create "playername" <email> <password>

 > This creates a new player account.



### CmdUnconnectedCreate.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnconnectedCreate.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L158)]

```python
func(self)
```


 > Do checks and create account

### CmdUnconnectedCreate.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L134)]

```python
parse(self)
```


 > The parser must handle the multiple-word player
 > name enclosed in quotes:
  connect "Long name with many words" my@myserv.com mypassw



-------------------

## CmdUnconnectedHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L297)]


 > This is an unconnected version of the help command,
 > for simplicity. It shows a pane of info.



### CmdUnconnectedHelp.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnconnectedHelp.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L306)]

```python
func(self)
```


 > Shows help



-------------------

## CmdUnconnectedLook
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L281)]


 > This is an unconnected version of the `look` command for simplicity.

 > This is called by the server and kicks everything in gear.
 > All it does is display the connect screen.



### CmdUnconnectedLook.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnconnectedLook.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L292)]

```python
func(self)
```


 > Show the connect screen.



-------------------

## CmdUnconnectedQuit
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L264)]


 > We maintain a different version of the `quit` command
 > here for unconnected players for the sake of simplicity. The logged in
 > version is a bit more complicated.



### CmdUnconnectedQuit.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnconnectedQuit.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L274)]

```python
func(self)
```


 > Simply close the connection.



-------------------

## UnloggedinCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L341)]


 > Sets up the unlogged cmdset.



### UnloggedinCmdSet.`__init__`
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





### UnloggedinCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/email_login.py#L348)]

```python
at_cmdset_creation(self)
```


 > Populate the cmdset





