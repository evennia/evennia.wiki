
**Source:** [evennia/commands/default/player.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L0) | **[^up](evennia.commands.default)**

-------------------

> Player (OOC) commands. These are stored on the Player object
> and self.caller is thus always a Player, not an Object/Character.
> 
> These commands go in the PlayerCmdset and are accessible also
> when puppeting a Character (although with lower priority)
> 
> These commands use the MuxCommandOOC parent that makes sure
> to setup caller correctly. They use self.player to make sure
> to always use the player object rather than self.caller (which
> change depending on the level you are calling from)
> The property self.character can be used to
> access the character when these commands are triggered with
> a connected character (such as the case of the @ooc command), it
> is None if we are OOC.
> 
> Note that under MULTISESSION_MODE > 2, Player- commands should use
> self.msg() and similar methods to reroute returns to the correct
> method. Otherwise all text will be returned to all connected sessions.

-------------------

**Module functions**



-------------------

 **Module classes**

- [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
  - [MuxPlayerCommand](evennia.commands.default.muxcommand#muxplayercommand)
    - _**[CmdCharCreate](evennia.commands.default.player#cmdcharcreate)**_
    - _**[CmdColorTest](evennia.commands.default.player#cmdcolortest)**_
    - _**[CmdEncoding](evennia.commands.default.player#cmdencoding)**_
    - _**[CmdIC](evennia.commands.default.player#cmdic)**_
    - _**[CmdOOC](evennia.commands.default.player#cmdooc)**_
    - _**[CmdOOCLook](evennia.commands.default.player#cmdooclook)**_
    - _**[CmdPassword](evennia.commands.default.player#cmdpassword)**_
    - _**[CmdQuell](evennia.commands.default.player#cmdquell)**_
    - _**[CmdQuit](evennia.commands.default.player#cmdquit)**_
    - _**[CmdSessions](evennia.commands.default.player#cmdsessions)**_
    - _**[CmdWho](evennia.commands.default.player#cmdwho)**_

_(classes found in this module are **bold**)_

-------------------



-------------------

## CmdCharCreate

**Source:** [evennia/commands/default/player.py#L155](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L155)

> create a new character
> 
> Usage:
>   @charcreate <charname> [= desc]
> 
> Create a new character, optionally giving it a description. You
> may use upper-case letters in the name - you will nevertheless
> always be able to access your character using lower-case letters
> if you want.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdCharCreate.func

```python
func(self)
```
**Source:** [evennia/commands/default/player.py#L171](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L171)

> create the new character



-------------------

## CmdColorTest

**Source:** [evennia/commands/default/player.py#L540](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L540)

> testing which colors your client support
> 
> Usage:
>   @color ansi|xterm256
> 
> Prints a color map along with in-mud color codes to use to produce
> them.  It also tests what is supported in your client. Choices are
> 16-color ansi (supported in most muds) or the 256-color xterm256
> standard. No checking is done to determine your client supports
> color - if not you will see rubbish appear.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdColorTest.func

```python
func(self)
```
**Source:** [evennia/commands/default/player.py#L574](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L574)

> Show color tables

### CmdColorTest.table_format

```python
table_format(self, table=None)
```
**Source:** [evennia/commands/default/player.py#L558](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L558)

> Helper method to format the ansi/xterm256 tables.
> Takes a table of columns [[val,val,...],[val,val,...],...]



-------------------

## CmdEncoding

**Source:** [evennia/commands/default/player.py#L408](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L408)

> set which text encoding to use
> 
> Usage:
>   @encoding/switches [<encoding>]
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





### CmdEncoding.func

```python
func(self)
```
**Source:** [evennia/commands/default/player.py#L435](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L435)

> Sets the encoding.



-------------------

## CmdIC

**Source:** [evennia/commands/default/player.py#L207](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L207)

> control an object you have permission to puppet
> 
> Usage:
>   @ic <character>
> 
> Go in-character (IC) as a given Character.
> 
> This will attempt to "become" a different object assuming you have
> the right to do so. Note that it's the PLAYER character that puppets
> characters/objects and which needs to have the correct permission!
> 
> You cannot become an object that is already controlled by another
> player. In principle <character> can be any in-game object as long
> as you the player have access right to puppet it.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdIC.func

```python
func(self)
```
**Source:** [evennia/commands/default/player.py#L231](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L231)

> Main puppet method



-------------------

## CmdOOC

**Source:** [evennia/commands/default/player.py#L259](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L259)

> stop puppeting and go ooc
> 
> Usage:
>   @ooc
> 
> Go out-of-character (OOC).
> 
> This will leave your current character and put you in a incorporeal OOC state.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdOOC.func

```python
func(self)
```
**Source:** [evennia/commands/default/player.py#L276](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L276)

> Implement function



-------------------

## CmdOOCLook

**Source:** [evennia/commands/default/player.py#L47](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L47)

> look while out-of-character
> 
> Usage:
>   look
> 
> Look in the ooc state.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdOOCLook.func

```python
func(self)
```
**Source:** [evennia/commands/default/player.py#L139](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L139)

> implement the ooc look command

### CmdOOCLook.look_target

```python
look_target(self)
```
**Source:** [evennia/commands/default/player.py#L67](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L67)

> Hook method for when an argument is given.

### CmdOOCLook.no_look_target

```python
no_look_target(self)
```
**Source:** [evennia/commands/default/player.py#L80](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L80)

> Hook method for default look without a specified target



-------------------

## CmdPassword

**Source:** [evennia/commands/default/player.py#L471](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L471)

> change your password
> 
> Usage:
>   @password <old password> = <new password>
> 
> Changes your password. Make sure to pick a safe one.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdPassword.func

```python
func(self)
```
**Source:** [evennia/commands/default/player.py#L483](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L483)

> hook function.



-------------------

## CmdQuell

**Source:** [evennia/commands/default/player.py#L622](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L622)

> use character's permissions instead of player's
> 
> Usage:
>   quell
>   unquell
> 
> Normally the permission level of the Player is used when puppeting a
> Character/Object to determine access. This command will switch the lock
> system to make use of the puppeted Object's permissions instead. This is
> useful mainly for testing.
> Hierarchical permission quelling only work downwards, thus a Player cannot
> use a higher-permission Character to escalate their permission level.
> Use the unquell command to revert back to normal operation.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdQuell.func

```python
func(self)
```
**Source:** [evennia/commands/default/player.py#L655](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L655)

> Perform the command



-------------------

## CmdQuit

**Source:** [evennia/commands/default/player.py#L502](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L502)

> quit the game
> 
> Usage:
>   @quit
> 
> Switch:
>   all - disconnect all connected sessions
> 
> Gracefully disconnect your current session from the
> game. Use the /all switch to disconnect from all sessions.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdQuit.func

```python
func(self)
```
**Source:** [evennia/commands/default/player.py#L519](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L519)

> hook function



-------------------

## CmdSessions

**Source:** [evennia/commands/default/player.py#L298](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L298)

> check your connected session(s)
> 
> Usage:
>   @sessions
> 
> Lists the sessions currently connected to your account.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdSessions.func

```python
func(self)
```
**Source:** [evennia/commands/default/player.py#L312](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L312)

> Implement function



-------------------

## CmdWho

**Source:** [evennia/commands/default/player.py#L333](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L333)

> list who is currently online
> 
> Usage:
>   who
>   doing
> 
> Shows who is currently online. Doing is an alias that limits info
> also for those with all permissions.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdWho.func

```python
func(self)
```
**Source:** [evennia/commands/default/player.py#L349](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L349)

> Get all connected players by polling session.





