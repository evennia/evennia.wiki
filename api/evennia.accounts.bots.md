
**Source:** [evennia/accounts/bots.py#L0](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L0) | **[^up](evennia.accounts)**

-------------------

Bots are a special child typeclasses of
Account that are  controlled by the server.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- [AccountDB](evennia.accounts.models#accountdb)
  - [DefaultAccount](evennia.accounts.accounts#defaultaccount)
    - _**[Bot](evennia.accounts.bots#bot)**_
      - _**[IRCBot](evennia.accounts.bots#ircbot)**_
      - _**[RSSBot](evennia.accounts.bots#rssbot)**_
- [ScriptBase](evennia.scripts.scripts#scriptbase)
  - [DefaultScript](evennia.scripts.scripts#defaultscript)
    - _**[BotStarter](evennia.accounts.bots#botstarter)**_

-------------------

*No functions found.*

-------------------

## Bot
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L85)]


 *A Bot will start itself when the server starts (it will generally*
 *not do so on a reload - that will be handled by the normal Portal*
 *session resync)*


#### Bot.character
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### Bot.cmdset_storage
 
 *Getter. Allows for value = self.name. Returns a list of cmdset_storage.*

#### Bot.connection_time
 
 *Returns the maximum connection time of all connected sessions*
 *in seconds. Returns nothing if there are no sessions.*

#### Bot.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### Bot.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Bot.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### Bot.dbref
 
 *Returns the object's dbref on the form #NN.*

#### Bot.idle_time
 
 *Returns the idle time of the least idle session in seconds. If*
 *no sessions are connected it returns nothing.*

#### Bot.is_anonymous
 
 *Always return False. This is a way of comparing User objects to*
 *anonymous users.*

#### Bot.is_authenticated
 
 *Always return True. This is a way to tell if the user has been*
 *authenticated in templates.*

#### Bot.is_bot
 
 *A wrapper for getting database field `db_is_bot`.*

#### Bot.is_connected
 
 *A wrapper for getting database field `db_is_connected`.*

#### Bot.key
 


#### Bot.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### Bot.name
 


#### Bot.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### Bot.pk
 


#### Bot.puppet
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### Bot.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*

#### Bot.uid
 
 *Getter. Retrieves the user id*


### Bot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

```python
__init__(self, *args, **kwargs)
```


 *The `__init__` method of typeclasses is the core operational*
 *code of the typeclass system, where it dynamically re-applies*
 *a class based on the db_typeclass_path database field rather*
 *than use the one in the model.*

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L130)]

```python
at_server_shutdown(self)
```


 *We need to handle this case manually since the shutdown may be*
 *a reset.*

### Bot.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L93)]

```python
basetype_setup(self)
```


 *This sets up the basic properties for the bot.*

### Bot.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L123)]

```python
execute_cmd(self, raw_string, session=None)
```


 *Incoming protocol -> Evennia*

### Bot.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L116)]

```python
msg(self, text=None, from_obj=None, session=None, options=None, **kwargs)
```


 *Evennia -> outgoing protocol*

### Bot.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L109)]

```python
start(self, **kwargs)
```


 *This starts the bot, whatever that may mean.*



-------------------

## BotStarter
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L24)]


 *This non-repeating script has the*
 *sole purpose of kicking its bot*
 *into gear when it is initialized.*


#### BotStarter.account
 
 *A wrapper for getting database field `db_account`.*

#### BotStarter.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### BotStarter.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### BotStarter.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### BotStarter.dbref
 
 *Returns the object's dbref on the form #NN.*

#### BotStarter.desc
 
 *A wrapper for getting database field `db_desc`.*

#### BotStarter.interval
 
 *A wrapper for getting database field `db_interval`.*

#### BotStarter.is_active
 
 *A wrapper for getting database field `db_is_active`.*

#### BotStarter.key
 


#### BotStarter.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### BotStarter.name
 


#### BotStarter.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### BotStarter.obj
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### BotStarter.object
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### BotStarter.persistent
 
 *A wrapper for getting database field `db_persistent`.*

#### BotStarter.pk
 


#### BotStarter.repeats
 
 *A wrapper for getting database field `db_repeats`.*

#### BotStarter.start_delay
 
 *A wrapper for getting database field `db_start_delay`.*

#### BotStarter.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### BotStarter.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

```python
__init__(self, *args, **kwargs)
```


 *The `__init__` method of typeclasses is the core operational*
 *code of the typeclass system, where it dynamically re-applies*
 *a class based on the db_typeclass_path database field rather*
 *than use the one in the model.*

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L51)]

```python
at_repeat(self)
```


 *Called self.interval seconds to keep connection. We cannot use*
 *the IDLE command from inside the game since the system will*
 *not catch it (commands executed from the server side usually*
 *has no sessions). So we update the idle counter manually here*
 *instead. This keeps the bot getting hit by IDLE_TIMEOUT.*

### BotStarter.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L32)]

```python
at_script_creation(self)
```


 *Called once, when script is created.*

### BotStarter.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L66)]

```python
at_server_reload(self)
```


 *If server reloads we don't need to reconnect the protocol*
 *again, this is handled by the portal reconnect mechanism.*

### BotStarter.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L74)]

```python
at_server_shutdown(self)
```


 *Make sure we are shutdown.*

### BotStarter.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L42)]

```python
at_start(self)
```


 *Kick bot into gear.*



-------------------

## IRCBot
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L144)]


 *Bot for handling IRC connections.*


#### IRCBot.character
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### IRCBot.cmdset_storage
 
 *Getter. Allows for value = self.name. Returns a list of cmdset_storage.*

#### IRCBot.connection_time
 
 *Returns the maximum connection time of all connected sessions*
 *in seconds. Returns nothing if there are no sessions.*

#### IRCBot.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### IRCBot.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### IRCBot.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### IRCBot.dbref
 
 *Returns the object's dbref on the form #NN.*

#### IRCBot.idle_time
 
 *Returns the idle time of the least idle session in seconds. If*
 *no sessions are connected it returns nothing.*

#### IRCBot.is_anonymous
 
 *Always return False. This is a way of comparing User objects to*
 *anonymous users.*

#### IRCBot.is_authenticated
 
 *Always return True. This is a way to tell if the user has been*
 *authenticated in templates.*

#### IRCBot.is_bot
 
 *A wrapper for getting database field `db_is_bot`.*

#### IRCBot.is_connected
 
 *A wrapper for getting database field `db_is_connected`.*

#### IRCBot.key
 


#### IRCBot.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### IRCBot.name
 


#### IRCBot.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### IRCBot.pk
 


#### IRCBot.puppet
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### IRCBot.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*

#### IRCBot.uid
 
 *Getter. Retrieves the user id*


### IRCBot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

```python
__init__(self, *args, **kwargs)
```


 *The `__init__` method of typeclasses is the core operational*
 *code of the typeclass system, where it dynamically re-applies*
 *a class based on the db_typeclass_path database field rather*
 *than use the one in the model.*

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





### IRCBot.at_msg_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L208)]

```python
at_msg_send(self, **kwargs)
```


 *Shortcut here or we can end up in infinite loop*

### IRCBot.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L130)]

```python
at_server_shutdown(self)
```


 *We need to handle this case manually since the shutdown may be*
 *a reset.*

### IRCBot.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L93)]

```python
basetype_setup(self)
```


 *This sets up the basic properties for the bot.*

### IRCBot.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L275)]

```python
execute_cmd(self, session=None, txt=None, **kwargs)
```


 *Take incoming data and send it to connected channel. This is*
 *triggered by the bot_data_in Inputfunc.*

#### Args:
 - **session** (Session, optional):  Session responsible for this
  command. Note that this is the bot.
 - **txt** (str, optional):   Command string.
#### Kwargs:
 - **user** (str):  The name of the user who sent the message.
 - **channel** (str):  The name of channel the message was sent to.
 - **type** (str):  Nature of message. Either 'msg', 'action', 'nicklist' or 'ping'.
 - **nicklist** (list, optional):  Set if `type='nicklist'`. This is a list of nicks returned by calling
  the `self.get_nicklist`. It must look for a list `self._nicklist_callers`
  which will contain all callers waiting for the nicklist.
 - **timings** (float, optional):  Set if `type='ping'`. This is the return (in seconds) of a
  ping request triggered with `self.ping`. The return must look for a list
  `self._ping_callers` which will contain all callers waiting for the ping return.

### IRCBot.get_nicklist
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L212)]

```python
get_nicklist(self, caller)
```


 *Retrive the nick list from the connected channel.*

#### Args:
 - **caller** (Object or Account):  The requester of the list. This will
  be stored and echoed to when the irc network replies with the
  requested info.

#### Notes: Since the return is asynchronous, the caller is stored internally
in a list; all callers in this list will get the nick info once it
returns (it is a custom OOB inputfunc option). The callback will not
survive a reload (which should be fine, it's very quick).

### IRCBot.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L253)]

```python
msg(self, text=None, **kwargs)
```


 *Takes text from connected channel (only).*

#### Args:
 - **text** (str, optional):  Incoming text from channel.

#### Kwargs:
 - **options** (dict):  Options dict with the following allowed keys:
  - from_channel (str): dbid of a channel this text originated from.
  - from_obj (list): list of objects sending this text.

### IRCBot.ping
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L232)]

```python
ping(self, caller)
```


 *Fire a ping to the IRC server.*

#### Args:
 - **caller** (Object or Account):  The requester of the ping.

### IRCBot.reconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L245)]

```python
reconnect(self)
```


 *Force a protocol-side reconnect of the client without*
 *having to destroy/recreate the bot "account".*

### IRCBot.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L150)]

```python
start(self, ev_channel=None, irc_botname=None, irc_channel=None, \
    irc_network=None, irc_port=None, irc_ssl=None)
```


 *Start by telling the portal to start a new session.*

#### Args:
 - **ev_channel** (str):  Key of the Evennia channel to connect to.
 - **irc_botname** (str):  Name of bot to connect to irc channel. If
  not set, use `self.key`.
 - **irc_channel** (str):  Name of channel on the form `#channelname`.
 - **irc_network** (str):  URL of the IRC network, like `irc.freenode.net`.
 - **irc_port** (str):  Port number of the irc network, like `6667`.
 - **irc_ssl** (bool):  Indicates whether to use SSL connection.



-------------------

## RSSBot
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L359)]


 *An RSS relayer. The RSS protocol itself runs a ticker to update*
 *its feed at regular intervals.*


#### RSSBot.character
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### RSSBot.cmdset_storage
 
 *Getter. Allows for value = self.name. Returns a list of cmdset_storage.*

#### RSSBot.connection_time
 
 *Returns the maximum connection time of all connected sessions*
 *in seconds. Returns nothing if there are no sessions.*

#### RSSBot.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### RSSBot.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### RSSBot.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### RSSBot.dbref
 
 *Returns the object's dbref on the form #NN.*

#### RSSBot.idle_time
 
 *Returns the idle time of the least idle session in seconds. If*
 *no sessions are connected it returns nothing.*

#### RSSBot.is_anonymous
 
 *Always return False. This is a way of comparing User objects to*
 *anonymous users.*

#### RSSBot.is_authenticated
 
 *Always return True. This is a way to tell if the user has been*
 *authenticated in templates.*

#### RSSBot.is_bot
 
 *A wrapper for getting database field `db_is_bot`.*

#### RSSBot.is_connected
 
 *A wrapper for getting database field `db_is_connected`.*

#### RSSBot.key
 


#### RSSBot.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### RSSBot.name
 


#### RSSBot.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### RSSBot.pk
 


#### RSSBot.puppet
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### RSSBot.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*

#### RSSBot.uid
 
 *Getter. Retrieves the user id*


### RSSBot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

```python
__init__(self, *args, **kwargs)
```


 *The `__init__` method of typeclasses is the core operational*
 *code of the typeclass system, where it dynamically re-applies*
 *a class based on the db_typeclass_path database field rather*
 *than use the one in the model.*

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L130)]

```python
at_server_shutdown(self)
```


 *We need to handle this case manually since the shutdown may be*
 *a reset.*

### RSSBot.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L93)]

```python
basetype_setup(self)
```


 *This sets up the basic properties for the bot.*

### RSSBot.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L406)]

```python
execute_cmd(self, txt=None, session=None, **kwargs)
```


 *Take incoming data and send it to connected channel. This is*
 *triggered by the bot_data_in Inputfunc.*

#### Args:
 - **session** (Session, optional):  Session responsible for this
  command.
 - **txt** (str, optional):   Command string.
 - **kwargs** (dict, optional):  Additional Information passed from bot.
  Not used by the RSSbot by default.

### RSSBot.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L116)]

```python
msg(self, text=None, from_obj=None, session=None, options=None, **kwargs)
```


 *Evennia -> outgoing protocol*

### RSSBot.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L366)]

```python
start(self, ev_channel=None, rss_url=None, rss_rate=None)
```


 *Start by telling the portal to start a new RSS session*

#### Args:
 - **ev_channel** (str):  Key of the Evennia channel to connect to.
 - **rss_url** (str):  Full URL to the RSS feed to subscribe to.
 - **rss_rate** (int):  How often for the feedreader to update.

#### Raises:
 - **RuntimeError**:  If `ev_channel` does not exist.





