
**Source:** [evennia/players/players.py#L0](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L0) | **[^up](evennia.players)**

-------------------

Typeclass for Player objects

Note that this object is primarily intended to
store OOC information, not game info! This
object represents the actual user (not their
character) and has NO actual precence in the
game world (this is handled by the associated
character object, so you should customize that
instead for most things).

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - _**[PlayerSessionHandler](evennia.players.players#playersessionhandler)**_
- AbstractUser
  - [PlayerDB](evennia.players.models#playerdb)
    - _**[DefaultPlayer](evennia.players.players#defaultplayer)**_
      - _**[DefaultGuest](evennia.players.players#defaultguest)**_
- [PlayerDBManager](evennia.players.manager#playerdbmanager)
  - [PlayerManager](evennia.players.manager#playermanager)
- [AttributeHandler](evennia.typeclasses.attributes#attributehandler)
  - [NickHandler](evennia.typeclasses.attributes#nickhandler)
- [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
  - [PlayerManager](evennia.players.manager#playermanager)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ChannelDB](evennia.comms.models#channeldb)
  - [ObjectDB](evennia.objects.models#objectdb)
  - [PlayerDB](evennia.players.models#playerdb)
    - _**[DefaultPlayer](evennia.players.players#defaultplayer)**_
      - _**[DefaultGuest](evennia.players.players#defaultguest)**_
- [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
  - [TypeclassBase](evennia.typeclasses.models#typeclassbase)
- newobject
  - [CmdSetHandler](evennia.commands.cmdsethandler#cmdsethandler)
  - [ScriptHandler](evennia.scripts.scripthandler#scripthandler)
  - [lazy_property](evennia.utils.utils#lazy_property)

-------------------

*No functions found.*

-------------------

## DefaultGuest
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L892)]


 > This class is used for guest logins. Unlike Players, Guests and
 > their characters are deleted after disconnection.


#### DefaultGuest.character
 
 > This is a legacy convenience link for use with `MULTISESSION_MODE`.

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### DefaultGuest.characters
 


#### DefaultGuest.cmdset_storage
 
 > Getter. Allows for value = self.name. Returns a list of cmdset_storage.

#### DefaultGuest.connection_time
 
 > Returns the maximum connection time of all connected sessions
 > in seconds. Returns nothing if there are no sessions.

#### DefaultGuest.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### DefaultGuest.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultGuest.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### DefaultGuest.dbref
 
 > Returns the object's dbref on the form #NN.

#### DefaultGuest.idle_time
 
 > Returns the idle time of the least idle session in seconds. If
 > no sessions are connected it returns nothing.

#### DefaultGuest.is_bot
 
 > A wrapper for getting database field `db_is_bot`.

#### DefaultGuest.is_connected
 
 > A wrapper for getting database field `db_is_connected`.

#### DefaultGuest.key
 


#### DefaultGuest.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### DefaultGuest.name
 


#### DefaultGuest.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### DefaultGuest.pk
 


#### DefaultGuest.puppet
 
 > This is a legacy convenience link for use with `MULTISESSION_MODE`.

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### DefaultGuest.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.

#### DefaultGuest.uid
 
 > Getter. Retrieves the user id


### DefaultGuest.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L237)]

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




#### DefaultGuest.cmdset
 *Handler*
#### DefaultGuest.nicks
 *Handler*
#### DefaultGuest.scripts
 *Handler*
#### DefaultGuest.sessions
 *Handler*

### DefaultGuest.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L511)]

```python
access(self, accessing_obj, access_type="read", default=False, \
    no_superuser_bypass=False, **kwargs)
```


 > Determines if another object has permission to access this
 > object in whatever way.

#### Args:
 - **accessing_obj** (Object):  Object trying to access this one.
 - **access_type** (str, optional):  Type of access sought.
 - **default** (bool, optional):  What to return if no lock of
  access_type was found
 - **no_superuser_bypass** (bool, optional):  Turn off superuser
  lock bypassing. Be careful with this one.

#### Kwargs:
 - **kwargs** (any):  Passed to the at_access hook along with the result.

#### Returns:
 - **result** (bool):  Result of access check.

### DefaultGuest.at_access
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L629)]

```python
at_access(self, result, accessing_obj, access_type, **kwargs)
```


 > This is triggered after an access-call on this Player has
  completed.

#### Args:
 - **result** (bool):  The result of the access check.
 - **accessing_obj** (any):  The object requesting the access
  check.
 - **access_type** (str):  The type of access checked.

#### Kwargs:
 - **kwargs** (any):  These are passed on from the access check
  and can be used to relay custom instructions from the
  check mechanism.

#### Notes:
This method cannot affect the result of the lock check and
its return value is not used in any way. It can be used
e.g.  to customize error messages in a central location or
create other effects based on the access result.

### DefaultGuest.at_cmdset_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L654)]

```python
at_cmdset_get(self, **kwargs)
```


 > Called just *before* cmdsets on this player are requested by
 > the command handler. The cmdsets are available as
 > `self.cmdset`. If changes need to be done on the fly to the
 > cmdset before passing them on to the cmdhandler, this is the
 > place to do it.  This is called also if the player currently
 > have no cmdsets. kwargs are usually not used unless the
 > cmdset is generated dynamically.

### DefaultGuest.at_disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L909)]

```python
at_disconnect(self)
```


 > A Guest's characters aren't meant to linger on the server.
 > When a Guest disconnects, we remove its character.

### DefaultGuest.at_failed_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L757)]

```python
at_failed_login(self, session)
```


 > Called by the login process if a user account is targeted correctly
 > but provided with an invalid password. By default it does nothing,
 > but exists to be overriden.

#### Args:
 - **session** (session):  Session logging in.

### DefaultGuest.at_first_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L667)]

```python
at_first_login(self)
```


 > Called the very first time this player logs into the game.
 > Note that this is called *before* at_pre_login, so no session
 > is established and usually no character is yet assigned at
 > this point. This hook is intended for player-specific setup
 > like configurations.

### DefaultGuest.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L606)]

```python
at_first_save(self)
```


 > This is a generic hook called by Evennia when this object is
 > saved to the database the very first time.  You generally
 > don't override this method but the hooks called by it.

### DefaultGuest.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L586)]

```python
at_init(self)
```


 > This is always called whenever this object is initiated --
 > that is, whenever it its typeclass is cached from memory. This
 > happens on-demand first time the object is used or activated
 > in some way after being created but also after each server
 > restart or reload. In the case of player objects, this usually
 > happens the moment the player logs in or reconnects after a
 > reload.

### DefaultGuest.at_look
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L820)]

```python
at_look(self, target=None, session=None)
```


 > Called when this object executes a look. It allows to customize
 > just what this means.

#### Args:
 - **target** (Object or list, optional):  An object or a list
  objects to inspect.
 - **session** (Session, optional):  The session doing this look.

#### Returns:
 - **look_string** (str):  A prepared look string, ready to send
  off to any recipient (usually to ourselves)

### DefaultGuest.at_message_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L790)]

```python
at_message_receive(self, message, from_obj=None)
```


 > This is currently unused.

### DefaultGuest.at_message_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L797)]

```python
at_message_send(self, message, to_object)
```


 > This is currently unused.

### DefaultGuest.at_player_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L572)]

```python
at_player_creation(self)
```


 > This is called once, the very first time the player is created
 > (i.e. first time they register with the game). It's a good
 > place to store attributes all players should have, like
 > configuration values etc.

### DefaultGuest.at_post_disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L930)]

```python
at_post_disconnect(self)
```


 > Guests aren't meant to linger on the server, either. We need
 > to wait until after the Guest disconnects to delete it,
 > though.

### DefaultGuest.at_post_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L897)]

```python
at_post_login(self, session=None)
```


 > In theory, guests only have one character regardless of which
 > MULTISESSION_MODE we're in. They don't get a choice.

#### Args:
 - **session** (Session, optional):  Session connecting.

### DefaultGuest.at_pre_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L678)]

```python
at_pre_login(self)
```


 > Called every time the user logs in, just before the actual
 > login-state is set.

### DefaultGuest.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L804)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save
 > non-persistent properties across a restart, this is the place
 > to do it.

### DefaultGuest.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L920)]

```python
at_server_shutdown(self)
```


 > We repeat the functionality of `at_disconnect()` here just to
 > be on the safe side.

### DefaultGuest.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L558)]

```python
basetype_setup(self)
```


 > This sets up the basic properties for a player. Overload this
 > with at_player_creation rather than changing this method.

### DefaultGuest.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L362)]

```python
delete(self, *args, **kwargs)
```


 > Deletes the player permanently.

#### Notes:
  `*args` and `**kwargs` are passed on to the base delete
  mechanism (these are usually not used).

### DefaultGuest.disconnect_session_from_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L194)]

```python
disconnect_session_from_player(self, session)
```


 > Access method for disconnecting a given session from the
 > player (connection happens automatically in the
 > sessionhandler)

#### Args:
 - **session** (Session):  Session to disconnect.

### DefaultGuest.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L427)]

```python
execute_cmd(self, raw_string, session=None, **kwargs)
```


 > Do something as this player. This method is never called normally,
 > but only when the player object itself is supposed to execute the
 > command. It takes player nicks into account, but not nicks of
 > eventual puppets.

#### Args:
 - **raw_string** (str):  Raw command input coming from the command line.
 - **session** (Session, optional):  The session to be responsible
  for the command-send

#### Kwargs:
 - **kwargs** (any):  Other keyword arguments will be added to the
  found command object instance as variables before it
  executes. This is unused by default Evennia but may be
  used to set flags and change operating paramaters for
  commands at run-time.

### DefaultGuest.get_all_puppets
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L331)]

```python
get_all_puppets(self)
```


 > Get all currently puppeted objects.

#### Returns:
 - **puppets** (list):  All puppeted objects currently controlled
  by this Player.

### DefaultGuest.get_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L316)]

```python
get_puppet(self, session)
```


 > Get an object puppeted by this session through this player. This is
 > the main method for retrieving the puppeted object from the
 > player's end.

#### Args:
 - **session** (Session):  Find puppeted object based on this session

#### Returns:
 - **puppet** (Object):  The matching puppeted object, if any.

### DefaultGuest.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L388)]

```python
msg(self, text=None, from_obj=None, session=None, options=None, **kwargs)
```


 > Evennia -> User
 > This is the main route for sending data back to the user from the
 > server.

#### Args:
 - **text** (str, optional):  text data to send
 - **from_obj** (Object or Player, optional):  Object sending. If given,
  its at_msg_send() hook will be called.
 - **session** (Session or list, optional):  Session object or a list of
  Sessions to receive this send. If given, overrules the
  default send behavior for the current
  MULTISESSION_MODE.
 - **options** (list):  Protocol-specific options. Passed on to the protocol.
#### Kwargs:
 - **any** (dict):  All other keywords are passed on to the protocol.

### DefaultGuest.puppet_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L211)]

```python
puppet_object(self, session, obj)
```


 > Use the given session to control (puppet) the given object (usually
 > a Character type).

#### Args:
 - **session** (Session):  session to use for puppeting
 - **obj** (Object):  the object to start puppeting

#### Raises:
 - **RuntimeError**:  If puppeting is not possible, the
  `exception.msg` will contain the reason.

### DefaultGuest.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L458)]

```python
search(self, searchdata, return_puppet=False, search_object=False, \
    typeclass=None, nofound_string=None, multimatch_string=None, \
    **kwargs)
```


 > This is similar to `DefaultObject.search` but defaults to searching
 > for Players only.

#### Args:
 - **searchdata** (str or int):  Search criterion, the Player's
  key or dbref to search for.
 - **return_puppet** (bool, optional):  Instructs the method to
  return matches as the object the Player controls rather
  than the Player itself (or None) if nothing is puppeted).
 - **search_object** (bool, optional):  Search for Objects instead of
  Players. This is used by e.g. the @examine command when
  wanting to examine Objects while OOC.
 - **typeclass** (Player typeclass, optional):  Limit the search
  only to this particular typeclass. This can be used to
  limit to specific player typeclasses or to limit the search
  to a particular Object typeclass if `search_object` is True.
 - **nofound_string** (str, optional):  A one-time error message
  to echo if `searchdata` leads to no matches. If not given,
  will fall back to the default handler.
 - **multimatch_string** (str, optional):  A one-time error
  message to echo if `searchdata` leads to multiple matches.
  If not given, will fall back to the default handler.

 > Return:
 - **match** (Player, Object or None):  A single Player or Object match.
#### Notes:
Extra keywords are ignored, but are allowed in call in
order to make API more consistent with
objects.objects.DefaultObject.search.

### DefaultGuest.unpuppet_all
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L309)]

```python
unpuppet_all(self)
```


 > Disconnect all puppets. This is called by server before a
 > reset/shutdown.

### DefaultGuest.unpuppet_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L284)]

```python
unpuppet_object(self, session)
```


 > Disengage control over an object.

#### Args:
 - **session** (Session or list):  The session or a list of
  sessions to disengage from their puppets.

#### Raises:
RuntimeError With message about error.



-------------------

## DefaultPlayer
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L103)]


 > This is the base Typeclass for all Players. Players represent
 > the person playing the game and tracks account info, password
 > etc. They are OOC entities without presence in-game. A Player
 > can connect to a Character Object in order to "enter" the
 > game.

 > Player Typeclass API:

 > * Available properties (only available on initiated typeclass objects)

- key (string) - name of player
- name (string)- wrapper for user.username
- aliases (list of strings) - aliases to the object. Will be saved to
  database as AliasDB entries but returned as strings.
- dbref (int, read-only) - unique #id-number. Also "id" can be used.
- date_created (string) - time stamp of object creation
- permissions (list of strings) - list of permission strings
- user (User, read-only) - django User authorization object
- obj (Object) - game object controlled by player. 'character' can also
  be used.
- sessions (list of Sessions) - sessions connected to this player
- is_superuser (bool, read-only) - if the connected user is a superuser

 > * Handlers

- locks - lock-handler: use locks.add() to add new lock strings
- db - attribute-handler: store/retrieve database attributes on this
  self.db.myattr=val, val=self.db.myattr
- ndb - non-persistent attribute handler: same as db but does not
  create a database entry when storing data
- scripts - script-handler. Add new scripts to object with scripts.add()
- cmdset - cmdset-handler. Use cmdset.add() to add new cmdsets to object
- nicks - nick-handler. New nicks with nicks.add().

 > * Helper methods

- msg(text=None, from_obj=None, session=None, options=None, **kwargs)
- execute_cmd(raw_string)
- search(ostring, global_search=False, attribute_name=None,
  use_nicks=False, location=None,
  ignore_errors=False, player=False)
- is_typeclass(typeclass, exact=False)
- swap_typeclass(new_typeclass, clean_attributes=False, no_default=True)
- access(accessing_obj, access_type='read', default=False, no_superuser_bypass=False)
- check_permstring(permstring)

 > * Hook methods

basetype_setup()
at_player_creation()

> note that the following hooks are also found on Objects and are
  usually handled on the character level:

- at_init()
- at_access()
- at_cmdset_get(**kwargs)
- at_first_login()
- at_post_login(session=None)
- at_disconnect()
- at_message_receive()
- at_message_send()
- at_server_reload()
- at_server_shutdown()




#### DefaultPlayer.character
 
 > This is a legacy convenience link for use with `MULTISESSION_MODE`.

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### DefaultPlayer.characters
 


#### DefaultPlayer.cmdset_storage
 
 > Getter. Allows for value = self.name. Returns a list of cmdset_storage.

#### DefaultPlayer.connection_time
 
 > Returns the maximum connection time of all connected sessions
 > in seconds. Returns nothing if there are no sessions.

#### DefaultPlayer.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### DefaultPlayer.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultPlayer.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### DefaultPlayer.dbref
 
 > Returns the object's dbref on the form #NN.

#### DefaultPlayer.idle_time
 
 > Returns the idle time of the least idle session in seconds. If
 > no sessions are connected it returns nothing.

#### DefaultPlayer.is_bot
 
 > A wrapper for getting database field `db_is_bot`.

#### DefaultPlayer.is_connected
 
 > A wrapper for getting database field `db_is_connected`.

#### DefaultPlayer.key
 


#### DefaultPlayer.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### DefaultPlayer.name
 


#### DefaultPlayer.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### DefaultPlayer.pk
 


#### DefaultPlayer.puppet
 
 > This is a legacy convenience link for use with `MULTISESSION_MODE`.

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### DefaultPlayer.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.

#### DefaultPlayer.uid
 
 > Getter. Retrieves the user id


### DefaultPlayer.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L237)]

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




#### DefaultPlayer.cmdset
 *Handler*
#### DefaultPlayer.nicks
 *Handler*
#### DefaultPlayer.scripts
 *Handler*
#### DefaultPlayer.sessions
 *Handler*

### DefaultPlayer.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L511)]

```python
access(self, accessing_obj, access_type="read", default=False, \
    no_superuser_bypass=False, **kwargs)
```


 > Determines if another object has permission to access this
 > object in whatever way.

#### Args:
 - **accessing_obj** (Object):  Object trying to access this one.
 - **access_type** (str, optional):  Type of access sought.
 - **default** (bool, optional):  What to return if no lock of
  access_type was found
 - **no_superuser_bypass** (bool, optional):  Turn off superuser
  lock bypassing. Be careful with this one.

#### Kwargs:
 - **kwargs** (any):  Passed to the at_access hook along with the result.

#### Returns:
 - **result** (bool):  Result of access check.

### DefaultPlayer.at_access
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L629)]

```python
at_access(self, result, accessing_obj, access_type, **kwargs)
```


 > This is triggered after an access-call on this Player has
  completed.

#### Args:
 - **result** (bool):  The result of the access check.
 - **accessing_obj** (any):  The object requesting the access
  check.
 - **access_type** (str):  The type of access checked.

#### Kwargs:
 - **kwargs** (any):  These are passed on from the access check
  and can be used to relay custom instructions from the
  check mechanism.

#### Notes:
This method cannot affect the result of the lock check and
its return value is not used in any way. It can be used
e.g.  to customize error messages in a central location or
create other effects based on the access result.

### DefaultPlayer.at_cmdset_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L654)]

```python
at_cmdset_get(self, **kwargs)
```


 > Called just *before* cmdsets on this player are requested by
 > the command handler. The cmdsets are available as
 > `self.cmdset`. If changes need to be done on the fly to the
 > cmdset before passing them on to the cmdhandler, this is the
 > place to do it.  This is called also if the player currently
 > have no cmdsets. kwargs are usually not used unless the
 > cmdset is generated dynamically.

### DefaultPlayer.at_disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L768)]

```python
at_disconnect(self, reason=None)
```


 > Called just before user is disconnected.

#### Args:
 - **reason** (str, optional):  The reason given for the disconnect,
  (echoed to the connection channel by default).

### DefaultPlayer.at_failed_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L757)]

```python
at_failed_login(self, session)
```


 > Called by the login process if a user account is targeted correctly
 > but provided with an invalid password. By default it does nothing,
 > but exists to be overriden.

#### Args:
 - **session** (session):  Session logging in.

### DefaultPlayer.at_first_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L667)]

```python
at_first_login(self)
```


 > Called the very first time this player logs into the game.
 > Note that this is called *before* at_pre_login, so no session
 > is established and usually no character is yet assigned at
 > this point. This hook is intended for player-specific setup
 > like configurations.

### DefaultPlayer.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L606)]

```python
at_first_save(self)
```


 > This is a generic hook called by Evennia when this object is
 > saved to the database the very first time.  You generally
 > don't override this method but the hooks called by it.

### DefaultPlayer.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L586)]

```python
at_init(self)
```


 > This is always called whenever this object is initiated --
 > that is, whenever it its typeclass is cached from memory. This
 > happens on-demand first time the object is used or activated
 > in some way after being created but also after each server
 > restart or reload. In the case of player objects, this usually
 > happens the moment the player logs in or reconnects after a
 > reload.

### DefaultPlayer.at_look
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L820)]

```python
at_look(self, target=None, session=None)
```


 > Called when this object executes a look. It allows to customize
 > just what this means.

#### Args:
 - **target** (Object or list, optional):  An object or a list
  objects to inspect.
 - **session** (Session, optional):  The session doing this look.

#### Returns:
 - **look_string** (str):  A prepared look string, ready to send
  off to any recipient (usually to ourselves)

### DefaultPlayer.at_message_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L790)]

```python
at_message_receive(self, message, from_obj=None)
```


 > This is currently unused.

### DefaultPlayer.at_message_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L797)]

```python
at_message_send(self, message, to_object)
```


 > This is currently unused.

### DefaultPlayer.at_player_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L572)]

```python
at_player_creation(self)
```


 > This is called once, the very first time the player is created
 > (i.e. first time they register with the game). It's a good
 > place to store attributes all players should have, like
 > configuration values etc.

### DefaultPlayer.at_post_disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L780)]

```python
at_post_disconnect(self)
```


 > This is called *after* disconnection is complete. No messages
 > can be relayed to the player from here. After this call, the
 > player should not be accessed any more, making this a good
 > spot for deleting it (in the case of a guest player account,
 > for example).

### DefaultPlayer.at_post_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L709)]

```python
at_post_login(self, session=None)
```


 > Called at the end of the login process, just before letting
 > the player loose.

#### Args:
 - **session** (Session, optional):  Session logging in, if any.

#### Notes:
This is called *before* an eventual Character's
`at_post_login` hook. By default it is used to set up
auto-puppeting based on `MULTISESSION_MODE`.

### DefaultPlayer.at_pre_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L678)]

```python
at_pre_login(self)
```


 > Called every time the user logs in, just before the actual
 > login-state is set.

### DefaultPlayer.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L804)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save
 > non-persistent properties across a restart, this is the place
 > to do it.

### DefaultPlayer.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L813)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DefaultPlayer.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L558)]

```python
basetype_setup(self)
```


 > This sets up the basic properties for a player. Overload this
 > with at_player_creation rather than changing this method.

### DefaultPlayer.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L362)]

```python
delete(self, *args, **kwargs)
```


 > Deletes the player permanently.

#### Notes:
  `*args` and `**kwargs` are passed on to the base delete
  mechanism (these are usually not used).

### DefaultPlayer.disconnect_session_from_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L194)]

```python
disconnect_session_from_player(self, session)
```


 > Access method for disconnecting a given session from the
 > player (connection happens automatically in the
 > sessionhandler)

#### Args:
 - **session** (Session):  Session to disconnect.

### DefaultPlayer.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L427)]

```python
execute_cmd(self, raw_string, session=None, **kwargs)
```


 > Do something as this player. This method is never called normally,
 > but only when the player object itself is supposed to execute the
 > command. It takes player nicks into account, but not nicks of
 > eventual puppets.

#### Args:
 - **raw_string** (str):  Raw command input coming from the command line.
 - **session** (Session, optional):  The session to be responsible
  for the command-send

#### Kwargs:
 - **kwargs** (any):  Other keyword arguments will be added to the
  found command object instance as variables before it
  executes. This is unused by default Evennia but may be
  used to set flags and change operating paramaters for
  commands at run-time.

### DefaultPlayer.get_all_puppets
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L331)]

```python
get_all_puppets(self)
```


 > Get all currently puppeted objects.

#### Returns:
 - **puppets** (list):  All puppeted objects currently controlled
  by this Player.

### DefaultPlayer.get_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L316)]

```python
get_puppet(self, session)
```


 > Get an object puppeted by this session through this player. This is
 > the main method for retrieving the puppeted object from the
 > player's end.

#### Args:
 - **session** (Session):  Find puppeted object based on this session

#### Returns:
 - **puppet** (Object):  The matching puppeted object, if any.

### DefaultPlayer.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L388)]

```python
msg(self, text=None, from_obj=None, session=None, options=None, **kwargs)
```


 > Evennia -> User
 > This is the main route for sending data back to the user from the
 > server.

#### Args:
 - **text** (str, optional):  text data to send
 - **from_obj** (Object or Player, optional):  Object sending. If given,
  its at_msg_send() hook will be called.
 - **session** (Session or list, optional):  Session object or a list of
  Sessions to receive this send. If given, overrules the
  default send behavior for the current
  MULTISESSION_MODE.
 - **options** (list):  Protocol-specific options. Passed on to the protocol.
#### Kwargs:
 - **any** (dict):  All other keywords are passed on to the protocol.

### DefaultPlayer.puppet_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L211)]

```python
puppet_object(self, session, obj)
```


 > Use the given session to control (puppet) the given object (usually
 > a Character type).

#### Args:
 - **session** (Session):  session to use for puppeting
 - **obj** (Object):  the object to start puppeting

#### Raises:
 - **RuntimeError**:  If puppeting is not possible, the
  `exception.msg` will contain the reason.

### DefaultPlayer.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L458)]

```python
search(self, searchdata, return_puppet=False, search_object=False, \
    typeclass=None, nofound_string=None, multimatch_string=None, \
    **kwargs)
```


 > This is similar to `DefaultObject.search` but defaults to searching
 > for Players only.

#### Args:
 - **searchdata** (str or int):  Search criterion, the Player's
  key or dbref to search for.
 - **return_puppet** (bool, optional):  Instructs the method to
  return matches as the object the Player controls rather
  than the Player itself (or None) if nothing is puppeted).
 - **search_object** (bool, optional):  Search for Objects instead of
  Players. This is used by e.g. the @examine command when
  wanting to examine Objects while OOC.
 - **typeclass** (Player typeclass, optional):  Limit the search
  only to this particular typeclass. This can be used to
  limit to specific player typeclasses or to limit the search
  to a particular Object typeclass if `search_object` is True.
 - **nofound_string** (str, optional):  A one-time error message
  to echo if `searchdata` leads to no matches. If not given,
  will fall back to the default handler.
 - **multimatch_string** (str, optional):  A one-time error
  message to echo if `searchdata` leads to multiple matches.
  If not given, will fall back to the default handler.

 > Return:
 - **match** (Player, Object or None):  A single Player or Object match.
#### Notes:
Extra keywords are ignored, but are allowed in call in
order to make API more consistent with
objects.objects.DefaultObject.search.

### DefaultPlayer.unpuppet_all
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L309)]

```python
unpuppet_all(self)
```


 > Disconnect all puppets. This is called by server before a
 > reset/shutdown.

### DefaultPlayer.unpuppet_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L284)]

```python
unpuppet_object(self, session)
```


 > Disengage control over an object.

#### Args:
 - **session** (Session or list):  The session or a list of
  sessions to disengage from their puppets.

#### Raises:
RuntimeError With message about error.



-------------------

## PlayerSessionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L44)]


 > Manages the session(s) attached to a player.



### PlayerSessionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L50)]

```python
__init__(self, player)
```


 > Initializes the handler.

#### Args:
 - **player** (Player):  The Player on which this handler is defined.





### PlayerSessionHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L81)]

```python
all(self)
```


 > Alias to get(), returning all sessions.

#### Returns:
 - **sessions** (list):  All sessions.

### PlayerSessionHandler.count
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L91)]

```python
count(self)
```


 > Get amount of sessions connected.

#### Returns:
 - **sesslen** (int):  Number of sessions handled.

### PlayerSessionHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L60)]

```python
get(self, sessid=None)
```


 > Get the sessions linked to this object.

#### Args:
 - **sessid** (int, optional):  Specify a given session by
  session id.

#### Returns:
 - **sessions** (list):  A list of Session objects. If `sessid`
  is given, this is a list with one (or zero) elements.





