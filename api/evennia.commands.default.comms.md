
**Source:** [evennia/commands/default/comms.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L0) | **[^up](evennia.commands.default)**

-------------------

Comsystem command module.

Comm commands are OOC commands and intended to be made available to
the Account at all times (they go into the AccountCmdSet). So we
make sure to homogenize self.caller to always be the account object
for easy handling.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [find_channel](evennia.commands.default.comms#find_channel)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- AbstractUser
  - [AccountDB](evennia.accounts.models#accountdb)
- [Command](evennia.commands.command#command)
  - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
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
    - _**[CmdIRC2Chan](evennia.commands.default.comms#cmdirc2chan)**_
    - _**[CmdIRCStatus](evennia.commands.default.comms#cmdircstatus)**_
    - _**[CmdPage](evennia.commands.default.comms#cmdpage)**_
    - _**[CmdRSS2Chan](evennia.commands.default.comms#cmdrss2chan)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [AccountDB](evennia.accounts.models#accountdb)
  - [ChannelDB](evennia.comms.models#channeldb)
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [Msg](evennia.comms.models#msg)
- Exception
  - [LockException](evennia.locks.lockhandler#lockexception)

-------------------

### find_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L30)]

```python
find_channel(caller, channelname, silent=False, noaliases=False)
```


 > Helper function for searching for a single channel with
 > some error handling.



-------------------

## CmdAddCom
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L53)]


 > add a channel alias and/or subscribe to a channel

 > Usage:
  addcom [alias=] <channel>

 > Joins a given channel. If alias is given, this will allow you to
 > refer to the channel by this alias rather than the full channel
 > name. Subsequent calls of this command can be used to add multiple
 > aliases to an already joined channel.



### CmdAddCom.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdAddCom.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L74)]

```python
func(self)
```


 > Implement the command



-------------------

## CmdAllCom
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L193)]


 > perform admin operations on all channels

 > Usage:
  allcom [on | off | who | destroy]

 > Allows the user to universally turn off or on all channels they are on,
 > as well as perform a 'who' for all channels they are on. Destroy deletes
 > all channels that you control.

 > Without argument, works like comlist.



### CmdAllCom.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdAllCom.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L214)]

```python
func(self)
```


 > Runs the function



-------------------

## CmdCBoot
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L373)]


 > kick an account from a channel you control

 > Usage:
  @cboot[/quiet] <channel> = <account> [:reason]

 > Switches:
  quiet - don't notify the channel

 > Kicks an account or object from a channel you control.



### CmdCBoot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdCBoot.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L394)]

```python
func(self)
```


 > implement the function



-------------------

## CmdCWho
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L485)]


 > show who is listening to a channel

 > Usage:
  @cwho <channel>

 > List who is connected to a given channel you have access to.



### CmdCWho.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdCWho.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L501)]

```python
func(self)
```


 > implement function



-------------------

## CmdCdesc
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L626)]


 > describe a channel you control

 > Usage:
  @cdesc <channel> = <description>

 > Changes the description of the channel as shown in
 > channel lists.



### CmdCdesc.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdCdesc.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L644)]

```python
func(self)
```


 > Implement command



-------------------

## CmdCdestroy
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L333)]


 > destroy a channel you created

 > Usage:
  @cdestroy <channel>

 > Destroys a channel that you control.



### CmdCdestroy.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdCdestroy.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L350)]

```python
func(self)
```


 > Destroy objects cleanly.



-------------------

## CmdCemit
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L437)]


 > send an admin message to a channel you control

 > Usage:
  @cemit[/switches] <channel> = <message>

 > Switches:
  sendername - attach the sender's name before the message
  quiet - don't echo the message back to sender

 > Allows the user to broadcast a message over a channel as long as
 > they control it. It does not show the user's name unless they
 > provide the /sendername switch.



### CmdCemit.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdCemit.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L462)]

```python
func(self)
```


 > Implement function



-------------------

## CmdChannelCreate
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L521)]


 > create a new channel

 > Usage:
@ccreate <new channel>[;alias;alias...] = description

 > Creates a new channel owned by you.



### CmdChannelCreate.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdChannelCreate.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L539)]

```python
func(self)
```


 > Implement the command



-------------------

## CmdChannels
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L257)]


 > list all channels available to you

 > Usage:
  @channels
  @clist
  comlist

 > Lists all channels available to you, whether you listen to them or not.
 > Use 'comlist' to only view your current channel subscriptions.
 > Use addcom/delcom to join and leave channels



### CmdChannels.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdChannels.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L278)]

```python
func(self)
```


 > Implement function



-------------------

## CmdClock
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L573)]


 > change channel locks of a channel you control

 > Usage:
  @clock <channel> [= <lockstring>]

 > Changes the lock access restrictions of a channel. If no
 > lockstring was given, view the current lock definitions.



### CmdClock.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdClock.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L592)]

```python
func(self)
```


 > run the function



-------------------

## CmdDelCom
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L128)]


 > remove a channel alias and/or unsubscribe from channel

 > Usage:
  delcom <alias or channel>
  delcom/all <channel>

 > If the full channel name is given, unsubscribe from the
 > channel. If an alias is given, remove the alias but don't
 > unsubscribe. If the 'all' switch is used, remove all aliases
 > for that channel.



### CmdDelCom.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdDelCom.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L150)]

```python
func(self)
```


 > Implementing the command. 



-------------------

## CmdIRC2Chan
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L821)]


 > link an evennia channel to an external IRC channel

 > Usage:
  @irc2chan[/switches] <evennia_channel> = <ircnetwork> <port> <#irchannel> <botname>[:typeclass]
  @irc2chan/delete botname|#dbid

 > Switches:
  /delete     - this will delete the bot and remove the irc connection
  to the channel. Requires the botname or #dbid as input.
  /remove     - alias to /delete
  /disconnect - alias to /delete
  /list       - show all irc<->evennia mappings
  /ssl        - use an SSL-encrypted connection

#### Example:
  @irc2chan myircchan = irc.dalnet.net 6667 #mychannel evennia-bot
  @irc2chan public = irc.freenode.net 6667 #evgaming #evbot:accounts.mybot.MyBot

 > This creates an IRC bot that connects to a given IRC network and
 > channel. If a custom typeclass path is given, this will be used
 > instead of the default bot class.
 > The bot will relay everything said in the evennia channel to the
 > IRC channel and vice versa. The bot will automatically connect at
 > server start, so this command need only be given once. The
 > /disconnect switch will permanently delete the bot. To only
 > temporarily deactivate it, use the  |w@services|n command instead.
 > Provide an optional bot class path to use a custom bot.



### CmdIRC2Chan.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdIRC2Chan.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L856)]

```python
func(self)
```


 > Setup the irc-channel mapping



-------------------

## CmdIRCStatus
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L927)]


 > Check and reboot IRC bot.

 > Usage:
  ircstatus [#dbref ping||nicklist||reconnect]

 > If not given arguments, will return a list of all bots (like
 > @irc2chan/list). The 'ping' argument will ping the IRC network to
 > see if the connection is still responsive. The 'nicklist' argument
 > (aliases are 'who' and 'users') will return a list of users on the
 > remote IRC channel.  Finally, 'reconnect' will force the client to
 > disconnect and reconnect again. This may be a last resort if the
 > client has silently lost connection (this may happen if the remote
 > network experience network issues). During the reconnection
 > messages sent to either channel will be lost.



### CmdIRCStatus.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdIRCStatus.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L949)]

```python
func(self)
```


 > Handles the functioning of the command.



-------------------

## CmdPage
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L667)]


 > send a private message to another account

 > Usage:
  page[/switches] [<account>,<account>,... = <message>]
  tell        ''
  page <number>

 > Switch:
  last - shows who you last messaged
  list - show your last <number> of tells/pages (default)

 > Send a message to target user (if online). If no
 > argument is given, you will get a list of your latest messages.



### CmdPage.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdPage.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L692)]

```python
func(self)
```


 > Implement function using the Msg methods



-------------------

## CmdRSS2Chan
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L993)]


 > link an evennia channel to an external RSS feed

 > Usage:
  @rss2chan[/switches] <evennia_channel> = <rss_url>

 > Switches:
  /disconnect - this will stop the feed and remove the connection to the
  channel.
  /remove     -                                 "
  /list       - show all rss->evennia mappings

#### Example:
  @rss2chan rsschan = http://code.google.com/feeds/p/evennia/updates/basic

 > This creates an RSS reader  that connects to a given RSS feed url. Updates
 > will be echoed as a title and news link to the given channel. The rate of
 > updating is set with the RSS_UPDATE_INTERVAL variable in settings (default
 > is every 10 minutes).

 > When disconnecting you need to supply both the channel and url again so as
 > to identify the connection uniquely.



### CmdRSS2Chan.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdRSS2Chan.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/comms.py#L1022)]

```python
func(self)
```


 > Setup the rss-channel mapping





