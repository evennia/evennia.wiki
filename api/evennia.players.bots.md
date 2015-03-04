
----------------
|[evennia/players/bots.py#L0](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L0) | **[^up](evennia.players)** |
----------------

(_**bold**_ classes are found in this module)

   - object (_builtin_)
     - [CmdSet](evennia.commands.cmdset#cmdset)
       - _**[BotCmdSet](evennia.players.bots#botcmdset)**_
     - [Command](evennia.commands.command#command)
       - _**[CmdBotListen](evennia.players.bots#cmdbotlisten)**_
   - [PlayerDB](evennia.players.models#playerdb)
     - [DefaultPlayer](evennia.players.players#defaultplayer)
       - _**[Bot](evennia.players.bots#bot)**_
         - _**[IMC2Bot](evennia.players.bots#imc2bot)**_
         - _**[IRCBot](evennia.players.bots#ircbot)**_
         - _**[RSSBot](evennia.players.bots#rssbot)**_
   - [ScriptBase](evennia.scripts.scripts#scriptbase)
     - [DefaultScript](evennia.scripts.scripts#defaultscript)
       - _**[BotStarter](evennia.players.bots#botstarter)**_

-------------------

> Bots are a special child typeclasses of
> Player that are  controlled by the server.

-------------------

## Bot

--------
|[evennia/players/bots.py#L90](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L90)|
--------

> A Bot will start itself when the server
> starts (it will generally not do so
> on a reload - that will be handled by the
> normal Portal session resync)

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### Bot.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/players/bots.py#L131](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L131)|
--------

> We need to handle this case manually since the shutdown may be a reset

### Bot.basetype_setup

```python
basetype_setup(self)
```
--------
|[evennia/players/bots.py#L98](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L98)|
--------

> This sets up the basic properties for the bot.

### Bot.execute_cmd

```python
execute_cmd(self, raw_string, sessid=None)
```
--------
|[evennia/players/bots.py#L125](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L125)|
--------

> Incoming protocol -> Evennia

### Bot.msg

```python
msg(self, text=None, from_obj=None, sessid=None, **kwargs)
```
--------
|[evennia/players/bots.py#L119](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L119)|
--------

> Evennia -> outgoing protocol

### Bot.start

```python
start(self, **kwargs)
```
--------
|[evennia/players/bots.py#L113](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L113)|
--------

> This starts the bot, whatever that may mean.



-------------------

## BotCmdSet

--------
|[evennia/players/bots.py#L81](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L81)|
--------

> Holds the BotListen command

### `__init__`

```python
__init__(self, cmdsetobj=None, key=None)
```
--------
|[evennia/commands/cmdset.py#L143](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)|
--------

> Creates a new CmdSet instance.
> 
> cmdsetobj - this is the database object to which this particular
>   instance of cmdset is related. It is often a character but
>   may also be a regular object.





### BotCmdSet.at_cmdset_creation

```python
at_cmdset_creation(self)
```
--------
|[evennia/players/bots.py#L84](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L84)|
--------

> 



-------------------

## BotStarter

--------
|[evennia/players/bots.py#L21](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L21)|
--------

> This non-repeating script has the
> sole purpose of kicking its bot
> into gear when it is initialized.

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### BotStarter.at_repeat

```python
at_repeat(self)
```
--------
|[evennia/players/bots.py#L43](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L43)|
--------

> Called self.interval seconds to keep connection. We cannot use
> the IDLE command from inside the game since the system will
> not catch it (commands executed from the server side usually
> has no sessions). So we update the idle counter manually here
> instead. This keeps the bot getting hit by IDLE_TIMEOUT.

### BotStarter.at_script_creation

```python
at_script_creation(self)
```
--------
|[evennia/players/bots.py#L27](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L27)|
--------

> 

### BotStarter.at_server_reload

```python
at_server_reload(self)
```
--------
|[evennia/players/bots.py#L57](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L57)|
--------

> If server reloads we don't need to reconnect the protocol
> again, this is handled by the portal reconnect mechanism.

### BotStarter.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/players/bots.py#L64](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L64)|
--------

> Make sure we are shutdown

### BotStarter.at_start

```python
at_start(self)
```
--------
|[evennia/players/bots.py#L37](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L37)|
--------

> Kick bot into gear



-------------------

## CmdBotListen

--------
|[evennia/players/bots.py#L69](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L69)|
--------

> This is a command that absorbs input
> aimed specifically at the bot. The session
> must prepend its data with bot_data_in for
> this to trigger.

### `__init__`

```python
__init__(self, **kwargs)
```
--------
|[evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)|
--------

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdBotListen.func

```python
func(self)
```
--------
|[evennia/players/bots.py#L77](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L77)|
--------

> Relay to typeclass



-------------------

## IMC2Bot

--------
|[evennia/players/bots.py#L263](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L263)|
--------

> IMC2 Bot

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### IMC2Bot.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/players/bots.py#L131](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L131)|
--------

> We need to handle this case manually since the shutdown may be a reset

### IMC2Bot.basetype_setup

```python
basetype_setup(self)
```
--------
|[evennia/players/bots.py#L98](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L98)|
--------

> This sets up the basic properties for the bot.

### IMC2Bot.execute_cmd

```python
execute_cmd(self, text=None, sessid=None)
```
--------
|[evennia/players/bots.py#L325](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L325)|
--------

> Relay incoming data to connected channel.

### IMC2Bot.msg

```python
msg(self, text=None, **kwargs)
```
--------
|[evennia/players/bots.py#L313](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L313)|
--------

> Takes text from connected channel (only)

### IMC2Bot.start

```python
start(self, ev_channel=None, imc2_network=None, imc2_mudname=None, imc2_port=None, imc2_client_pwd=None, imc2_server_pwd=None)
```
--------
|[evennia/players/bots.py#L267](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L267)|
--------

> Start by telling the portal to start a new session
> ev_channel - key of the Evennia channel to connect to
> imc2_network - IMC2 network name
> imc2_mudname - registered mudname (if not given, use settings.SERVERNAME)
> imc2_port - port number of IMC2 network
> imc2_client_pwd - client password registered with IMC2 network
> imc2_server_pwd - server password registered with IMC2 network



-------------------

## IRCBot

--------
|[evennia/players/bots.py#L142](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L142)|
--------

> Bot for handling IRC connections.

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### IRCBot.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/players/bots.py#L131](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L131)|
--------

> We need to handle this case manually since the shutdown may be a reset

### IRCBot.basetype_setup

```python
basetype_setup(self)
```
--------
|[evennia/players/bots.py#L98](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L98)|
--------

> This sets up the basic properties for the bot.

### IRCBot.execute_cmd

```python
execute_cmd(self, text=None, sessid=None)
```
--------
|[evennia/players/bots.py#L203](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L203)|
--------

> Take incoming data and send it to connected channel. This is triggered
> by the CmdListen command in the BotCmdSet.

### IRCBot.msg

```python
msg(self, text=None, **kwargs)
```
--------
|[evennia/players/bots.py#L191](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L191)|
--------

> Takes text from connected channel (only)

### IRCBot.start

```python
start(self, ev_channel=None, irc_botname=None, irc_channel=None, irc_network=None, irc_port=None)
```
--------
|[evennia/players/bots.py#L146](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L146)|
--------

> Start by telling the portal to start a new session.
> 
> ev_channel - key of the Evennia channel to connect to
> irc_botname - name of bot to connect to irc channel. If not set, use self.key
> irc_channel - name of channel on the form #channelname
> irc_network - url of network, like irc.freenode.net
> irc_port - port number of irc network, like 6667



-------------------

## RSSBot

--------
|[evennia/players/bots.py#L217](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L217)|
--------

> An RSS relayer. The RSS protocol itself runs a ticker to update its feed at regular
> intervals.

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### RSSBot.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/players/bots.py#L131](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L131)|
--------

> We need to handle this case manually since the shutdown may be a reset

### RSSBot.basetype_setup

```python
basetype_setup(self)
```
--------
|[evennia/players/bots.py#L98](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L98)|
--------

> This sets up the basic properties for the bot.

### RSSBot.execute_cmd

```python
execute_cmd(self, text=None, sessid=None)
```
--------
|[evennia/players/bots.py#L252](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L252)|
--------

> Echo RSS input to connected channel

### RSSBot.msg

```python
msg(self, text=None, from_obj=None, sessid=None, **kwargs)
```
--------
|[evennia/players/bots.py#L119](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L119)|
--------

> Evennia -> outgoing protocol

### RSSBot.start

```python
start(self, ev_channel=None, rss_url=None, rss_rate=None)
```
--------
|[evennia/players/bots.py#L222](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L222)|
--------

> Start by telling the portal to start a new RSS session
> 
> ev_channel - key of the Evennia channel to connect to
> rss_url - full URL to the RSS feed to subscribe to
> rss_update_rate - how often for the feedreader to update





