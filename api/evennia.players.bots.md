
**Source:** [evennia/players/bots.py#L0](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L0) | **[^up](evennia.players)**

-------------------

Bots are a special child typeclasses of
Player that are  controlled by the server.

-------------------

**Module global variables**



-------------------

**Module functions**



-------------------

 **Module classes**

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

_(classes found in this module are **bold**)_

-------------------



-------------------

## Bot
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L90)]


 > A Bot will start itself when the server
 > starts (it will generally not do so
 > on a reload - that will be handled by the
 > normal Portal session resync)

('Bot', '### Bot.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]\n\n```python\n`__init__`(self, *args, **kwargs)\n```\n\n\n > This is the main function of the typeclass system -\n > to dynamically re-apply a class based on the\n > db_typeclass_path rather than use the one in the model.\n\n')


 - **character**
 - **characters**
 - **cmdset_storage**
 - **date_created**
 - **db**
 - **db_attributes**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **groups**
 - **hide_from_players_set**
 - **is_bot**
 - **is_connected**
 - **key**
 - **lock_storage**
 - **logentry_set**
 - **name**
 - **ndb**
 - **objectdb_set**
 - **pk**
 - **puppet**
 - **receiver_player_set**
 - **scriptdb_set**
 - **sender_player_set**
 - **sessions**
 - **subscription_set**
 - **typeclass_path**
 - **uid**
 - **user_permissions**



### Bot.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L131)]

```python
at_server_shutdown(self)
```


 > We need to handle this case manually since the shutdown may be a reset

### Bot.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L98)]

```python
basetype_setup(self)
```


 > This sets up the basic properties for the bot.

### Bot.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L125)]

```python
execute_cmd(self, raw_string, sessid=None)
```


 > Incoming protocol -> Evennia

### Bot.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L119)]

```python
msg(self, text=None, from_obj=None, sessid=None, **kwargs)
```


 > Evennia -> outgoing protocol

### Bot.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L113)]

```python
start(self, **kwargs)
```


 > This starts the bot, whatever that may mean.



-------------------

## BotCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L81)]


 > Holds the BotListen command

('BotCmdSet', '### BotCmdSet.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)]\n\n```python\n`__init__`(self, cmdsetobj=None, key=None)\n```\n\n\n > Creates a new CmdSet instance.\n\n > cmdsetobj - this is the database object to which this particular\n  instance of cmdset is related. It is often a character but\n  may also be a regular object.\n\n')





### BotCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L84)]

```python
at_cmdset_creation(self)
```






-------------------

## BotStarter
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L21)]


 > This non-repeating script has the
 > sole purpose of kicking its bot
 > into gear when it is initialized.

('BotStarter', '### BotStarter.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]\n\n```python\n`__init__`(self, *args, **kwargs)\n```\n\n\n > This is the main function of the typeclass system -\n > to dynamically re-apply a class based on the\n > db_typeclass_path rather than use the one in the model.\n\n')


 - **date_created**
 - **db**
 - **db_attributes**
 - **db_obj**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **desc**
 - **interval**
 - **is_active**
 - **key**
 - **lock_storage**
 - **name**
 - **ndb**
 - **obj**
 - **object**
 - **persistent**
 - **pk**
 - **player**
 - **repeats**
 - **start_delay**
 - **typeclass_path**



### BotStarter.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L43)]

```python
at_repeat(self)
```


 > Called self.interval seconds to keep connection. We cannot use
 > the IDLE command from inside the game since the system will
 > not catch it (commands executed from the server side usually
 > has no sessions). So we update the idle counter manually here
 > instead. This keeps the bot getting hit by IDLE_TIMEOUT.

### BotStarter.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L27)]

```python
at_script_creation(self)
```




### BotStarter.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L57)]

```python
at_server_reload(self)
```


 > If server reloads we don't need to reconnect the protocol
 > again, this is handled by the portal reconnect mechanism.

### BotStarter.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L64)]

```python
at_server_shutdown(self)
```


 > Make sure we are shutdown

### BotStarter.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L37)]

```python
at_start(self)
```


 > Kick bot into gear



-------------------

## CmdBotListen
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L69)]


 > This is a command that absorbs input
 > aimed specifically at the bot. The session
 > must prepend its data with bot_data_in for
 > this to trigger.

('CmdBotListen', '### CmdBotListen.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdBotListen.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L77)]

```python
func(self)
```


 > Relay to typeclass



-------------------

## IMC2Bot
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L264)]


 > IMC2 Bot

('IMC2Bot', '### IMC2Bot.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]\n\n```python\n`__init__`(self, *args, **kwargs)\n```\n\n\n > This is the main function of the typeclass system -\n > to dynamically re-apply a class based on the\n > db_typeclass_path rather than use the one in the model.\n\n')


 - **character**
 - **characters**
 - **cmdset_storage**
 - **date_created**
 - **db**
 - **db_attributes**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **groups**
 - **hide_from_players_set**
 - **is_bot**
 - **is_connected**
 - **key**
 - **lock_storage**
 - **logentry_set**
 - **name**
 - **ndb**
 - **objectdb_set**
 - **pk**
 - **puppet**
 - **receiver_player_set**
 - **scriptdb_set**
 - **sender_player_set**
 - **sessions**
 - **subscription_set**
 - **typeclass_path**
 - **uid**
 - **user_permissions**



### IMC2Bot.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L131)]

```python
at_server_shutdown(self)
```


 > We need to handle this case manually since the shutdown may be a reset

### IMC2Bot.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L98)]

```python
basetype_setup(self)
```


 > This sets up the basic properties for the bot.

### IMC2Bot.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L326)]

```python
execute_cmd(self, text=None, sessid=None)
```


 > Relay incoming data to connected channel.

### IMC2Bot.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L314)]

```python
msg(self, text=None, **kwargs)
```


 > Takes text from connected channel (only)

### IMC2Bot.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L268)]

```python
start(self, ev_channel=None, imc2_network=None, imc2_mudname=None, \
    imc2_port=None, imc2_client_pwd=None, imc2_server_pwd=None)
```


 > Start by telling the portal to start a new session
 > ev_channel - key of the Evennia channel to connect to
 > imc2_network - IMC2 network name
 > imc2_mudname - registered mudname (if not given, use settings.SERVERNAME)
 > imc2_port - port number of IMC2 network
 > imc2_client_pwd - client password registered with IMC2 network
 > imc2_server_pwd - server password registered with IMC2 network



-------------------

## IRCBot
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L142)]


 > Bot for handling IRC connections.

('IRCBot', '### IRCBot.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]\n\n```python\n`__init__`(self, *args, **kwargs)\n```\n\n\n > This is the main function of the typeclass system -\n > to dynamically re-apply a class based on the\n > db_typeclass_path rather than use the one in the model.\n\n')


 - **character**
 - **characters**
 - **cmdset_storage**
 - **date_created**
 - **db**
 - **db_attributes**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **groups**
 - **hide_from_players_set**
 - **is_bot**
 - **is_connected**
 - **key**
 - **lock_storage**
 - **logentry_set**
 - **name**
 - **ndb**
 - **objectdb_set**
 - **pk**
 - **puppet**
 - **receiver_player_set**
 - **scriptdb_set**
 - **sender_player_set**
 - **sessions**
 - **subscription_set**
 - **typeclass_path**
 - **uid**
 - **user_permissions**



### IRCBot.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L131)]

```python
at_server_shutdown(self)
```


 > We need to handle this case manually since the shutdown may be a reset

### IRCBot.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L98)]

```python
basetype_setup(self)
```


 > This sets up the basic properties for the bot.

### IRCBot.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L203)]

```python
execute_cmd(self, text=None, sessid=None)
```


 > Take incoming data and send it to connected channel. This is triggered
 > by the CmdListen command in the BotCmdSet.

### IRCBot.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L191)]

```python
msg(self, text=None, **kwargs)
```


 > Takes text from connected channel (only)

### IRCBot.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L146)]

```python
start(self, ev_channel=None, irc_botname=None, irc_channel=None, \
    irc_network=None, irc_port=None)
```


 > Start by telling the portal to start a new session.

 > ev_channel - key of the Evennia channel to connect to
 > irc_botname - name of bot to connect to irc channel. If not set, use self.key
 > irc_channel - name of channel on the form #channelname
 > irc_network - url of network, like irc.freenode.net
 > irc_port - port number of irc network, like 6667



-------------------

## RSSBot
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L216)]


 > An RSS relayer. The RSS protocol itself runs a ticker to update its feed at regular
 > intervals.

('RSSBot', '### RSSBot.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]\n\n```python\n`__init__`(self, *args, **kwargs)\n```\n\n\n > This is the main function of the typeclass system -\n > to dynamically re-apply a class based on the\n > db_typeclass_path rather than use the one in the model.\n\n')


 - **character**
 - **characters**
 - **cmdset_storage**
 - **date_created**
 - **db**
 - **db_attributes**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **groups**
 - **hide_from_players_set**
 - **is_bot**
 - **is_connected**
 - **key**
 - **lock_storage**
 - **logentry_set**
 - **name**
 - **ndb**
 - **objectdb_set**
 - **pk**
 - **puppet**
 - **receiver_player_set**
 - **scriptdb_set**
 - **sender_player_set**
 - **sessions**
 - **subscription_set**
 - **typeclass_path**
 - **uid**
 - **user_permissions**



### RSSBot.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L131)]

```python
at_server_shutdown(self)
```


 > We need to handle this case manually since the shutdown may be a reset

### RSSBot.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L98)]

```python
basetype_setup(self)
```


 > This sets up the basic properties for the bot.

### RSSBot.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L251)]

```python
execute_cmd(self, text=None, sessid=None)
```


 > Echo RSS input to connected channel

### RSSBot.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L119)]

```python
msg(self, text=None, from_obj=None, sessid=None, **kwargs)
```


 > Evennia -> outgoing protocol

### RSSBot.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L221)]

```python
start(self, ev_channel=None, rss_url=None, rss_rate=None)
```


 > Start by telling the portal to start a new RSS session

 > ev_channel - key of the Evennia channel to connect to
 > rss_url - full URL to the RSS feed to subscribe to
 > rss_update_rate - how often for the feedreader to update





