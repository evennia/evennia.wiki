
**Source:** [evennia/commands/default/unloggedin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L0) | **[^up](evennia.commands.default)**

-------------------

> Commands that are available from the connect screen.

-------------------

**Module functions**



-------------------

 **Module classes**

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
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ChannelDB](evennia.comms.models#channeldb)
  - [ObjectDB](evennia.objects.models#objectdb)
  - [PlayerDB](evennia.players.models#playerdb)
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

_(classes found in this module are **bold**)_

-------------------



-------------------

## CmdUnconnectedConnect

**Source:** [evennia/commands/default/unloggedin.py#L24](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L24)

> connect to the game
> 
> Usage (at login screen):
>   connect playername password
>   connect "player name" "pass word"
> 
> Use the create command to first create an account before logging in.
> 
> If you have spaces in your name, enclose it in quotes.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdUnconnectedConnect.func

```python
func(self)
```
**Source:** [evennia/commands/default/unloggedin.py#L41](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L41)

> Uses the Django admin api. Note that unlogged-in commands
> have a unique position in that their func() receives
> a session object instead of a source_object like all
> other types of logged-in commands (this is because
> there is no object yet before the player has logged in)



-------------------

## CmdUnconnectedCreate

**Source:** [evennia/commands/default/unloggedin.py#L134](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L134)

> create a new player account
> 
> Usage (at login screen):
>   create <playername> <password>
>   create "player name" "pass word"
> 
> This creates a new player account.
> 
> If you have spaces in your name, enclose it in quotes.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdUnconnectedCreate.func

```python
func(self)
```
**Source:** [evennia/commands/default/unloggedin.py#L151](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L151)

> Do checks and create account



-------------------

## CmdUnconnectedEncoding

**Source:** [evennia/commands/default/unloggedin.py#L335](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L335)

> set which text encoding to use in unconnected-in state
> 
> Usage:
>   encoding/switches [<encoding>]
> 
> Switches:
>   clear - clear your custom encoding
> 
> 
> This sets the text encoding for communicating with Evennia. This is mostly
> an issue only if you want to use non-ASCII characters (i.e. letters/symbols
> not found in English). If you see that your characters look strange (or you
> get encoding errors), you should use this command to set the server
> encoding to be the same used in your client program.
> 
> Common encodings are utf-8 (default), latin-1, ISO-8859-1 etc.
> 
> If you don't submit an encoding, the current encoding will be displayed
> instead.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdUnconnectedEncoding.func

```python
func(self)
```
**Source:** [evennia/commands/default/unloggedin.py#L362](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L362)

> Sets the encoding.



-------------------

## CmdUnconnectedHelp

**Source:** [evennia/commands/default/unloggedin.py#L281](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L281)

> get help when in unconnected-in state
> 
> Usage:
>   help
> 
> This is an unconnected version of the help command,
> for simplicity. It shows a pane of info.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdUnconnectedHelp.func

```python
func(self)
```
**Source:** [evennia/commands/default/unloggedin.py#L295](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L295)

> Shows help



-------------------

## CmdUnconnectedLook

**Source:** [evennia/commands/default/unloggedin.py#L257](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L257)

> look when in unlogged-in state
> 
> Usage:
>   look
> 
> This is an unconnected version of the look command for simplicity.
> 
> This is called by the server and kicks everything in gear.
> All it does is display the connect screen.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdUnconnectedLook.func

```python
func(self)
```
**Source:** [evennia/commands/default/unloggedin.py#L273](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L273)

> Show the connect screen.



-------------------

## CmdUnconnectedQuit

**Source:** [evennia/commands/default/unloggedin.py#L235](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L235)

> quit when in unlogged-in state
> 
> Usage:
>   quit
> 
> We maintain a different version of the quit command
> here for unconnected players for the sake of simplicity. The logged in
> version is a bit more complicated.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdUnconnectedQuit.func

```python
func(self)
```
**Source:** [evennia/commands/default/unloggedin.py#L250](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L250)

> Simply close the connection.





