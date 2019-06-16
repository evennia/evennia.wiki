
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

- object
  - range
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
    - _**[CmdStyle](evennia.commands.default.account#cmdstyle)**_
    - _**[CmdWho](evennia.commands.default.account#cmdwho)**_
    - _**[MuxAccountLookCommand](evennia.commands.default.account#muxaccountlookcommand)**_
      - _**[CmdOOC](evennia.commands.default.account#cmdooc)**_
      - _**[CmdOOCLook](evennia.commands.default.account#cmdooclook)**_

-------------------

*No functions found.*

-------------------

## CmdCharCreate
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L112)]


 *create a new character*

 *Usage:*
  @charcreate <charname> [= desc]

 *Create a new character, optionally giving it a description. You*
 *may use upper-case letters in the name - you will nevertheless*
 *always be able to access your character using lower-case letters*
 *if you want.*



### CmdCharCreate.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdCharDelete
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L178)]


 *delete a character - this cannot be undone!*

 *Usage:*
  @chardelete <charname>

 *Permanently deletes one of your characters.*



### CmdCharDelete.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdColorTest
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L700)]


 *testing which colors your client support*

 *Usage:*
  @color ansi||xterm256

 *Prints a color map along with in-mud color codes to use to produce*
 *them.  It also tests what is supported in your client. Choices are*
 *16-color ansi (supported in most muds) or the 256-color xterm256*
 *standard. No checking is done to determine your client supports*
 *color - if not you will see rubbish appear.*



### CmdColorTest.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdIC
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L236)]


 *control an object you have permission to puppet*

 *Usage:*
  @ic <character>

 *Go in-character (IC) as a given Character.*

 *This will attempt to "become" a different object assuming you have*
 *the right to do so. Note that it's the ACCOUNT character that puppets*
 *characters/objects and which needs to have the correct permission!*

 *You cannot become an object that is already controlled by another*
 *account. In principle <character> can be any in-game object as long*
 *as you the account have access right to puppet it.*



### CmdIC.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdOOC
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L299)]


 *stop puppeting and go ooc*

 *Usage:*
  @ooc

 *Go out-of-character (OOC).*

 *This will leave your current character and put you in a incorporeal OOC state.*



### CmdOOC.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdOOCLook
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L77)]


 *look while out-of-character*

 *Usage:*
  look

 *Look in the ooc state.*



### CmdOOCLook.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdOption
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L462)]


 *Set an account option*

 *Usage:*
  @option[/save] [name = value]

 *Switches:*
  save - Save the current option settings for future logins.
  clear - Clear the saved options.

 *This command allows for viewing and setting client interface*
 *settings. Note that saved options may not be able to be used if*
 *later connecting with a client with different capabilities.*



### CmdOption.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdPassword
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L617)]


 *change your password*

 *Usage:*
  @password <old password> = <new password>

 *Changes your password. Make sure to pick a safe one.*



### CmdPassword.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdQuell
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L811)]


 *use character's permissions instead of account's*

 *Usage:*
  quell
  unquell

 *Normally the permission level of the Account is used when puppeting a*
 *Character/Object to determine access. This command will switch the lock*
 *system to make use of the puppeted Object's permissions instead. This is*
 *useful mainly for testing.*
 *Hierarchical permission quelling only work downwards, thus an Account cannot*
 *use a higher-permission Character to escalate their permission level.*
 *Use the unquell command to revert back to normal operation.*



### CmdQuell.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdQuit
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L658)]


 *quit the game*

 *Usage:*
  @quit

 *Switch:*
  all - disconnect all connected sessions

 *Gracefully disconnect your current session from the*
 *game. Use the /all switch to disconnect from all sessions.*



### CmdQuit.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdSessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L349)]


 *check your connected session(s)*

 *Usage:*
  @sessions

 *Lists the sessions currently connected to your account.*



### CmdSessions.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStyle
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L875)]


 *This sets up the basis for a MUX command. The idea*
 *is that most other Mux-related commands should just*
 *inherit from this and don't have to implement much*
 *parsing of their own unless they do something particularly*
 *advanced.*

 *Note that the class's __doc__ string (this text) is*
 *used by Evennia to create the automatic help entry for*
 *the command, so make sure to document consistently here.*



### CmdStyle.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdWho
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L384)]


 *list who is currently online*

 *Usage:*
  who
  doing

 *Shows who is currently online. Doing is an alias that limits info*
 *also for those with all permissions.*



### CmdWho.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## MuxAccountLookCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/account.py#L40)]


 *Custom parent (only) parsing for OOC looking, sets a "playable"*
 *property on the command based on the parsing.*



### MuxAccountLookCommand.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*









