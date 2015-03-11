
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
  - [CmdSetHandler](evennia.commands.cmdsethandler#cmdsethandler)
  - [ScriptHandler](evennia.scripts.scripthandler#scripthandler)
  - [lazy_property](evennia.utils.utils#lazy_property)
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
  - [PlayerDB](evennia.players.models#playerdb)
    - _**[DefaultPlayer](evennia.players.players#defaultplayer)**_
      - _**[DefaultGuest](evennia.players.players#defaultguest)**_
- [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
  - [TypeclassBase](evennia.typeclasses.models#typeclassbase)

-------------------

*No functions found.*

-------------------

## DefaultGuest
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L702)]


 > This class is used for guest logins. Unlike Players, Guests and their
 > characters are deleted after disconnection.


#### DefaultGuest.character
 
 > This is a legacy convenience link for users of
 > MULTISESSION_MODE 0 or 1. It will return
 > only the first puppet. For mode 2, this returns
 > a list of all characters.

#### DefaultGuest.characters
 


#### DefaultGuest.cmdset_storage
 
 > Getter. Allows for value = self.name. Returns a list of cmdset_storage.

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
 
 > This is a legacy convenience link for users of
 > MULTISESSION_MODE 0 or 1. It will return
 > only the first puppet. For mode 2, this returns
 > a list of all characters.

#### DefaultGuest.sessions
 
 > Return all sessions connected to this player

#### DefaultGuest.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.

#### DefaultGuest.uid
 
 > Getter. Retrieves the user id


### DefaultGuest.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L188)]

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
  1. Attempt to load typeclass stored in db_typeclass_path
  1. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  1. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  1. If everything else fails, use the database model.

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

### DefaultGuest.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L490)]

```python
access(self, accessing_obj, access_type="read", default=False, **kwargs)
```


 > Determines if another object has permission to access this object
 > in whatever way.

  accessing_obj (Object)- object trying to access this one
  access_type (string) - type of access sought
  default (bool) - what to return if no lock of access_type was found
  **kwargs - passed to the at_access hook along with the result.

### DefaultGuest.at_access
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L584)]

```python
at_access(self, result, accessing_obj, access_type, **kwargs)
```


 > This is called with the result of an access call, along with
 > any kwargs used for that call. The return of this method does
 > not affect the result of the lock check. It can be used e.g. to
 > customize error messages in a central location or other effects
 > based on the access result.

### DefaultGuest.at_cmdset_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L594)]

```python
at_cmdset_get(self, **kwargs)
```


 > Called just before cmdsets on this player are requested by the
 > command handler. If changes need to be done on the fly to the
 > cmdset before passing them on to the cmdhandler, this is the
 > place to do it.  This is called also if the player currently
 > have no cmdsets.  kwargs are usually not used unless the
 > cmdset is generated dynamically.

### DefaultGuest.at_disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L715)]

```python
at_disconnect(self)
```


 > A Guest's characters aren't meant to linger on the server. When a
 > Guest disconnects, we remove its character.

### DefaultGuest.at_first_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L605)]

```python
at_first_login(self)
```


 > Called the very first time this player logs into the game.

### DefaultGuest.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L562)]

```python
at_first_save(self)
```


 > This is a generic hook called by Evennia when this object is
 > saved to the database the very first time.  You generally
 > don't override this method but the hooks called by it.

### DefaultGuest.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L543)]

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

### DefaultGuest.at_message_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L670)]

```python
at_message_receive(self, message, from_obj=None)
```


 > Called when any text is emitted to this
 > object. If it returns False, no text
 > will be sent automatically.

### DefaultGuest.at_message_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L678)]

```python
at_message_send(self, message, to_object)
```


 > Called whenever this object tries to send text
 > to another object. Only called if the object supplied
 > itself as a sender in the msg() call.

### DefaultGuest.at_player_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L531)]

```python
at_player_creation(self)
```


 > This is called once, the very first time
 > the player is created (i.e. first time they
 > register with the game). It's a good place
 > to store attributes all players should have,
 > like configuration values etc.

### DefaultGuest.at_post_disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L734)]

```python
at_post_disconnect(self)
```


 > Guests aren't meant to linger on the server, either. We need to wait
 > until after the Guest disconnects to delete it, though.

### DefaultGuest.at_post_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L707)]

```python
at_post_login(self, sessid=None)
```


 > In theory, guests only have one character regardless of which
 > MULTISESSION_MODE we're in. They don't get a choice.

### DefaultGuest.at_pre_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L611)]

```python
at_pre_login(self)
```


 > Called every time the user logs in, just before the actual
 > login-state is set.

### DefaultGuest.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L686)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DefaultGuest.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L725)]

```python
at_server_shutdown(self)
```


 > We repeat at_disconnect() here just to be on the safe side.

### DefaultGuest.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L517)]

```python
basetype_setup(self)
```


 > This sets up the basic properties for a player.
 > Overload this with at_player_creation rather than
 > changing this method.

### DefaultGuest.check_permstring
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L504)]

```python
check_permstring(self, permstring)
```


 > This explicitly checks the given string against this object's
 > 'permissions' property without involving any locks.

 > permstring (string) - permission string that need to match a permission
  on the object. (example: 'Builders')
 > Note that this method does -not- call the at_access hook.

### DefaultGuest.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L315)]

```python
delete(self, *args, **kwargs)
```


 > Deletes the player permanently.

### DefaultGuest.disconnect_session_from_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L151)]

```python
disconnect_session_from_player(self, sessid)
```


 > Access method for disconnecting a given session from the player
 > (connection happens automatically in the sessionhandler)

### DefaultGuest.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L376)]

```python
execute_cmd(self, raw_string, sessid=None, **kwargs)
```


 > Do something as this player. This method is never called normally,
 > but only when the player object itself is supposed to execute the
 > command. It takes player nicks into account, but not nicks of
 > eventual puppets.

 > raw_string - raw command input coming from the command line.
 > sessid - the optional session id to be responsible for the command-send
 > **kwargs - other keyword arguments will be added to the found command
  object instace as variables before it executes. This is
  unused by default Evennia but may be used to set flags and
  change operating paramaters for commands at run-time.

### DefaultGuest.get_all_puppets
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L289)]

```python
get_all_puppets(self, return_dbobj=False)
```


 > Get all currently puppeted objects as a list

### DefaultGuest.get_all_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L143)]

```python
get_all_sessions(self)
```


 > Return all sessions connected to this player

### DefaultGuest.get_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L273)]

```python
get_puppet(self, sessid, return_dbobj=False)
```


 > Get an object puppeted by this session through this player. This is
 > the main method for retrieving the puppeted object from the
 > player's end.

 > sessid - return character connected to this sessid,

### DefaultGuest.get_session
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L133)]

```python
get_session(self, sessid)
```


 > Return session with given sessid connected to this player.
 > note that the sessionhandler also accepts sessid as an iterable.

### DefaultGuest.is_typeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L437)]

```python
is_typeclass(self, typeclass, exact=False)
```


 > Returns true if this object has this type
  OR has a typeclass which is an subclass of
  the given typeclass.

 > typeclass - can be a class object or the
  python path to such an object to match against.

 > exact - returns true only if the object's
  type is exactly this typeclass, ignoring
  parents.

#### Returns: Boolean

### DefaultGuest.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L336)]

```python
msg(self, text=None, from_obj=None, sessid=None, **kwargs)
```


 > Evennia -> User
 > This is the main route for sending data back to the user from the
 > server.

#### Args:
 - **text** (str, optional):  text data to send
 - **from_obj** (Object or Player, optional):  object sending. If given,
  its at_msg_send() hook will be called.
 - **sessid** (int or list, optional):  session id or ids to receive this
  send. If given, overrules MULTISESSION_MODE.
#### Notes:
All other keywords are passed on to the protocol.

### DefaultGuest.puppet_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L166)]

```python
puppet_object(self, sessid, obj)
```


 > Use the given session to control (puppet) the given object (usually
 > a Character type).

#### Args:
 - **sessid** (int):  session id of session to connect
 - **obj** (Object):  the object to start puppeting

#### Raises:
RuntimeError with message if puppeting is not possible

 > returns True if successful, False otherwise

### DefaultGuest.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L405)]

```python
search(self, searchdata, return_puppet=False, nofound_string=None, \
    multimatch_string=None, **kwargs)
```


 > This is similar to the ObjectDB search method but will search for
 > Players only. Errors will be echoed, and None returned if no Player
 > is found.
 > searchdata - search criterion, the Player's key or dbref to search for
 > return_puppet  - will try to return the object the player controls
  instead of the Player object itself. If no
  puppeted object exists (since Player is OOC), None will
  be returned.
 > nofound_string - optional custom string for not-found error message.
 > multimatch_string - optional custom string for multimatch error header.
 > Extra keywords are ignored, but are allowed in call in order to make
  API more consistent with objects.models.TypedObject.search.

### DefaultGuest.swap_typeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L454)]

```python
swap_typeclass(self, new_typeclass, clean_attributes=False, \
    no_default=True)
```


 > This performs an in-situ swap of the typeclass. This means
 > that in-game, this object will suddenly be something else.
 > Player will not be affected. To 'move' a player to a different
 > object entirely (while retaining this object's type), use
 > self.player.swap_object().

 > Note that this might be an error prone operation if the
 > old/new typeclass was heavily customized - your code
 > might expect one and not the other, so be careful to
 > bug test your code if using this feature! Often its easiest
 > to create a new object and just swap the player over to
 > that one instead.

 > Arguments:
 > new_typeclass (path/classobj) - type to switch to
 > clean_attributes (bool/list) - will delete all attributes
  stored on this object (but not any
  of the database fields such as name or
  location). You can't get attributes back,
  but this is often the safest bet to make
  sure nothing in the new typeclass clashes
  with the old one. If you supply a list,
  only those named attributes will be cleared.
 > no_default - if this is active, the swapper will not allow for
  swapping to a default typeclass in case the given
  one fails for some reason. Instead the old one
  will be preserved.
#### Returns:
  boolean True/False depending on if the swap worked or not.

### DefaultGuest.unpuppet_all
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L265)]

```python
unpuppet_all(self)
```


 > Disconnect all puppets. This is called by server
 > before a reset/shutdown.

### DefaultGuest.unpuppet_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L234)]

```python
unpuppet_object(self, sessid)
```


 > Disengage control over an object

#### Args:
 - **sessid** (int):  the session id to disengage

#### Raises:
RuntimeError with message about error.



-------------------

## DefaultPlayer
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L40)]


 > This is the base Typeclass for all Players. Players represent
 > the person playing the game and tracks account info, password
 > etc. They are OOC entities without presence in-game. A Player
 > can connect to a Character Object in order to "enter" the
 > game.

 > Player Typeclass API:

 > * Available properties (only available on initiated typeclass objects)

key (string) - name of player
name (string)- wrapper for user.username
aliases (list of strings) - aliases to the object. Will be saved to
  database as AliasDB entries but returned as strings.
dbref (int, read-only) - unique #id-number. Also "id" can be used.
date_created (string) - time stamp of object creation
permissions (list of strings) - list of permission strings

user (User, read-only) - django User authorization object
obj (Object) - game object controlled by player. 'character' can also
  be used.
sessions (list of Sessions) - sessions connected to this player
is_superuser (bool, read-only) - if the connected user is a superuser

 > * Handlers

locks - lock-handler: use locks.add() to add new lock strings
db - attribute-handler: store/retrieve database attributes on this
  self.db.myattr=val, val=self.db.myattr
ndb - non-persistent attribute handler: same as db but does not
  create a database entry when storing data
scripts - script-handler. Add new scripts to object with scripts.add()
cmdset - cmdset-handler. Use cmdset.add() to add new cmdsets to object
nicks - nick-handler. New nicks with nicks.add().

 > * Helper methods

msg(outgoing_string, from_obj=None, **kwargs)
#swap_character(new_character, delete_old_character=False)
execute_cmd(raw_string)
search(ostring, global_search=False, attribute_name=None,
  use_nicks=False, location=None,
  ignore_errors=False, player=False)
is_typeclass(typeclass, exact=False)
swap_typeclass(new_typeclass, clean_attributes=False, no_default=True)
access(accessing_obj, access_type='read', default=False)
check_permstring(permstring)

 > * Hook methods

basetype_setup()
at_player_creation()

- note that the following hooks are also found on Objects and are
  usually handled on the character level:

at_init()
at_access()
at_cmdset_get(**kwargs)
at_first_login()
at_post_login(sessid=None)
at_disconnect()
at_message_receive()
at_message_send()
at_server_reload()
at_server_shutdown()




#### DefaultPlayer.character
 
 > This is a legacy convenience link for users of
 > MULTISESSION_MODE 0 or 1. It will return
 > only the first puppet. For mode 2, this returns
 > a list of all characters.

#### DefaultPlayer.characters
 


#### DefaultPlayer.cmdset_storage
 
 > Getter. Allows for value = self.name. Returns a list of cmdset_storage.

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
 
 > This is a legacy convenience link for users of
 > MULTISESSION_MODE 0 or 1. It will return
 > only the first puppet. For mode 2, this returns
 > a list of all characters.

#### DefaultPlayer.sessions
 
 > Return all sessions connected to this player

#### DefaultPlayer.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.

#### DefaultPlayer.uid
 
 > Getter. Retrieves the user id


### DefaultPlayer.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L188)]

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
  1. Attempt to load typeclass stored in db_typeclass_path
  1. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  1. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  1. If everything else fails, use the database model.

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

### DefaultPlayer.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L490)]

```python
access(self, accessing_obj, access_type="read", default=False, **kwargs)
```


 > Determines if another object has permission to access this object
 > in whatever way.

  accessing_obj (Object)- object trying to access this one
  access_type (string) - type of access sought
  default (bool) - what to return if no lock of access_type was found
  **kwargs - passed to the at_access hook along with the result.

### DefaultPlayer.at_access
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L584)]

```python
at_access(self, result, accessing_obj, access_type, **kwargs)
```


 > This is called with the result of an access call, along with
 > any kwargs used for that call. The return of this method does
 > not affect the result of the lock check. It can be used e.g. to
 > customize error messages in a central location or other effects
 > based on the access result.

### DefaultPlayer.at_cmdset_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L594)]

```python
at_cmdset_get(self, **kwargs)
```


 > Called just before cmdsets on this player are requested by the
 > command handler. If changes need to be done on the fly to the
 > cmdset before passing them on to the cmdhandler, this is the
 > place to do it.  This is called also if the player currently
 > have no cmdsets.  kwargs are usually not used unless the
 > cmdset is generated dynamically.

### DefaultPlayer.at_disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L653)]

```python
at_disconnect(self, reason=None)
```


 > Called just before user is disconnected.

### DefaultPlayer.at_first_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L605)]

```python
at_first_login(self)
```


 > Called the very first time this player logs into the game.

### DefaultPlayer.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L562)]

```python
at_first_save(self)
```


 > This is a generic hook called by Evennia when this object is
 > saved to the database the very first time.  You generally
 > don't override this method but the hooks called by it.

### DefaultPlayer.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L543)]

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

### DefaultPlayer.at_message_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L670)]

```python
at_message_receive(self, message, from_obj=None)
```


 > Called when any text is emitted to this
 > object. If it returns False, no text
 > will be sent automatically.

### DefaultPlayer.at_message_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L678)]

```python
at_message_send(self, message, to_object)
```


 > Called whenever this object tries to send text
 > to another object. Only called if the object supplied
 > itself as a sender in the msg() call.

### DefaultPlayer.at_player_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L531)]

```python
at_player_creation(self)
```


 > This is called once, the very first time
 > the player is created (i.e. first time they
 > register with the game). It's a good place
 > to store attributes all players should have,
 > like configuration values etc.

### DefaultPlayer.at_post_disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L660)]

```python
at_post_disconnect(self)
```


 > This is called after disconnection is complete. No messages
 > can be relayed to the player from here. After this call, the
 > player should not be accessed any more, making this a good
 > spot for deleting it (in the case of a guest player account,
 > for example).

### DefaultPlayer.at_post_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L634)]

```python
at_post_login(self, sessid=None)
```


 > Called at the end of the login process, just before letting
 > the player loose. This is called before an eventual Character's
 > at_post_login hook.

### DefaultPlayer.at_pre_login
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L611)]

```python
at_pre_login(self)
```


 > Called every time the user logs in, just before the actual
 > login-state is set.

### DefaultPlayer.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L686)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DefaultPlayer.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L694)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DefaultPlayer.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L517)]

```python
basetype_setup(self)
```


 > This sets up the basic properties for a player.
 > Overload this with at_player_creation rather than
 > changing this method.

### DefaultPlayer.check_permstring
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L504)]

```python
check_permstring(self, permstring)
```


 > This explicitly checks the given string against this object's
 > 'permissions' property without involving any locks.

 > permstring (string) - permission string that need to match a permission
  on the object. (example: 'Builders')
 > Note that this method does -not- call the at_access hook.

### DefaultPlayer.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L315)]

```python
delete(self, *args, **kwargs)
```


 > Deletes the player permanently.

### DefaultPlayer.disconnect_session_from_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L151)]

```python
disconnect_session_from_player(self, sessid)
```


 > Access method for disconnecting a given session from the player
 > (connection happens automatically in the sessionhandler)

### DefaultPlayer.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L376)]

```python
execute_cmd(self, raw_string, sessid=None, **kwargs)
```


 > Do something as this player. This method is never called normally,
 > but only when the player object itself is supposed to execute the
 > command. It takes player nicks into account, but not nicks of
 > eventual puppets.

 > raw_string - raw command input coming from the command line.
 > sessid - the optional session id to be responsible for the command-send
 > **kwargs - other keyword arguments will be added to the found command
  object instace as variables before it executes. This is
  unused by default Evennia but may be used to set flags and
  change operating paramaters for commands at run-time.

### DefaultPlayer.get_all_puppets
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L289)]

```python
get_all_puppets(self, return_dbobj=False)
```


 > Get all currently puppeted objects as a list

### DefaultPlayer.get_all_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L143)]

```python
get_all_sessions(self)
```


 > Return all sessions connected to this player

### DefaultPlayer.get_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L273)]

```python
get_puppet(self, sessid, return_dbobj=False)
```


 > Get an object puppeted by this session through this player. This is
 > the main method for retrieving the puppeted object from the
 > player's end.

 > sessid - return character connected to this sessid,

### DefaultPlayer.get_session
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L133)]

```python
get_session(self, sessid)
```


 > Return session with given sessid connected to this player.
 > note that the sessionhandler also accepts sessid as an iterable.

### DefaultPlayer.is_typeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L437)]

```python
is_typeclass(self, typeclass, exact=False)
```


 > Returns true if this object has this type
  OR has a typeclass which is an subclass of
  the given typeclass.

 > typeclass - can be a class object or the
  python path to such an object to match against.

 > exact - returns true only if the object's
  type is exactly this typeclass, ignoring
  parents.

#### Returns: Boolean

### DefaultPlayer.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L336)]

```python
msg(self, text=None, from_obj=None, sessid=None, **kwargs)
```


 > Evennia -> User
 > This is the main route for sending data back to the user from the
 > server.

#### Args:
 - **text** (str, optional):  text data to send
 - **from_obj** (Object or Player, optional):  object sending. If given,
  its at_msg_send() hook will be called.
 - **sessid** (int or list, optional):  session id or ids to receive this
  send. If given, overrules MULTISESSION_MODE.
#### Notes:
All other keywords are passed on to the protocol.

### DefaultPlayer.puppet_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L166)]

```python
puppet_object(self, sessid, obj)
```


 > Use the given session to control (puppet) the given object (usually
 > a Character type).

#### Args:
 - **sessid** (int):  session id of session to connect
 - **obj** (Object):  the object to start puppeting

#### Raises:
RuntimeError with message if puppeting is not possible

 > returns True if successful, False otherwise

### DefaultPlayer.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L405)]

```python
search(self, searchdata, return_puppet=False, nofound_string=None, \
    multimatch_string=None, **kwargs)
```


 > This is similar to the ObjectDB search method but will search for
 > Players only. Errors will be echoed, and None returned if no Player
 > is found.
 > searchdata - search criterion, the Player's key or dbref to search for
 > return_puppet  - will try to return the object the player controls
  instead of the Player object itself. If no
  puppeted object exists (since Player is OOC), None will
  be returned.
 > nofound_string - optional custom string for not-found error message.
 > multimatch_string - optional custom string for multimatch error header.
 > Extra keywords are ignored, but are allowed in call in order to make
  API more consistent with objects.models.TypedObject.search.

### DefaultPlayer.swap_typeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L454)]

```python
swap_typeclass(self, new_typeclass, clean_attributes=False, \
    no_default=True)
```


 > This performs an in-situ swap of the typeclass. This means
 > that in-game, this object will suddenly be something else.
 > Player will not be affected. To 'move' a player to a different
 > object entirely (while retaining this object's type), use
 > self.player.swap_object().

 > Note that this might be an error prone operation if the
 > old/new typeclass was heavily customized - your code
 > might expect one and not the other, so be careful to
 > bug test your code if using this feature! Often its easiest
 > to create a new object and just swap the player over to
 > that one instead.

 > Arguments:
 > new_typeclass (path/classobj) - type to switch to
 > clean_attributes (bool/list) - will delete all attributes
  stored on this object (but not any
  of the database fields such as name or
  location). You can't get attributes back,
  but this is often the safest bet to make
  sure nothing in the new typeclass clashes
  with the old one. If you supply a list,
  only those named attributes will be cleared.
 > no_default - if this is active, the swapper will not allow for
  swapping to a default typeclass in case the given
  one fails for some reason. Instead the old one
  will be preserved.
#### Returns:
  boolean True/False depending on if the swap worked or not.

### DefaultPlayer.unpuppet_all
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L265)]

```python
unpuppet_all(self)
```


 > Disconnect all puppets. This is called by server
 > before a reset/shutdown.

### DefaultPlayer.unpuppet_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/players.py#L234)]

```python
unpuppet_object(self, sessid)
```


 > Disengage control over an object

#### Args:
 - **sessid** (int):  the session id to disengage

#### Raises:
RuntimeError with message about error.





