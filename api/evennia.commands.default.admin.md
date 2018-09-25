
**Source:** [evennia/commands/default/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L0) | **[^up](evennia.commands.default)**

-------------------

Admin commands

-------------------

**Module global variables**

- **IPREGEX**
- **PERMISSION_HIERARCHY**
- **p**

-------------------

**Module functions**

- [list_bans](evennia.commands.default.admin#list_bans)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- [Command](evennia.commands.command#command)
  - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
    - _**[CmdBan](evennia.commands.default.admin#cmdban)**_
    - _**[CmdBoot](evennia.commands.default.admin#cmdboot)**_
    - _**[CmdDelAccount](evennia.commands.default.admin#cmddelaccount)**_
    - _**[CmdEmit](evennia.commands.default.admin#cmdemit)**_
    - _**[CmdNewPassword](evennia.commands.default.admin#cmdnewpassword)**_
    - _**[CmdPerm](evennia.commands.default.admin#cmdperm)**_
    - _**[CmdUnban](evennia.commands.default.admin#cmdunban)**_
    - _**[CmdWall](evennia.commands.default.admin#cmdwall)**_
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

-------------------

### list_bans
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L104)]

```python
list_bans(banlist)
```


 > Helper function to display a list of active bans. Input argument
 > is the banlist read into the two commands @ban and @unban below.



-------------------

## CmdBan
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L120)]


 > ban an account from the server

 > Usage:
  @ban [<name or ip> [: reason]]

 > Without any arguments, shows numbered list of active bans.

 > This command bans a user from accessing the game. Supply an optional
 > reason to be able to later remember why the ban was put in place.

 > It is often preferable to ban an account from the server than to
 > delete an account with @delaccount. If banned by name, that account
 > account can no longer be logged into.

 > IP (Internet Protocol) address banning allows blocking all access
 > from a specific address or subnet. Use an asterisk (*) as a
 > wildcard.

#### Examples:
  @ban thomas             - ban account 'thomas'
  @ban/ip 134.233.2.111   - ban specific ip address
  @ban/ip 134.233.2.*     - ban all in a subnet
  @ban/ip 134.233.*.*     - even wider ban

 > A single IP filter can be easy to circumvent by changing computers
 > or requesting a new IP address. Setting a wide IP block filter with
 > wildcards might be tempting, but remember that it may also
 > accidentally block innocent users connecting from the same country
 > or region.



### CmdBan.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdBan.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L158)]

```python
func(self)
```


 > Bans are stored in a serverconf db object as a list of
 > dictionaries:
  [ (name, ip, ipregex, date, reason),
  (name, ip, ipregex, date, reason),...  ]
 > where name and ip are set by the user and are shown in
 > lists. ipregex is a converted form of ip where the * is
 > replaced by an appropriate regex pattern for fast
 > matching. date is the time stamp the ban was instigated and
 > 'reason' is any optional info given to the command. Unset
 > values in each tuple is set to the empty string.



-------------------

## CmdBoot
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L23)]


 > kick an account from the server.

 > Usage
  @boot[/switches] <account obj> [: reason]

 > Switches:
  quiet - Silently boot without informing account
  sid - boot by session id instead of name or dbref

 > Boot an account object from the server. If a reason is
 > supplied it will be echoed to the user unless /quiet is set.



### CmdBoot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdBoot.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L43)]

```python
func(self)
```


 > Implementing the function



-------------------

## CmdDelAccount
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L253)]


 > delete an account from the server

 > Usage:
  @delaccount[/switch] <name> [: reason]

 > Switch:
  delobj - also delete the account's currently
  assigned in-game object.

 > Completely deletes a user from the server database,
 > making their nick and e-mail again available.



### CmdDelAccount.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdDelAccount.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L273)]

```python
func(self)
```


 > Implements the command.



-------------------

## CmdEmit
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L324)]


 > admin command for emitting message to multiple objects

 > Usage:
  @emit[/switches] [<obj>, <obj>, ... =] <message>
  @remit           [<obj>, <obj>, ... =] <message>
  @pemit           [<obj>, <obj>, ... =] <message>

 > Switches:
  room     -  limit emits to rooms only (default)
  accounts -  limit emits to accounts only
  contents -  send to the contents of matched objects too

 > Emits a message to the selected objects or to
 > your immediate surroundings. If the object is a room,
 > send to its contents. @remit and @pemit are just
 > limited forms of @emit, for sending to rooms and
 > to accounts respectively.



### CmdEmit.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdEmit.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L350)]

```python
func(self)
```


 > Implement the command



-------------------

## CmdNewPassword
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L404)]


 > change the password of an account

 > Usage:
  @userpassword <user obj> = <new password>

 > Set an account's password.



### CmdNewPassword.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdNewPassword.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L418)]

```python
func(self)
```


 > Implement the function.



-------------------

## CmdPerm
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L450)]


 > set the permissions of an account/object

 > Usage:
  @perm[/switch] <object> [= <permission>[,<permission>,...]]
  @perm[/switch] *<account> [= <permission>[,<permission>,...]]

 > Switches:
  del     -  delete the given permission from <object> or <account>.
  account -  set permission on an account (same as adding * to name)

 > This command sets/clears individual permission strings on an object
 > or account. If no permission is given, list all permissions on <object>.



### CmdPerm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdPerm.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L471)]

```python
func(self)
```


 > Implement function



-------------------

## CmdUnban
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L208)]


 > remove a ban from an account

 > Usage:
  @unban <banid>

 > This will clear an account name/ip ban previously set with the @ban
 > command.  Use this command without an argument to view a numbered
 > list of bans. Use the numbers in this list to select which one to
 > unban.



### CmdUnban.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnban.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L225)]

```python
func(self)
```


 > Implement unbanning



-------------------

## CmdWall
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L555)]


 > make an announcement to all

 > Usage:
  @wall <message>

 > Announces a message to all connected sessions
 > including all currently unlogged in.



### CmdWall.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdWall.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L569)]

```python
func(self)
```


 > Implements command





