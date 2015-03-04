
**Source:** [evennia/commands/default/comms.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L0) | **[^up](evennia.commands.default)**

-------------------

> Comsystem command module.
> 
> Comm commands are OOC commands and intended to be made available to
> the Player at all times (they go into the PlayerCmdSet). So we
> make sure to homogenize self.caller to always be the player object
> for easy handling.

-------------------

**Module functions**

- [find_channel](evennia.commands.default.comms#find_channel)

-------------------

 **Module classes**

- AbstractUser
  - [PlayerDB](evennia.players.models#playerdb)
- [Command](evennia.commands.command#command)
  - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
    - _**[CmdIRC2Chan](evennia.commands.default.comms#cmdirc2chan)**_
    - _**[CmdRSS2Chan](evennia.commands.default.comms#cmdrss2chan)**_
    - [MuxPlayerCommand](evennia.commands.default.muxcommand#muxplayercommand)
      - _**[CmdAddCom](evennia.commands.default.comms#cmdaddcom)**_
      - _**[CmdAllCom](evennia.commands.default.comms#cmdallcom)**_
      - _**[CmdCBoot](evennia.commands.default.comms#cmdcboot)**_
      - _**[CmdCWho](evennia.commands.default.comms#cmdcwho)**_
      - _**[CmdCdesc](evennia.commands.default.comms#cmdcdesc)**_
      - _**[CmdCdestroy](evennia.commands.default.comms#cmdcdestroy)**_
      - _**[CmdCemit](evennia.commands.default.comms#cmdcemit)**_
      - _**[CmdChannelCreate](evennia.commands.default.comms#cmdchannelcreate)**_
      - _**[CmdChannels](evennia.commands.default.comms#cmdchannels)**_
      - _**[CmdClock](evennia.commands.default.comms#cmdclock)**_
      - _**[CmdDelCom](evennia.commands.default.comms#cmddelcom)**_
      - _**[CmdPage](evennia.commands.default.comms#cmdpage)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ChannelDB](evennia.comms.models#channeldb)
  - [PlayerDB](evennia.players.models#playerdb)
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [Msg](evennia.comms.models#msg)

_(classes found in this module are **bold**)_

-------------------

### find_channel

```python
find_channel(caller, channelname, silent=False, noaliases=False)
```
**Source:** [evennia/commands/default/comms.py#L28](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L28)

> Helper function for searching for a single channel with
> some error handling.



-------------------

## CmdAddCom

**Source:** [evennia/commands/default/comms.py#L51](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L51)

> add a channel alias and/or subscribe to a channel
> 
> Usage:
>   addcom [alias=] <channel>
> 
> Joins a given channel. If alias is given, this will allow you to
> refer to the channel by this alias rather than the full channel
> name. Subsequent calls of this command can be used to add multiple
> aliases to an already joined channel.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdAddCom.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L69](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L69)

> Implement the command



-------------------

## CmdAllCom

**Source:** [evennia/commands/default/comms.py#L177](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L177)

> perform admin operations on all channels
> 
> Usage:
>   allcom [on | off | who | destroy]
> 
> Allows the user to universally turn off or on all channels they are on,
> as well as perform a 'who' for all channels they are on. Destroy deletes
> all channels that you control.
> 
> Without argument, works like comlist.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdAllCom.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L195](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L195)

> Runs the function



-------------------

## CmdCBoot

**Source:** [evennia/commands/default/comms.py#L345](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L345)

> kick a player from a channel you control
> 
> Usage:
>   @cboot[/quiet] <channel> = <player> [:reason]
> 
> Switches:
>   quiet - don't notify the channel
> 
> Kicks a player or object from a channel you control.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdCBoot.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L363](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L363)

> implement the function



-------------------

## CmdCWho

**Source:** [evennia/commands/default/comms.py#L451](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L451)

> show who is listening to a channel
> 
> Usage:
>   @cwho <channel>
> 
> List who is connected to a given channel you have access to.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdCWho.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L464](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L464)

> implement function



-------------------

## CmdCdesc

**Source:** [evennia/commands/default/comms.py#L586](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L586)

> describe a channel you control
> 
> Usage:
>   @cdesc <channel> = <description>
> 
> Changes the description of the channel as shown in
> channel lists.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdCdesc.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L601](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L601)

> Implement command



-------------------

## CmdCdestroy

**Source:** [evennia/commands/default/comms.py#L308](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L308)

> destroy a channel you created
> 
> Usage:
>   @cdestroy <channel>
> 
> Destroys a channel that you control.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdCdestroy.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L322](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L322)

> Destroy objects cleanly.



-------------------

## CmdCemit

**Source:** [evennia/commands/default/comms.py#L406](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L406)

> send an admin message to a channel you control
> 
> Usage:
>   @cemit[/switches] <channel> = <message>
> 
> Switches:
>   sendername - attach the sender's name before the message
>   quiet - don't echo the message back to sender
> 
> Allows the user to broadcast a message over a channel as long as
> they control it. It does not show the user's name unless they
> provide the /sendername switch.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdCemit.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L428](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L428)

> Implement function



-------------------

## CmdChannelCreate

**Source:** [evennia/commands/default/comms.py#L489](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L489)

> create a new channel
> 
> Usage:
> @ccreate <new channel>[;alias;alias...] = description
> 
> Creates a new channel owned by you.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdChannelCreate.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L504](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L504)

> Implement the command



-------------------

## CmdChannels

**Source:** [evennia/commands/default/comms.py#L243](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L243)

> list all channels available to you
> 
> Usage:
>   @channels
>   @clist
>   comlist
> 
> Lists all channels available to you, whether you listen to them or not.
> Use 'comlist' to only view your current channel subscriptions.
> Use addcom/delcom to join and leave channels

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdChannels.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L261](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L261)

> Implement function



-------------------

## CmdClock

**Source:** [evennia/commands/default/comms.py#L540](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L540)

> change channel locks of a channel you control
> 
> Usage:
>   @clock <channel> [= <lockstring>]
> 
> Changes the lock access restrictions of a channel. If no
> lockstring was given, view the current lock definitions.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdClock.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L556](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L556)

> run the function



-------------------

## CmdDelCom

**Source:** [evennia/commands/default/comms.py#L120](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L120)

> remove a channel alias and/or unsubscribe from channel
> 
> Usage:
>   delcom <alias or channel>
> 
> If the full channel name is given, unsubscribe from the
> channel. If an alias is given, remove the alias but don't
> unsubscribe.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdDelCom.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L137](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L137)

> Implementing the command. 



-------------------

## CmdIRC2Chan

**Source:** [evennia/commands/default/comms.py#L755](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L755)

> link an evennia channel to an external IRC channel
> 
> Usage:
>   @irc2chan[/switches] <evennia_channel> = <ircnetwork> <port> <#irchannel> <botname>
>   @irc2chan/list
>   @irc2chan/delete botname|#dbid
> 
> Switches:
>   /delete     - this will delete the bot and remove the irc connection
>   to the channel.
>   /remove     -        "
>   /disconnect -        "
>   /list       - show all irc<->evennia mappings
> 
> Example:
>   @irc2chan myircchan = irc.dalnet.net 6667 myevennia-channel evennia-bot
> 
> This creates an IRC bot that connects to a given IRC network and channel.
> It will relay everything said in the evennia channel to the IRC channel and
> vice versa. The bot will automatically connect at server start, so this
> comman need only be given once. The /disconnect switch will permanently
> delete the bot. To only temporarily deactivate it, use the  {w@services{n
> command instead.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdIRC2Chan.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L786](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L786)

> Setup the irc-channel mapping



-------------------

## CmdPage

**Source:** [evennia/commands/default/comms.py#L624](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L624)

> send a private message to another player
> 
> Usage:
>   page[/switches] [<player>,<player>,... = <message>]
>   tell        ''
>   page <number>
> 
> Switch:
>   last - shows who you last messaged
>   list - show your last <number> of tells/pages (default)
> 
> Send a message to target user (if online). If no
> argument is given, you will get a list of your latest messages.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdPage.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L646](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L646)

> Implement function using the Msg methods



-------------------

## CmdRSS2Chan

**Source:** [evennia/commands/default/comms.py#L857](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L857)

> link an evennia channel to an external RSS feed
> 
> Usage:
>   @rss2chan[/switches] <evennia_channel> = <rss_url>
> 
> Switches:
>   /disconnect - this will stop the feed and remove the connection to the
>   channel.
>   /remove     -                                 "
>   /list       - show all rss->evennia mappings
> 
> Example:
>   @rss2chan rsschan = http://code.google.com/feeds/p/evennia/updates/basic
> 
> This creates an RSS reader  that connects to a given RSS feed url. Updates
> will be echoed as a title and news link to the given channel. The rate of
> updating is set with the RSS_UPDATE_INTERVAL variable in settings (default
> is every 10 minutes).
> 
> When disconnecting you need to supply both the channel and url again so as
> to identify the connection uniquely.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdRSS2Chan.func

```python
func(self)
```
**Source:** [evennia/commands/default/comms.py#L886](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L886)

> Setup the rss-channel mapping





