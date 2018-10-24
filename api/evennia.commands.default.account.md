
**Source:** [evennia/commands/default/account.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L0) | **[^up](evennia.commands.default)**

-------------------

Account (OOC) commands. These are stored on the Account object
and self.caller is thus always an Account, not an Object/Character.

These commands go in the AccountCmdset and are accessible also
when puppeting a Character (although with lower priority)

These commands use the account_caller property which tells the command
parent (MuxCommand, usually) to setup caller correctly. They use
self.account to make sure to always use the account object rather than
self.caller (which change depending on the level you are calling from)
The property self.character can be used to access the character when
these commands are triggered with a connected character (such as the
case of the @ooc command), it is None if we are OOC.

Note that under MULTISESSION_MODE > 2, Account commands should use
self.msg() and similar methods to reroute returns to the correct
method. Otherwise all text will be returned to all connected sessions.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Sequence
  - newrange
- [Command](evennia.commands.command#command)
  - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
    - _**[CmdCharCreate](evennia.commands.default.account#cmdcharcreate)**_
    - _**[CmdCharDelete](evennia.commands.default.account#cmdchardelete)**_
    - _**[CmdColorTest](evennia.commands.default.account#cmdcolortest)**_
    - _**[CmdIC](evennia.commands.default.account#cmdic)**_
    - _**[CmdOption](evennia.commands.default.account#cmdoption)**_
    - _**[CmdPassword](evennia.commands.default.account#cmdpassword)**_
    - _**[CmdQuell](evennia.commands.default.account#cmdquell)**_
    - _**[CmdQuit](evennia.commands.default.account#cmdquit)**_
    - _**[CmdSessions](evennia.commands.default.account#cmdsessions)**_
    - _**[CmdWho](evennia.commands.default.account#cmdwho)**_
    - _**[MuxAccountLookCommand](evennia.commands.default.account#muxaccountlookcommand)**_
      - _**[CmdOOC](evennia.commands.default.account#cmdooc)**_
      - _**[CmdOOCLook](evennia.commands.default.account#cmdooclook)**_

-------------------

*No functions found.*

-------------------

## CmdCharCreate
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L111)]


 > create a new character

 > Usage:
  @charcreate <charname> [= desc]

 > Create a new character, optionally giving it a description. You
 > may use upper-case letters in the name - you will nevertheless
 > always be able to access your character using lower-case letters
 > if you want.



### CmdCharCreate.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdCharCreate.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L130)]

```python
func(self)
```


 > create the new character



-------------------

## CmdCharDelete
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L177)]


 > delete a character - this cannot be undone!

 > Usage:
  @chardelete <charname>

 > Permanently deletes one of your characters.



### CmdCharDelete.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdCharDelete.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L190)]

```python
func(self)
```


 > delete the character



-------------------

## CmdColorTest
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L693)]


 > testing which colors your client support

 > Usage:
  @color ansi||xterm256

 > Prints a color map along with in-mud color codes to use to produce
 > them.  It also tests what is supported in your client. Choices are
 > 16-color ansi (supported in most muds) or the 256-color xterm256
 > standard. No checking is done to determine your client supports
 > color - if not you will see rubbish appear.



### CmdColorTest.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdColorTest.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L737)]

```python
func(self)
```


 > Show color tables

### CmdColorTest.table_format
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L721)]

```python
table_format(self, table)
```


 > Helper method to format the ansi/xterm256 tables.
 > Takes a table of columns [[val,val,...],[val,val,...],...]



-------------------

## CmdIC
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L229)]


 > control an object you have permission to puppet

 > Usage:
  @ic <character>

 > Go in-character (IC) as a given Character.

 > This will attempt to "become" a different object assuming you have
 > the right to do so. Note that it's the ACCOUNT character that puppets
 > characters/objects and which needs to have the correct permission!

 > You cannot become an object that is already controlled by another
 > account. In principle <character> can be any in-game object as long
 > as you the account have access right to puppet it.



### CmdIC.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdIC.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L256)]

```python
func(self)
```


 > Main puppet method



-------------------

## CmdOOC
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L292)]


 > stop puppeting and go ooc

 > Usage:
  @ooc

 > Go out-of-character (OOC).

 > This will leave your current character and put you in a incorporeal OOC state.



### CmdOOC.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdOOC.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L312)]

```python
func(self)
```


 > Implement function

### CmdOOC.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L46)]

```python
parse(self)
```


 > Custom parsing



-------------------

## CmdOOCLook
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L76)]


 > look while out-of-character

 > Usage:
  look

 > Look in the ooc state.



### CmdOOCLook.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdOOCLook.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L99)]

```python
func(self)
```


 > implement the ooc look command

### CmdOOCLook.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L46)]

```python
parse(self)
```


 > Custom parsing



-------------------

## CmdOption
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L455)]


 > Set an account option

 > Usage:
  @option[/save] [name = value]

 > Switches:
  save - Save the current option settings for future logins.
  clear - Clear the saved options.

 > This command allows for viewing and setting client interface
 > settings. Note that saved options may not be able to be used if
 > later connecting with a client with different capabilities.



### CmdOption.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdOption.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L480)]

```python
func(self)
```


 > Implements the command



-------------------

## CmdPassword
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L610)]


 > change your password

 > Usage:
  @password <old password> = <new password>

 > Changes your password. Make sure to pick a safe one.



### CmdPassword.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdPassword.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L625)]

```python
func(self)
```


 > hook function.



-------------------

## CmdQuell
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L804)]


 > use character's permissions instead of account's

 > Usage:
  quell
  unquell

 > Normally the permission level of the Account is used when puppeting a
 > Character/Object to determine access. This command will switch the lock
 > system to make use of the puppeted Object's permissions instead. This is
 > useful mainly for testing.
 > Hierarchical permission quelling only work downwards, thus an Account cannot
 > use a higher-permission Character to escalate their permission level.
 > Use the unquell command to revert back to normal operation.



### CmdQuell.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdQuell.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L840)]

```python
func(self)
```


 > Perform the command



-------------------

## CmdQuit
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L651)]


 > quit the game

 > Usage:
  @quit

 > Switch:
  all - disconnect all connected sessions

 > Gracefully disconnect your current session from the
 > game. Use the /all switch to disconnect from all sessions.



### CmdQuit.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdQuit.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L671)]

```python
func(self)
```


 > hook function



-------------------

## CmdSessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L342)]


 > check your connected session(s)

 > Usage:
  @sessions

 > Lists the sessions currently connected to your account.



### CmdSessions.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdSessions.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L359)]

```python
func(self)
```


 > Implement function



-------------------

## CmdWho
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L377)]


 > list who is currently online

 > Usage:
  who
  doing

 > Shows who is currently online. Doing is an alias that limits info
 > also for those with all permissions.



### CmdWho.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdWho.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L396)]

```python
func(self)
```


 > Get all connected accounts by polling session.



-------------------

## MuxAccountLookCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L39)]


 > Custom parent (only) parsing for OOC looking, sets a "playable"
 > property on the command based on the parsing.



### MuxAccountLookCommand.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### MuxAccountLookCommand.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L46)]

```python
parse(self)
```


 > Custom parsing





