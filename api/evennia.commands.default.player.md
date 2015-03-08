
**Source:** [evennia/commands/default/player.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L0) | **[^up](evennia.commands.default)**

-------------------

Player (OOC) commands. These are stored on the Player object
and self.caller is thus always a Player, not an Object/Character.

These commands go in the PlayerCmdset and are accessible also
when puppeting a Character (although with lower priority)

These commands use the MuxCommandOOC parent that makes sure
to setup caller correctly. They use self.player to make sure
to always use the player object rather than self.caller (which
change depending on the level you are calling from)
The property self.character can be used to
access the character when these commands are triggered with
a connected character (such as the case of the @ooc command), it
is None if we are OOC.

Note that under MULTISESSION_MODE > 2, Player- commands should use
self.msg() and similar methods to reroute returns to the correct
method. Otherwise all text will be returned to all connected sessions.

-------------------

**Module global variables**

- **PERMISSION_HIERARCHY_LOWER**
- **MAX_NR_CHARACTERS**
- **MULTISESSION_MODE**
- **BASE_PLAYER_TYPECLASS**
- **perm**
- **PERMISSION_HIERARCHY**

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L155)]


 > create a new character

 > Usage:
  @charcreate <charname> [= desc]

 > Create a new character, optionally giving it a description. You
 > may use upper-case letters in the name - you will nevertheless
 > always be able to access your character using lower-case letters
 > if you want.

('CmdCharCreate', '### CmdCharCreate.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdCharCreate.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L171)]

```python
func(self)
```


 > create the new character



-------------------

## CmdColorTest
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L540)]


 > testing which colors your client support

 > Usage:
  @color ansi|xterm256

 > Prints a color map along with in-mud color codes to use to produce
 > them.  It also tests what is supported in your client. Choices are
 > 16-color ansi (supported in most muds) or the 256-color xterm256
 > standard. No checking is done to determine your client supports
 > color - if not you will see rubbish appear.

('CmdColorTest', '### CmdColorTest.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdColorTest.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L574)]

```python
func(self)
```


 > Show color tables

### CmdColorTest.table_format
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L558)]

```python
table_format(self, table=None)
```


 > Helper method to format the ansi/xterm256 tables.
 > Takes a table of columns [[val,val,...],[val,val,...],...]



-------------------

## CmdEncoding
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L408)]


 > set which text encoding to use

 > Usage:
  @encoding/switches [<encoding>]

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

('CmdEncoding', '### CmdEncoding.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdEncoding.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L435)]

```python
func(self)
```


 > Sets the encoding.



-------------------

## CmdIC
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L207)]


 > control an object you have permission to puppet

 > Usage:
  @ic <character>

 > Go in-character (IC) as a given Character.

 > This will attempt to "become" a different object assuming you have
 > the right to do so. Note that it's the PLAYER character that puppets
 > characters/objects and which needs to have the correct permission!

 > You cannot become an object that is already controlled by another
 > player. In principle <character> can be any in-game object as long
 > as you the player have access right to puppet it.

('CmdIC', '### CmdIC.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdIC.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L231)]

```python
func(self)
```


 > Main puppet method



-------------------

## CmdOOC
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L259)]


 > stop puppeting and go ooc

 > Usage:
  @ooc

 > Go out-of-character (OOC).

 > This will leave your current character and put you in a incorporeal OOC state.

('CmdOOC', '### CmdOOC.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdOOC.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L276)]

```python
func(self)
```


 > Implement function



-------------------

## CmdOOCLook
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L47)]


 > look while out-of-character

 > Usage:
  look

 > Look in the ooc state.

('CmdOOCLook', '### CmdOOCLook.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdOOCLook.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L139)]

```python
func(self)
```


 > implement the ooc look command

### CmdOOCLook.look_target
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L67)]

```python
look_target(self)
```


 > Hook method for when an argument is given.

### CmdOOCLook.no_look_target
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L80)]

```python
no_look_target(self)
```


 > Hook method for default look without a specified target



-------------------

## CmdPassword
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L471)]


 > change your password

 > Usage:
  @password <old password> = <new password>

 > Changes your password. Make sure to pick a safe one.

('CmdPassword', '### CmdPassword.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdPassword.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L483)]

```python
func(self)
```


 > hook function.



-------------------

## CmdQuell
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L622)]


 > use character's permissions instead of player's

 > Usage:
  quell
  unquell

 > Normally the permission level of the Player is used when puppeting a
 > Character/Object to determine access. This command will switch the lock
 > system to make use of the puppeted Object's permissions instead. This is
 > useful mainly for testing.
 > Hierarchical permission quelling only work downwards, thus a Player cannot
 > use a higher-permission Character to escalate their permission level.
 > Use the unquell command to revert back to normal operation.

('CmdQuell', '### CmdQuell.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdQuell.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L655)]

```python
func(self)
```


 > Perform the command



-------------------

## CmdQuit
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L502)]


 > quit the game

 > Usage:
  @quit

 > Switch:
  all - disconnect all connected sessions

 > Gracefully disconnect your current session from the
 > game. Use the /all switch to disconnect from all sessions.

('CmdQuit', '### CmdQuit.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdQuit.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L519)]

```python
func(self)
```


 > hook function



-------------------

## CmdSessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L298)]


 > check your connected session(s)

 > Usage:
  @sessions

 > Lists the sessions currently connected to your account.

('CmdSessions', '### CmdSessions.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdSessions.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L312)]

```python
func(self)
```


 > Implement function



-------------------

## CmdWho
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L333)]


 > list who is currently online

 > Usage:
  who
  doing

 > Shows who is currently online. Doing is an alias that limits info
 > also for those with all permissions.

('CmdWho', '### CmdWho.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdWho.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/player.py#L349)]

```python
func(self)
```


 > Get all connected players by polling session.





