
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
      - _**[GrapevineBot](evennia.accounts.bots#grapevinebot)**_
      - _**[IRCBot](evennia.accounts.bots#ircbot)**_
      - _**[RSSBot](evennia.accounts.bots#rssbot)**_
- [ScriptBase](evennia.scripts.scripts#scriptbase)
  - [DefaultScript](evennia.scripts.scripts#defaultscript)
    - _**[BotStarter](evennia.accounts.bots#botstarter)**_

-------------------

*No functions found.*

-------------------

## Bot
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L89)]


 *A Bot will start itself when the server starts (it will generally*
 *not do so on a reload - that will be handled by the normal Portal*
 *session resync)*


#### Bot.character
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### Bot.characters
 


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
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L266)]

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







-------------------

## BotStarter
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L27)]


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
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L266)]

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







-------------------

## GrapevineBot
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L463)]


 *g Grapevine (https://grapevine.haus) relayer. The channel to connect to is the first*
 *name in the settings.GRAPEVINE_CHANNELS list.*


#### GrapevineBot.character
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### GrapevineBot.characters
 


#### GrapevineBot.cmdset_storage
 
 *Getter. Allows for value = self.name. Returns a list of cmdset_storage.*

#### GrapevineBot.connection_time
 
 *Returns the maximum connection time of all connected sessions*
 *in seconds. Returns nothing if there are no sessions.*

#### GrapevineBot.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### GrapevineBot.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### GrapevineBot.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### GrapevineBot.dbref
 
 *Returns the object's dbref on the form #NN.*

#### GrapevineBot.idle_time
 
 *Returns the idle time of the least idle session in seconds. If*
 *no sessions are connected it returns nothing.*

#### GrapevineBot.is_anonymous
 
 *Always return False. This is a way of comparing User objects to*
 *anonymous users.*

#### GrapevineBot.is_authenticated
 
 *Always return True. This is a way to tell if the user has been*
 *authenticated in templates.*

#### GrapevineBot.is_bot
 
 *A wrapper for getting database field `db_is_bot`.*

#### GrapevineBot.is_connected
 
 *A wrapper for getting database field `db_is_connected`.*

#### GrapevineBot.key
 


#### GrapevineBot.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### GrapevineBot.name
 


#### GrapevineBot.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### GrapevineBot.pk
 


#### GrapevineBot.puppet
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### GrapevineBot.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*

#### GrapevineBot.uid
 
 *Getter. Retrieves the user id*


### GrapevineBot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L266)]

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







-------------------

## IRCBot
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L151)]


 *Bot for handling IRC connections.*


#### IRCBot.character
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### IRCBot.characters
 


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
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L266)]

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







-------------------

## RSSBot
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/bots.py#L395)]


 *An RSS relayer. The RSS protocol itself runs a ticker to update*
 *its feed at regular intervals.*


#### RSSBot.character
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### RSSBot.characters
 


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
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L266)]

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









