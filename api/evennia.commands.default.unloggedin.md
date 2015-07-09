
**Source:** [evennia/commands/default/unloggedin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L0) | **[^up](evennia.commands.default)**

-------------------

Commands that are available from the connect screen.

-------------------

**Module global variables**

- **CMD_LOGINSTART**
- **MULTISESSION_MODE**
- **CONNECTION_SCREEN_MODULE**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict (_builtin_)
  - defaultdict
- AbstractUser
  - [PlayerDB](evennia.players.models#playerdb)
- [Command](evennia.commands.command#command)
  - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
    - _**[CmdUnconnectedConnect](evennia.commands.default.unloggedin#cmdunconnectedconnect)**_
    - _**[CmdUnconnectedCreate](evennia.commands.default.unloggedin#cmdunconnectedcreate)**_
    - _**[CmdUnconnectedEncoding](evennia.commands.default.unloggedin#cmdunconnectedencoding)**_
    - _**[CmdUnconnectedHelp](evennia.commands.default.unloggedin#cmdunconnectedhelp)**_
    - _**[CmdUnconnectedLook](evennia.commands.default.unloggedin#cmdunconnectedlook)**_
    - _**[CmdUnconnectedQuit](evennia.commands.default.unloggedin#cmdunconnectedquit)**_
    - _**[CmdUnconnectedScreenreader](evennia.commands.default.unloggedin#cmdunconnectedscreenreader)**_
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L76)]


 > connect to the game

 > Usage (at login screen):
  connect playername password
  connect "player name" "pass word"

 > Use the create command to first create an account before logging in.

 > If you have spaces in your name, enclose it in quotes.



### CmdUnconnectedConnect.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnconnectedConnect.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L93)]

```python
func(self)
```


 > Uses the Django admin api. Note that unlogged-in commands
 > have a unique position in that their func() receives
 > a session object instead of a source_object like all
 > other types of logged-in commands (this is because
 > there is no object yet before the player has logged in)



-------------------

## CmdUnconnectedCreate
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L192)]


 > create a new player account

 > Usage (at login screen):
  create <playername> <password>
  create "player name" "pass word"

 > This creates a new player account.

 > If you have spaces in your name, enclose it in quotes.



### CmdUnconnectedCreate.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnconnectedCreate.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L209)]

```python
func(self)
```


 > Do checks and create account



-------------------

## CmdUnconnectedEncoding
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L377)]


 > set which text encoding to use in unconnected-in state

 > Usage:
  encoding/switches [<encoding>]

 > Switches:
  clear - clear your custom encoding


 > This sets the text encoding for communicating with Evennia. This is mostly
 > an issue only if you want to use non-ASCII characters (i.e. letters/symbols
 > not found in English). If you see that your characters look strange (or you
 > get encoding errors), you should use this command to set the server
 > encoding to be the same used in your client program.

 > Common encodings are utf-8 (default), latin-1, ISO-8859-1 etc.

 > If you don't submit an encoding, the current encoding will be displayed
 > instead.



### CmdUnconnectedEncoding.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnconnectedEncoding.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L404)]

```python
func(self)
```


 > Sets the encoding.



-------------------

## CmdUnconnectedHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L338)]


 > get help when in unconnected-in state

 > Usage:
  help

 > This is an unconnected version of the help command,
 > for simplicity. It shows a pane of info.



### CmdUnconnectedHelp.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnconnectedHelp.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L352)]

```python
func(self)
```


 > Shows help



-------------------

## CmdUnconnectedLook
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L314)]


 > look when in unlogged-in state

 > Usage:
  look

 > This is an unconnected version of the look command for simplicity.

 > This is called by the server and kicks everything in gear.
 > All it does is display the connect screen.



### CmdUnconnectedLook.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnconnectedLook.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L330)]

```python
func(self)
```


 > Show the connect screen.



-------------------

## CmdUnconnectedQuit
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L292)]


 > quit when in unlogged-in state

 > Usage:
  quit

 > We maintain a different version of the quit command
 > here for unconnected players for the sake of simplicity. The logged in
 > version is a bit more complicated.



### CmdUnconnectedQuit.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnconnectedQuit.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L307)]

```python
func(self)
```


 > Simply close the connection.



-------------------

## CmdUnconnectedScreenreader
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L439)]


 > Activate screenreader mode.

 > Usage:
  screenreader

 > Used to flip screenreader mode on and off before logging in (when
 > logged in, use @option screenreader on).



### CmdUnconnectedScreenreader.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnconnectedScreenreader.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L452)]

```python
func(self)
```


 > Flips screenreader setting.





