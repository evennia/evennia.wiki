
**Source:** [evennia/players/bots.py#L0](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L0) | **[^up](evennia.players)**

-------------------

Bots are a special child typeclasses of
Player that are  controlled by the server.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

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

*No functions found.*

-------------------

## Bot
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L107)]


 > A Bot will start itself when the server starts (it will generally
 > not do so on a reload - that will be handled by the normal Portal
 > session resync)


#### Bot.character
 
 > This is a legacy convenience link for use with `MULTISESSION_MODE`.

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### Bot.characters
 


#### Bot.cmdset_storage
 
 > Getter. Allows for value = self.name. Returns a list of cmdset_storage.

#### Bot.connection_time
 
 > Returns the maximum connection time of all connected sessions
 > in seconds. Returns nothing if there are no sessions.

#### Bot.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### Bot.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Bot.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### Bot.dbref
 
 > Returns the object's dbref on the form #NN.

#### Bot.idle_time
 
 > Returns the idle time of the least idle session in seconds. If
 > no sessions are connected it returns nothing.

#### Bot.is_bot
 
 > A wrapper for getting database field `db_is_bot`.

#### Bot.is_connected
 
 > A wrapper for getting database field `db_is_connected`.

#### Bot.key
 


#### Bot.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### Bot.name
 


#### Bot.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### Bot.pk
 


#### Bot.puppet
 
 > This is a legacy convenience link for use with `MULTISESSION_MODE`.

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### Bot.sessions
 
 > Get all sessions connected to this player.

##### Returns:
 - **sessions** (list):  All Sessions currently connected to this
  player.

#### Bot.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.

#### Bot.uid
 
 > Getter. Retrieves the user id


### Bot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

```python
__init__(self, *args, **kwargs)
```


 > The `__init__` method of typeclasses is the core operational
 > code of the typeclass system, where it dynamically re-applies
 > a class based on the db_typeclass_path database field rather
 > than use the one in the model.

#### Args:
  Passed through to parent.

#### Kwargs:
  Passed through to parent.

#### Notes:
  The loading mechanism will attempt the following steps:

  1. Attempt to load typeclass given on command line
  2. Attempt to load typeclass stored in db_typeclass_path
  3. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  4. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  5. If everything else fails, use the database model.

  Normal operation is to load successfully at either step 1
  or 2 depending on how the class was called. Tracebacks
  will be logged for every step the loader must take beyond
  2.





### Bot.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L152)]

```python
at_server_shutdown(self)
```


 > We need to handle this case manually since the shutdown may be
 > a reset.

### Bot.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L115)]

```python
basetype_setup(self)
```


 > This sets up the basic properties for the bot.

### Bot.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L145)]

```python
execute_cmd(self, raw_string, sessid=None)
```


 > Incoming protocol -> Evennia

### Bot.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L138)]

```python
msg(self, text=None, from_obj=None, sessid=None, **kwargs)
```


 > Evennia -> outgoing protocol

### Bot.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L131)]

```python
start(self, **kwargs)
```


 > This starts the bot, whatever that may mean.



-------------------

## BotCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L95)]


 > Holds the BotListen command



### BotCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

#### Args:
 - **cmdsetobj** (Session, Player, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Player
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### BotCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L101)]

```python
at_cmdset_creation(self)
```






-------------------

## BotStarter
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L22)]


 > This non-repeating script has the
 > sole purpose of kicking its bot
 > into gear when it is initialized.


#### BotStarter.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### BotStarter.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### BotStarter.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### BotStarter.dbref
 
 > Returns the object's dbref on the form #NN.

#### BotStarter.desc
 
 > A wrapper for getting database field `db_desc`.

#### BotStarter.interval
 
 > A wrapper for getting database field `db_interval`.

#### BotStarter.is_active
 
 > A wrapper for getting database field `db_is_active`.

#### BotStarter.key
 
 > A wrapper for getting database field `db_key`.

#### BotStarter.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### BotStarter.name
 


#### BotStarter.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### BotStarter.obj
 
 > Property wrapper that homogenizes access to either the
 > db_player or db_obj field, using the same object property
 > name.

#### BotStarter.object
 
 > Property wrapper that homogenizes access to either the
 > db_player or db_obj field, using the same object property
 > name.

#### BotStarter.persistent
 
 > A wrapper for getting database field `db_persistent`.

#### BotStarter.pk
 


#### BotStarter.player
 
 > A wrapper for getting database field `db_player`.

#### BotStarter.repeats
 
 > A wrapper for getting database field `db_repeats`.

#### BotStarter.start_delay
 
 > A wrapper for getting database field `db_start_delay`.

#### BotStarter.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### BotStarter.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

```python
__init__(self, *args, **kwargs)
```


 > The `__init__` method of typeclasses is the core operational
 > code of the typeclass system, where it dynamically re-applies
 > a class based on the db_typeclass_path database field rather
 > than use the one in the model.

#### Args:
  Passed through to parent.

#### Kwargs:
  Passed through to parent.

#### Notes:
  The loading mechanism will attempt the following steps:

  1. Attempt to load typeclass given on command line
  2. Attempt to load typeclass stored in db_typeclass_path
  3. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  4. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  5. If everything else fails, use the database model.

  Normal operation is to load successfully at either step 1
  or 2 depending on how the class was called. Tracebacks
  will be logged for every step the loader must take beyond
  2.





### BotStarter.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L52)]

```python
at_repeat(self)
```


 > Called self.interval seconds to keep connection. We cannot use
 > the IDLE command from inside the game since the system will
 > not catch it (commands executed from the server side usually
 > has no sessions). So we update the idle counter manually here
 > instead. This keeps the bot getting hit by IDLE_TIMEOUT.

### BotStarter.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L29)]

```python
at_script_creation(self)
```


 > Called once, when script is created.

### BotStarter.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L67)]

```python
at_server_reload(self)
```


 > If server reloads we don't need to reconnect the protocol
 > again, this is handled by the portal reconnect mechanism.

### BotStarter.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L75)]

```python
at_server_shutdown(self)
```


 > Make sure we are shutdown.

### BotStarter.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L43)]

```python
at_start(self)
```


 > Kick bot into gear.



-------------------

## CmdBotListen
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L83)]


 > This is a command that absorbs input aimed specifically at the
 > bot. The session must prepend its data with bot_data_in for this
 > to trigger.



### CmdBotListen.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdBotListen.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L91)]

```python
func(self)
```


 > Relay to typeclass



-------------------

## IMC2Bot
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L312)]


 > IMC2 Bot


#### IMC2Bot.character
 
 > This is a legacy convenience link for use with `MULTISESSION_MODE`.

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### IMC2Bot.characters
 


#### IMC2Bot.cmdset_storage
 
 > Getter. Allows for value = self.name. Returns a list of cmdset_storage.

#### IMC2Bot.connection_time
 
 > Returns the maximum connection time of all connected sessions
 > in seconds. Returns nothing if there are no sessions.

#### IMC2Bot.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### IMC2Bot.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### IMC2Bot.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### IMC2Bot.dbref
 
 > Returns the object's dbref on the form #NN.

#### IMC2Bot.idle_time
 
 > Returns the idle time of the least idle session in seconds. If
 > no sessions are connected it returns nothing.

#### IMC2Bot.is_bot
 
 > A wrapper for getting database field `db_is_bot`.

#### IMC2Bot.is_connected
 
 > A wrapper for getting database field `db_is_connected`.

#### IMC2Bot.key
 


#### IMC2Bot.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### IMC2Bot.name
 


#### IMC2Bot.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### IMC2Bot.pk
 


#### IMC2Bot.puppet
 
 > This is a legacy convenience link for use with `MULTISESSION_MODE`.

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### IMC2Bot.sessions
 
 > Get all sessions connected to this player.

##### Returns:
 - **sessions** (list):  All Sessions currently connected to this
  player.

#### IMC2Bot.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.

#### IMC2Bot.uid
 
 > Getter. Retrieves the user id


### IMC2Bot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

```python
__init__(self, *args, **kwargs)
```


 > The `__init__` method of typeclasses is the core operational
 > code of the typeclass system, where it dynamically re-applies
 > a class based on the db_typeclass_path database field rather
 > than use the one in the model.

#### Args:
  Passed through to parent.

#### Kwargs:
  Passed through to parent.

#### Notes:
  The loading mechanism will attempt the following steps:

  1. Attempt to load typeclass given on command line
  2. Attempt to load typeclass stored in db_typeclass_path
  3. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  4. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  5. If everything else fails, use the database model.

  Normal operation is to load successfully at either step 1
  or 2 depending on how the class was called. Tracebacks
  will be logged for every step the loader must take beyond
  2.





### IMC2Bot.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L152)]

```python
at_server_shutdown(self)
```


 > We need to handle this case manually since the shutdown may be
 > a reset.

### IMC2Bot.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L115)]

```python
basetype_setup(self)
```


 > This sets up the basic properties for the bot.

### IMC2Bot.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L389)]

```python
execute_cmd(self, text=None, sessid=None)
```


 > Relay incoming data to connected channel.

#### Args:
 - **text** (str, optional):   Command string.
 - **sessid** (int, optional):  Session id responsible for this
  command.

### IMC2Bot.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L369)]

```python
msg(self, text=None, **kwargs)
```


 > Takes text from connected channel (only).

#### Args:
 - **text** (str):  Message from channel.

#### Kwargs:
 - **from_channel** (str):  dbid of a channel this text originated from.
 - **from_obj** (str):  dbid of an object sending this text.

### IMC2Bot.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L317)]

```python
start(self, ev_channel=None, imc2_network=None, imc2_mudname=None, \
    imc2_port=None, imc2_client_pwd=None, imc2_server_pwd=None)
```


 > Start by telling the portal to start a new session

#### Args:
 - **ev_channel** (str, optional):  Key of the Evennia channel to connect to.
 - **imc2_network** (str, optional):  IMC2 network name.
 - **imc2_mudname** (str, optional):  Registered mudname (if not given, use settings.SERVERNAME).
 - **imc2_port** (int, optional):  Port number of the IMC2 network.
 - **imc2_client_pwd** (str, optional):  Client password registered with IMC2 network.
 - **imc2_server_pwd** (str, optional):  Server password registered with IMC2 network.

#### Raises:
 - **RuntimeError**:  If `ev_channel` was not found.



-------------------

## IRCBot
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L166)]


 > Bot for handling IRC connections.


#### IRCBot.character
 
 > This is a legacy convenience link for use with `MULTISESSION_MODE`.

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### IRCBot.characters
 


#### IRCBot.cmdset_storage
 
 > Getter. Allows for value = self.name. Returns a list of cmdset_storage.

#### IRCBot.connection_time
 
 > Returns the maximum connection time of all connected sessions
 > in seconds. Returns nothing if there are no sessions.

#### IRCBot.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### IRCBot.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### IRCBot.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### IRCBot.dbref
 
 > Returns the object's dbref on the form #NN.

#### IRCBot.idle_time
 
 > Returns the idle time of the least idle session in seconds. If
 > no sessions are connected it returns nothing.

#### IRCBot.is_bot
 
 > A wrapper for getting database field `db_is_bot`.

#### IRCBot.is_connected
 
 > A wrapper for getting database field `db_is_connected`.

#### IRCBot.key
 


#### IRCBot.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### IRCBot.name
 


#### IRCBot.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### IRCBot.pk
 


#### IRCBot.puppet
 
 > This is a legacy convenience link for use with `MULTISESSION_MODE`.

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### IRCBot.sessions
 
 > Get all sessions connected to this player.

##### Returns:
 - **sessions** (list):  All Sessions currently connected to this
  player.

#### IRCBot.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.

#### IRCBot.uid
 
 > Getter. Retrieves the user id


### IRCBot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

```python
__init__(self, *args, **kwargs)
```


 > The `__init__` method of typeclasses is the core operational
 > code of the typeclass system, where it dynamically re-applies
 > a class based on the db_typeclass_path database field rather
 > than use the one in the model.

#### Args:
  Passed through to parent.

#### Kwargs:
  Passed through to parent.

#### Notes:
  The loading mechanism will attempt the following steps:

  1. Attempt to load typeclass given on command line
  2. Attempt to load typeclass stored in db_typeclass_path
  3. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  4. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  5. If everything else fails, use the database model.

  Normal operation is to load successfully at either step 1
  or 2 depending on how the class was called. Tracebacks
  will be logged for every step the loader must take beyond
  2.





### IRCBot.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L152)]

```python
at_server_shutdown(self)
```


 > We need to handle this case manually since the shutdown may be
 > a reset.

### IRCBot.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L115)]

```python
basetype_setup(self)
```


 > This sets up the basic properties for the bot.

### IRCBot.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L239)]

```python
execute_cmd(self, text=None, sessid=None)
```


 > Take incoming data and send it to connected channel. This is
 > triggered by the CmdListen command in the BotCmdSet.

#### Args:
 - **text** (str, optional):   Command string.
 - **sessid** (int, optional):  Session id responsible for this
  command.

### IRCBot.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L219)]

```python
msg(self, text=None, **kwargs)
```


 > Takes text from connected channel (only).

#### Args:
 - **text** (str, optional):  Incoming text from channel.

#### Kwargs:
 - **from_channel** (str):  dbid of a channel this text originated from.
 - **from_obj** (str):  dbid of an object sending this text.

### IRCBot.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L171)]

```python
start(self, ev_channel=None, irc_botname=None, irc_channel=None, \
    irc_network=None, irc_port=None)
```


 > Start by telling the portal to start a new session.

#### Args:
 - **ev_channel** (str):  Key of the Evennia channel to connect to.
 - **irc_botname** (str):  Name of bot to connect to irc channel. If
  not set, use `self.key`.
 - **irc_channel** (str):  Name of channel on the form `#channelname`.
 - **irc_network** (str):  URL of the IRC network, like `irc.freenode.net`.
 - **irc_port** (str):  Port number of the irc network, like `6667`.



-------------------

## RSSBot
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L258)]


 > An RSS relayer. The RSS protocol itself runs a ticker to update
 > its feed at regular intervals.


#### RSSBot.character
 
 > This is a legacy convenience link for use with `MULTISESSION_MODE`.

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### RSSBot.characters
 


#### RSSBot.cmdset_storage
 
 > Getter. Allows for value = self.name. Returns a list of cmdset_storage.

#### RSSBot.connection_time
 
 > Returns the maximum connection time of all connected sessions
 > in seconds. Returns nothing if there are no sessions.

#### RSSBot.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### RSSBot.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### RSSBot.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### RSSBot.dbref
 
 > Returns the object's dbref on the form #NN.

#### RSSBot.idle_time
 
 > Returns the idle time of the least idle session in seconds. If
 > no sessions are connected it returns nothing.

#### RSSBot.is_bot
 
 > A wrapper for getting database field `db_is_bot`.

#### RSSBot.is_connected
 
 > A wrapper for getting database field `db_is_connected`.

#### RSSBot.key
 


#### RSSBot.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### RSSBot.name
 


#### RSSBot.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### RSSBot.pk
 


#### RSSBot.puppet
 
 > This is a legacy convenience link for use with `MULTISESSION_MODE`.

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### RSSBot.sessions
 
 > Get all sessions connected to this player.

##### Returns:
 - **sessions** (list):  All Sessions currently connected to this
  player.

#### RSSBot.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.

#### RSSBot.uid
 
 > Getter. Retrieves the user id


### RSSBot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

```python
__init__(self, *args, **kwargs)
```


 > The `__init__` method of typeclasses is the core operational
 > code of the typeclass system, where it dynamically re-applies
 > a class based on the db_typeclass_path database field rather
 > than use the one in the model.

#### Args:
  Passed through to parent.

#### Kwargs:
  Passed through to parent.

#### Notes:
  The loading mechanism will attempt the following steps:

  1. Attempt to load typeclass given on command line
  2. Attempt to load typeclass stored in db_typeclass_path
  3. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  4. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  5. If everything else fails, use the database model.

  Normal operation is to load successfully at either step 1
  or 2 depending on how the class was called. Tracebacks
  will be logged for every step the loader must take beyond
  2.





### RSSBot.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L152)]

```python
at_server_shutdown(self)
```


 > We need to handle this case manually since the shutdown may be
 > a reset.

### RSSBot.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L115)]

```python
basetype_setup(self)
```


 > This sets up the basic properties for the bot.

### RSSBot.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L299)]

```python
execute_cmd(self, text=None, sessid=None)
```


 > Echo RSS input to connected channel

### RSSBot.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L138)]

```python
msg(self, text=None, from_obj=None, sessid=None, **kwargs)
```


 > Evennia -> outgoing protocol

### RSSBot.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/bots.py#L264)]

```python
start(self, ev_channel=None, rss_url=None, rss_rate=None)
```


 > Start by telling the portal to start a new RSS session

#### Args:
 - **ev_channel** (str):  Key of the Evennia channel to connect to.
 - **rss_url** (str):  Full URL to the RSS feed to subscribe to.
 - **rss_update_rate** (int):  How often for the feedreader to update.

#### Raises:
 - **RuntimeError**:  If `ev_channel` does not exist.





