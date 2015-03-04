
**Source:** [evennia/commands/default/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L0) | **[^up](evennia.commands.default)**

-------------------

> Admin commands

-------------------

**Module functions**

- [list_bans](evennia.commands.default.admin#list_bans)

-------------------

 **Module classes**

- [Command](evennia.commands.command#command)
  - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
    - _**[CmdBan](evennia.commands.default.admin#cmdban)**_
    - _**[CmdBoot](evennia.commands.default.admin#cmdboot)**_
    - _**[CmdDelPlayer](evennia.commands.default.admin#cmddelplayer)**_
    - _**[CmdEmit](evennia.commands.default.admin#cmdemit)**_
    - _**[CmdNewPassword](evennia.commands.default.admin#cmdnewpassword)**_
    - _**[CmdPerm](evennia.commands.default.admin#cmdperm)**_
    - _**[CmdUnban](evennia.commands.default.admin#cmdunban)**_
    - _**[CmdWall](evennia.commands.default.admin#cmdwall)**_
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

_(classes found in this module are **bold**)_

-------------------

### list_bans

```python
list_bans(banlist=None)
```
**Source:** [evennia/commands/default/admin.py#L102](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L102)

> Helper function to display a list of active bans. Input argument
> is the banlist read into the two commands @ban and @unban below.



-------------------

## CmdBan

**Source:** [evennia/commands/default/admin.py#L119](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L119)

> ban a player from the server
> 
> Usage:
>   @ban [<name or ip> [: reason]]
> 
> Without any arguments, shows numbered list of active bans.
> 
> This command bans a user from accessing the game. Supply an
> optional reason to be able to later remember why the ban was put in
> place
> 
> It is often to
> prefer over deleting a player with @delplayer. If banned by name,
> that player account can no longer be logged into.
> 
> IP (Internet Protocol) address banning allows to block all access
> from a specific address or subnet. Use the asterisk (*) as a
> wildcard.
> 
> #### Examples:
>   @ban thomas             - ban account 'thomas'
>   @ban/ip 134.233.2.111   - ban specific ip address
>   @ban/ip 134.233.2.*     - ban all in a subnet
>   @ban/ip 134.233.*.*     - even wider ban
> 
> A single IP filter is easy to circumvent by changing the computer
> (also, some ISPs assign only temporary IPs to their users in the
> first placer. Widening the IP block filter with wildcards might be
> tempting, but remember that blocking too much may accidentally
> also block innocent users connecting from the same country and
> region.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdBan.func

```python
func(self)
```
**Source:** [evennia/commands/default/admin.py#L159](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L159)

> Bans are stored in a serverconf db object as a list of
> dictionaries:
>   [ (name, ip, ipregex, date, reason),
>   (name, ip, ipregex, date, reason),...  ]
> where name and ip are set by the user and are shown in
> lists. ipregex is a converted form of ip where the * is
> replaced by an appropriate regex pattern for fast
> matching. date is the time stamp the ban was instigated and
> 'reason' is any optional info given to the command. Unset
> values in each tuple is set to the empty string.



-------------------

## CmdBoot

**Source:** [evennia/commands/default/admin.py#L22](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L22)

> kick a player from the server.
> 
> Usage
>   @boot[/switches] <player obj> [: reason]
> 
> Switches:
>   quiet - Silently boot without informing player
>   port - boot by port number instead of name or dbref
> 
> Boot a player object from the server. If a reason is
> supplied it will be echoed to the user unless /quiet is set.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdBoot.func

```python
func(self)
```
**Source:** [evennia/commands/default/admin.py#L41](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L41)

> Implementing the function



-------------------

## CmdDelPlayer

**Source:** [evennia/commands/default/admin.py#L255](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L255)

> delete a player from the server
> 
> Usage:
>   @delplayer[/switch] <name> [: reason]
> 
> Switch:
>   delobj - also delete the player's currently
>   assigned in-game object.
> 
> Completely deletes a user from the server database,
> making their nick and e-mail again available.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdDelPlayer.func

```python
func(self)
```
**Source:** [evennia/commands/default/admin.py#L274](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L274)

> Implements the command.



-------------------

## CmdEmit

**Source:** [evennia/commands/default/admin.py#L325](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L325)

> admin command for emitting message to multiple objects
> 
> Usage:
>   @emit[/switches] [<obj>, <obj>, ... =] <message>
>   @remit           [<obj>, <obj>, ... =] <message>
>   @pemit           [<obj>, <obj>, ... =] <message>
> 
> Switches:
>   room : limit emits to rooms only (default)
>   players : limit emits to players only
>   contents : send to the contents of matched objects too
> 
> Emits a message to the selected objects or to
> your immediate surroundings. If the object is a room,
> send to its contents. @remit and @pemit are just
> limited forms of @emit, for sending to rooms and
> to players respectively.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdEmit.func

```python
func(self)
```
**Source:** [evennia/commands/default/admin.py#L350](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L350)

> Implement the command



-------------------

## CmdNewPassword

**Source:** [evennia/commands/default/admin.py#L404](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L404)

> change the password of a player
> 
> Usage:
>   @userpassword <user obj> = <new password>
> 
> Set a player's password.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdNewPassword.func

```python
func(self)
```
**Source:** [evennia/commands/default/admin.py#L418](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L418)

> Implement the function.



-------------------

## CmdPerm

**Source:** [evennia/commands/default/admin.py#L439](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L439)

> set the permissions of a player/object
> 
> Usage:
>   @perm[/switch] <object> [= <permission>[,<permission>,...]]
>   @perm[/switch] *<player> [= <permission>[,<permission>,...]]
> 
> Switches:
>   del : delete the given permission from <object> or <player>.
>   player : set permission on a player (same as adding * to name)
> 
> This command sets/clears individual permission strings on an object
> or player. If no permission is given, list all permissions on <object>.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdPerm.func

```python
func(self)
```
**Source:** [evennia/commands/default/admin.py#L459](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L459)

> Implement function



-------------------

## CmdUnban

**Source:** [evennia/commands/default/admin.py#L210](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L210)

> remove a ban from a player
> 
> Usage:
>   @unban <banid>
> 
> This will clear a player name/ip ban previously set with the @ban
> command.  Use this command without an argument to view a numbered
> list of bans. Use the numbers in this list to select which one to
> unban.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdUnban.func

```python
func(self)
```
**Source:** [evennia/commands/default/admin.py#L227](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L227)

> Implement unbanning



-------------------

## CmdWall

**Source:** [evennia/commands/default/admin.py#L540](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L540)

> make an announcement to all
> 
> Usage:
>   @wall <message>
> 
> Announces a message to all connected players.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdWall.func

```python
func(self)
```
**Source:** [evennia/commands/default/admin.py#L553](https://github.com/evennia/evennia/blob/master/evennia/commands/default/admin.py#L553)

> Implements command





