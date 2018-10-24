
**Source:** [evennia/objects/objects.py#L0](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L0) | **[^up](evennia.objects)**

-------------------

This module defines the basic `DefaultObject` and its children
`DefaultCharacter`, `DefaultAccount`, `DefaultRoom` and `DefaultExit`.
These are the (default) starting points for all in-game visible
entities.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict (_builtin_)
  - defaultdict
- object (_builtin_)
  - newobject
    - [CmdSetHandler](evennia.commands.cmdsethandler#cmdsethandler)
    - _**[ObjectSessionHandler](evennia.objects.objects#objectsessionhandler)**_
    - [ScriptHandler](evennia.scripts.scripthandler#scripthandler)
    - [lazy_property](evennia.utils.utils#lazy_property)
- [Command](evennia.commands.command#command)
  - _**[ExitCommand](evennia.objects.objects#exitcommand)**_
- [ObjectDBManager](evennia.objects.manager#objectdbmanager)
  - [ObjectManager](evennia.objects.manager#objectmanager)
- [AttributeHandler](evennia.typeclasses.attributes#attributehandler)
  - [NickHandler](evennia.typeclasses.attributes#nickhandler)
- [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
  - [ObjectManager](evennia.objects.manager#objectmanager)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ObjectDB](evennia.objects.models#objectdb)
    - _**[DefaultObject](evennia.objects.objects#defaultobject)**_
      - _**[DefaultCharacter](evennia.objects.objects#defaultcharacter)**_
      - _**[DefaultExit](evennia.objects.objects#defaultexit)**_
      - _**[DefaultRoom](evennia.objects.objects#defaultroom)**_
- [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
  - [TypeclassBase](evennia.typeclasses.models#typeclassbase)

-------------------

*No functions found.*

-------------------

## DefaultCharacter
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1889)]


 > This implements an Object puppeted by a Session - that is,
 > a character avatar controlled by an account.


#### DefaultCharacter.account
 
 > A wrapper for getting database field `db_account`.

#### DefaultCharacter.cmdset_storage
 
 > getter

#### DefaultCharacter.connection_time
 
 > Returns the maximum connection time of all connected sessions
 > in seconds. Returns nothing if there are no sessions.

#### DefaultCharacter.contents
 
 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### DefaultCharacter.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### DefaultCharacter.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultCharacter.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### DefaultCharacter.dbref
 
 > Returns the object's dbref on the form #NN.

#### DefaultCharacter.destination
 
 > A wrapper for getting database field `db_destination`.

#### DefaultCharacter.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### DefaultCharacter.has_account
 
 > Convenience property for checking if an active account is
 > currently connected to this object.

#### DefaultCharacter.home
 
 > A wrapper for getting database field `db_home`.

#### DefaultCharacter.idle_time
 
 > Returns the idle time of the least idle session in seconds. If
 > no sessions are connected it returns nothing.

#### DefaultCharacter.is_connected
 


#### DefaultCharacter.is_superuser
 
 > Check if user has an account, and if so, if it is a superuser.

#### DefaultCharacter.key
 


#### DefaultCharacter.location
 
 > Get location

#### DefaultCharacter.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### DefaultCharacter.name
 


#### DefaultCharacter.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### DefaultCharacter.pk
 


#### DefaultCharacter.sessid
 
 > A wrapper for getting database field `db_sessid`.

#### DefaultCharacter.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### DefaultCharacter.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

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




#### DefaultCharacter.cmdset
 *Handler*
#### DefaultCharacter.nicks
 *Handler*
#### DefaultCharacter.scripts
 *Handler*
#### DefaultCharacter.sessions
 *Handler*

### DefaultCharacter.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1007)]

```python
access(self, accessing_obj, access_type="read", default=False, \
    no_superuser_bypass=False, **kwargs)
```


 > Determines if another object has permission to access this object
 > in whatever way.

#### Args:
 - **accessing_obj** (Object):  Object trying to access this one.
 - **access_type** (str, optional):  Type of access sought.
 - **default** (bool, optional):  What to return if no lock of access_type was found.
 - **no_superuser_bypass** (bool, optional):  If `True`, don't skip
  lock check for superuser (be careful with this one).

#### Kwargs:
Passed on to the at_access hook along with the result of the access check.

### DefaultCharacter.announce_move_from
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1299)]

```python
announce_move_from(self, destination, msg=None, mapping=None, **kwargs)
```


 > Called if the move is to be announced. This is
 > called while we are still standing in the old
 > location.

#### Args:
 - **destination** (Object):  The place we are going to.
 - **msg** (str, optional):  a replacement message.
 - **mapping** (dict, optional):  additional mapping objects.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

 > You can override this method and call its parent with a
 > message to simply change the default message.  In the string,
 > you can use the following as mappings (between braces):
 - **object**:  the object which is moving.
 - **exit**:  the exit from which the object is moving (if found).
 - **origin**:  the location of the object before the move.
 - **destination**:  the location of the object after moving.

### DefaultCharacter.announce_move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1342)]

```python
announce_move_to(self, source_location, msg=None, mapping=None, **kwargs)
```


 > Called after the move if the move was not quiet. At this point
 > we are standing in the new location.

#### Args:
 - **source_location** (Object):  The place we came from
 - **msg** (str, optional):  the replacement message if location.
 - **mapping** (dict, optional):  additional mapping objects.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
You can override this method and call its parent with a
message to simply change the default message.  In the string,
you can use the following as mappings (between braces):
 - **object**:  the object which is moving.
 - **exit**:  the exit from which the object is moving (if found).
 - **origin**:  the location of the object before the move.
 - **destination**:  the location of the object after moving.

### DefaultCharacter.at_access
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1256)]

```python
at_access(self, result, accessing_obj, access_type, **kwargs)
```


 > This is called with the result of an access call, along with
 > any kwargs used for that call. The return of this method does
 > not affect the result of the lock check. It can be used e.g. to
 > customize error messages in a central location or other effects
 > based on the access result.

#### Args:
 - **result** (bool):  The outcome of the access call.
 - **accessing_obj** (Object or Account):  The entity trying to gain access.
 - **access_type** (str):  The type of access that was requested.

#### Kwargs:
Not used by default, added for possible expandability in a
game.

### DefaultCharacter.at_after_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1989)]

```python
at_after_move(self, source_location, **kwargs)
```


 > We make sure to look around after a move.

### DefaultCharacter.at_after_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1458)]

```python
at_after_traverse(self, traversing_object, source_location, **kwargs)
```


 > Called just after an object successfully used this object to
 > traverse to another object (i.e. this object is a type of
 > Exit)

#### Args:
 - **traversing_object** (Object):  The object traversing us.
 - **source_location** (Object):  Where `traversing_object` came from.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
The target location should normally be available as `self.destination`.

### DefaultCharacter.at_before_drop
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1711)]

```python
at_before_drop(self, dropper, **kwargs)
```


 > Called by the default `drop` command before this object has been
 > dropped.

#### Args:
 - **dropper** (Object):  The object which will drop this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shoulddrop** (bool):  If the object should be dropped or not.

#### Notes:
If this method returns False/None, the dropping is cancelled
before it is even started.

### DefaultCharacter.at_before_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1636)]

```python
at_before_get(self, getter, **kwargs)
```


 > Called by the default `get` command before this object has been
 > picked up.

#### Args:
 - **getter** (Object):  The object about to get this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shouldget** (bool):  If the object should be gotten or not.

#### Notes:
If this method returns False/None, the getting is cancelled
before it is even started.

### DefaultCharacter.at_before_give
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1672)]

```python
at_before_give(self, giver, getter, **kwargs)
```


 > Called by the default `give` command before this object has been
 > given.

#### Args:
 - **giver** (Object):  The object about to give this object.
 - **getter** (Object):  The object about to get this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shouldgive** (bool):  If the object should be given or not.

#### Notes:
If this method returns False/None, the giving is cancelled
before it is even started.

### DefaultCharacter.at_before_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1278)]

```python
at_before_move(self, destination, **kwargs)
```


 > Called just before starting to move this object to
 > destination.

#### Args:
 - **destination** (Object):  The object we are moving to
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shouldmove** (bool):  If we should move or not.

#### Notes:
If this method returns False/None, the move is cancelled
before it is even started.

### DefaultCharacter.at_before_say
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1748)]

```python
at_before_say(self, message, **kwargs)
```


 > Before the object says something.

 > This hook is by default used by the 'say' and 'whisper'
 > commands as used by this command it is called before the text
 > is said/whispered and can be used to customize the outgoing
 > text from the object. Returning `None` aborts the command.

#### Args:
 - **message** (str):  The suggested say/whisper text spoken by self.
#### Kwargs:
 - **whisper** (bool):  If True, this is a whisper rather than
  a say. This is sent by the whisper command by default.
  Other verbal commands could use this hook in similar
  ways.
 - **receivers** (Object or iterable):  If set, this is the target or targets for the say/whisper.

#### Returns:
 - **message** (str):  The (possibly modified) text to be spoken.

### DefaultCharacter.at_cmdset_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1160)]

```python
at_cmdset_get(self, **kwargs)
```


 > Called just before cmdsets on this object are requested by the
 > command handler. If changes need to be done on the fly to the
 > cmdset before passing them on to the cmdhandler, this is the
 > place to do it. This is called also if the object currently
 > have no cmdsets.

#### Kwargs:
 - **caller** (Session, Object or Account):  The caller requesting
  this cmdset.

### DefaultCharacter.at_desc
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1624)]

```python
at_desc(self, looker=None, **kwargs)
```


 > This is called whenever someone looks at this object.

#### Args:
 - **looker** (Object, optional):  The object requesting the description.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultCharacter.at_drop
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1731)]

```python
at_drop(self, dropper, **kwargs)
```


 > Called by the default `drop` command when this object has been
 > dropped.

#### Args:
 - **dropper** (Object):  The object which just dropped this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
This hook cannot stop the drop from happening. Use
permissions or the at_before_drop() hook for that.

### DefaultCharacter.at_failed_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1475)]

```python
at_failed_traverse(self, traversing_object, **kwargs)
```


 > This is called if an object fails to traverse this object for
 > some reason.

#### Args:
 - **traversing_object** (Object):  The object that failed traversing us.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
Using the default exits, this hook will not be called if an
Attribute `err_traverse` is defined - this will in that case be
read for an error string instead.

### DefaultCharacter.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1032)]

```python
at_first_save(self)
```


 > This is called by the typeclass system whenever an instance of
 > this class is saved for the first time. It is a generic hook
 > for calling the startup hooks for the various game entities.
 > When overloading you generally don't overload this but
 > overload the hooks called by this method.

### DefaultCharacter.at_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1655)]

```python
at_get(self, getter, **kwargs)
```


 > Called by the default `get` command when this object has been
 > picked up.

#### Args:
 - **getter** (Object):  The object getting this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
This hook cannot stop the pickup from happening. Use
permissions or the at_before_get() hook for that.

### DefaultCharacter.at_give
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1693)]

```python
at_give(self, giver, getter, **kwargs)
```


 > Called by the default `give` command when this object has been
 > given.

#### Args:
 - **giver** (Object):  The object giving this object.
 - **getter** (Object):  The object getting this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
This hook cannot stop the give from happening. Use
permissions or the at_before_give() hook for that.

### DefaultCharacter.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1149)]

```python
at_init(self)
```


 > This is always called whenever this object is initiated --
 > that is, whenever it its typeclass is cached from memory. This
 > happens on-demand first time the object is used or activated
 > in some way after being created but also after each server
 > restart or reload.

### DefaultCharacter.at_look
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1592)]

```python
at_look(self, target, **kwargs)
```


 > Called when this object performs a look. It allows to
 > customize just what this means. It will not itself
 > send any data.

#### Args:
 - **target** (Object):  The target being looked at. This is
  commonly an object or the current location. It will
  be checked for the "view" type access.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **lookstring** (str):  A ready-processed look string
  potentially ready to return to the looker.

### DefaultCharacter.at_msg_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1493)]

```python
at_msg_receive(self, text=None, from_obj=None, **kwargs)
```


 > This hook is called whenever someone sends a message to this
 > object using the `msg` method.

 > Note that from_obj may be None if the sender did not include
 > itself as an argument to the obj.msg() call - so you have to
 > check for this. .

 > Consider this a pre-processing method before msg is passed on
 > to the user session. If this method returns False, the msg
 > will not be passed on.

#### Args:
 - **text** (str, optional):  The message received.
 - **from_obj** (any, optional):  The object sending the message.

#### Kwargs:
This includes any keywords sent to the `msg` method.

#### Returns:
 - **receive** (bool):  If this message should be received.

#### Notes:
If this method returns False, the `msg` operation
will abort without sending the message.

### DefaultCharacter.at_msg_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1523)]

```python
at_msg_send(self, text=None, to_obj=None, **kwargs)
```


 > This is a hook that is called when *this* object sends a
 > message to another object with `obj.msg(text, to_obj=obj)`.

#### Args:
 - **text** (str, optional):  Text to send.
 - **to_obj** (any, optional):  The object to send to.

#### Kwargs:
Keywords passed from msg()

#### Notes:
Since this method is executed by `from_obj`, if no `from_obj`
was passed to `DefaultCharacter.msg` this hook will never
get called.

### DefaultCharacter.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1132)]

```python
at_object_creation(self)
```


 > Called once, when this object is first created. This is the
 > normal hook to overload for most object types.

### DefaultCharacter.at_object_delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1140)]

```python
at_object_delete(self)
```


 > Called just before the database object is permanently
 > delete()d from the database. If this method returns False,
 > deletion is aborted.

### DefaultCharacter.at_object_leave
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1412)]

```python
at_object_leave(self, moved_obj, target_location, **kwargs)
```


 > Called just before an object leaves from inside this object

#### Args:
 - **moved_obj** (Object):  The object leaving
 - **target_location** (Object):  Where `moved_obj` is going.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultCharacter.at_object_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1425)]

```python
at_object_receive(self, moved_obj, source_location, **kwargs)
```


 > Called after an object has been moved into this object.

#### Args:
 - **moved_obj** (Object):  The object moved into this one
 - **source_location** (Object):  Where `moved_object` came from.
  Note that this could be `None`.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultCharacter.at_post_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2013)]

```python
at_post_puppet(self, **kwargs)
```


 > Called just after puppeting has been completed and all
 > Account<->Object links have been established.

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).
#### Note:
  You can use `self.account` and `self.sessions.get()` to get
  account and sessions at this point; the last entry in the
  list from `self.sessions.get()` is the latest Session
  puppeting this Object.

### DefaultCharacter.at_post_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2035)]

```python
at_post_unpuppet(self, account, session=None, **kwargs)
```


 > We stove away the character when the account goes ooc/logs off,
 > otherwise the character object will remain in the room also
 > after the account logged off ("headless", so to say).

#### Args:
 - **account** (Account):  The account object that just disconnected
  from this object.
 - **session** (Session):  Session controlling the connection that
  just disconnected.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultCharacter.at_pre_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1997)]

```python
at_pre_puppet(self, account, session=None, **kwargs)
```


 > Return the character from storage in None location in `at_post_unpuppet`.
#### Args:
 - **account** (Account):  This is the connecting account.
 - **session** (Session):  Session controlling the connection.

### DefaultCharacter.at_pre_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1206)]

```python
at_pre_unpuppet(self, **kwargs)
```


 > Called just before beginning to un-connect a puppeting from
 > this Account.

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).
#### Note:
  You can use `self.account` and `self.sessions.get()` to get
  account and sessions at this point; the last entry in the
  list from `self.sessions.get()` is the latest Session
  puppeting this Object.

### DefaultCharacter.at_say
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1772)]

```python
at_say(self, message, msg_self=None, msg_location=None, receivers=None, \
    msg_receivers=None, **kwargs)
```


 > Display the actual say (or whisper) of self.

 > This hook should display the actual say/whisper of the object in its
 > location.  It should both alert the object (self) and its
 > location that some text is spoken.  The overriding of messages or
 > `mapping` allows for simple customization of the hook without
 > re-writing it completely.

#### Args:
 - **message** (str):  The message to convey.
 - **msg_self** (bool or str, optional):  If boolean True, echo `message` to self. If a string,
  return that message. If False or unset, don't echo to self.
 - **msg_location** (str, optional):  The message to echo to self's location.
 - **receivers** (Object or iterable, optional):  An eventual receiver or receivers of the message
  (by default only used by whispers).
 - **msg_receivers** (str):  Specific message to pass to the receiver(s). This will parsed
  with the {receiver} placeholder replaced with the given receiver.
#### Kwargs:
 - **whisper** (bool):  If this is a whisper rather than a say. Kwargs
  can be used by other verbal commands in a similar way.
 - **mapping** (dict):  Pass an additional mapping to the message.

#### Notes:


Messages can contain {} markers. These are substituted against the values
passed in the `mapping` argument.

  msg_self = 'You say: "{speech}"'
  msg_location = '{object} says: "{speech}"'
  msg_receivers = '{object} whispers: "{speech}"'

Supported markers by default:
  {self}: text to self-reference with (default 'You')
  {speech}: the text spoken/whispered by self.
  {object}: the object speaking.
  {receiver}: replaced with a single receiver only for strings meant for a specific
  receiver (otherwise 'None').
  {all_receivers}: comma-separated list of all receivers,
  if more than one, otherwise same as receiver
  {location}: the location where object is.

### DefaultCharacter.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1239)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DefaultCharacter.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1248)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DefaultCharacter.at_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1439)]

```python
at_traverse(self, traversing_object, target_location, **kwargs)
```


 > This hook is responsible for handling the actual traversal,
 > normally by calling
 > `traversing_object.move_to(target_location)`. It is normally
 > only implemented by Exit objects. If it returns False (usually
 > because `move_to` returned False), `at_after_traverse` below
 > should not be called and instead `at_failed_traverse` should be
 > called.

#### Args:
 - **traversing_object** (Object):  Object traversing us.
 - **target_location** (Object):  Where target is going.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultCharacter.basetype_posthook_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1120)]

```python
basetype_posthook_setup(self)
```


 > Called once, after basetype_setup and at_object_creation. This
 > should generally not be overloaded unless you are redefining
 > how a room/exit/object works. It allows for basetype-like
 > setup after the object is created. An example of this is
 > EXITs, who need to know keys, aliases, locks etc to set up
 > their exit-cmdsets.

### DefaultCharacter.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1973)]

```python
basetype_setup(self)
```


 > Setup character-specific security.

 > You should normally not need to overload this, but if you do,
 > make sure to reproduce at least the two last commands in this
 > method (unless you want to fundamentally change how a
 > Character object works).

### DefaultCharacter.clear_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L823)]

```python
clear_contents(self)
```


 > Moves all objects (accounts/things) to their home location or
 > to default home.

### DefaultCharacter.clear_exits
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L813)]

```python
clear_exits(self)
```


 > Destroys all of the exits and any exits pointing to this
 > object as a destination.

### DefaultCharacter.contents_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L245)]

```python
contents_get(self, exclude=None)
```


 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

#### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

#### Returns:
 - **contents** (list):  List of contents of this Object.

#### Notes:
Also available as the `contents` property.

### DefaultCharacter.copy
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L928)]

```python
copy(self, new_key=None)
```


 > Makes an identical copy of this object, identical except for a
 > new dbref in the database. If you want to customize the copy
 > by changing some settings, use ObjectDB.object.copy_object()
 > directly.

#### Args:
 - **new_key** (string):  New key/name of copied object. If new_key is not
  specified, the copy will be named <old_key>_copy by default.
#### Returns:
 - **copy** (Object):  A copy of this object.

### DefaultCharacter.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1899)]

```python
create(cls, key, account, **kwargs)
```


 > Creates a basic Character with default parameters, unless otherwise
 > specified or extended.

 > Provides a friendlier interface to the utils.create_character() function.

#### Args:
 - **key** (str):  Name of the new Character.
 - **account** (obj):  Account to associate this Character with. Required as
  an argument, but one can fake it out by supplying None-- it will
  change the default lockset and skip creator attribution.

#### Kwargs:
 - **description** (str):  Brief description for this object.
 - **ip** (str):  IP address of creator (for object auditing).

#### Returns:
 - **character** (Object):  A newly created Character of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.

### DefaultCharacter.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L956)]

```python
delete(self)
```


 > Deletes this object.  Before deletion, this method makes sure
 > to move all contained objects to their respective home
 > locations, as well as clean up all exits to/from the object.

#### Returns:
 - **noerror** (bool):  Returns whether or not the delete completed
  successfully or not.

### DefaultCharacter.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L500)]

```python
execute_cmd(self, raw_string, session=None, **kwargs)
```


 > Do something as this object. This is never called normally,
 > it's only used when wanting specifically to let an object be
 > the caller of a command. It makes use of nicks of eventual
 > connected accounts as well.

#### Args:
 - **raw_string** (string):  Raw command input
 - **session** (Session, optional):  Session to
  return results to

#### Kwargs:
Other keyword arguments will be added to the found command
object instace as variables before it executes.  This is
unused by default Evennia but may be used to set flags and
change operating paramaters for commands at run-time.

#### Returns:
 - **defer** (Deferred):  This is an asynchronous Twisted object that
  will not fire until the command has actually finished
  executing. To overload this one needs to attach
  callback functions to it, with addCallback(function).
  This function will be called with an eventual return
  value from the command execution. This return is not
  used at all by Evennia by default, but might be useful
  for coders intending to implement some sort of nested
  command structure.

### DefaultCharacter.for_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L595)]

```python
for_contents(self, func, exclude=None, **kwargs)
```


 > Runs a function on every object contained within this one.

#### Args:
 - **func** (callable):  Function to call. This must have the
  formal call sign func(obj, **kwargs), where obj is the
  object currently being processed and `**kwargs` are
  passed on from the call to `for_contents`.
 - **exclude** (list, optional):  A list of object not to call the
  function on.

#### Kwargs:
Keyword arguments will be passed to the function for all objects.

### DefaultCharacter.get_display_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L277)]

```python
get_display_name(self, looker, **kwargs)
```


 > Displays the name of the object in a viewer-aware manner.

#### Args:
 - **looker** (TypedObject):  The object or account that is looking
  at/getting inforamtion for this object.

#### Returns:
 - **name** (str):  A string containing the name of the object,
  including the DBREF if this user is privileged to control
  said object.

#### Notes:
This function could be extended to change how object names
appear to users in character, but be wary. This function
does not change an object's keys or aliases when
searching, and is expected to produce something useful for
builders.

### DefaultCharacter.get_numbered_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L302)]

```python
get_numbered_name(self, count, looker, **kwargs)
```


 > Return the numbered (singular, plural) forms of this object's key. This is by default called
 > by return_appearance and is used for grouping multiple same-named of this object. Note that
 > this will be called on *every* member of a group even though the plural name will be only
 > shown once. Also the singular display version, such as 'an apple', 'a tree' is determined
 > from this method.

#### Args:
 - **count** (int):  Number of objects of this type
 - **looker** (Object):  Onlooker. Not used by default.
#### Kwargs:
 - **key** (str):  Optional key to pluralize, if given, use this instead of the object's key.
#### Returns:
 - **singular** (str):  The singular form to display.
 - **plural** (str):  The determined plural form of the key, including the count.

### DefaultCharacter.move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L683)]

```python
move_to(self, destination, quiet=False, emit_to_obj=None, \
    use_destination=True, to_none=False, move_hooks=True, **kwargs)
```


 > Moves this object to a new location.

#### Args:
 - **destination** (Object):  Reference to the object to move to. This
  can also be an exit object, in which case the
  destination property is used as destination.
 - **quiet** (bool):  If true, turn off the calling of the emit hooks
  (announce_move_to/from etc)
 - **emit_to_obj** (Object):  object to receive error messages
 - **use_destination** (bool):  Default is for objects to use the "destination"
  property of destinations as the target to move to. Turning off this
  keyword allows objects to move "inside" exit objects.
 - **to_none** (bool):  Allow destination to be None. Note that no hooks are run when
  moving to a None location. If you want to run hooks, run them manually
  (and make sure they can manage None locations).
 - **move_hooks** (bool):  If False, turn off the calling of move-related hooks
  (at_before/after_move etc) with quiet=True, this is as quiet a move
  as can be done.

#### Kwargs:
Passed on to announce_move_to and announce_move_from hooks.

#### Returns:
 - **result** (bool):  True/False depending on if there were problems with the move.
  This method may also return various error messages to the
  `emit_to_obj`.

#### Notes:
No access checks are done in this method, these should be handled before
calling `move_to`.

The `DefaultObject` hooks called (if `move_hooks=True`) are, in order:

  1. `self.at_before_move(destination)` (if this returns False, move is aborted)
  2. `source_location.at_object_leave(self, destination)`
  3. `self.announce_move_from(destination)`
  4. (move happens here)
  5. `self.announce_move_to(source_location)`
  6. `destination.at_object_receive(self, source_location)`
  7. `self.at_after_move(source_location)`

### DefaultCharacter.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L536)]

```python
msg(self, text=None, from_obj=None, session=None, options=None, **kwargs)
```


 > Emits something to a session attached to the object.

#### Args:
 - **text** (str or tuple, optional):  The message to send. This
  is treated internally like any send-command, so its
  value can be a tuple if sending multiple arguments to
  the `text` oob command.
 - **from_obj** (obj or list, optional):  object that is sending. If
  given, at_msg_send will be called. This value will be
  passed on to the protocol. If iterable, will execute hook
  on all entities in it.
 - **session** (Session or list, optional):  Session or list of
  Sessions to relay data to, if any. If set, will force send
  to these sessions. If unset, who receives the message
  depends on the MULTISESSION_MODE.
 - **options** (dict, optional):  Message-specific option-value
  pairs. These will be applied at the protocol level.
#### Kwargs:
 - **any** (string or tuples):  All kwarg keys not listed above
  will be treated as send-command names and their arguments
  (which can be a string or a tuple).

#### Notes:
`at_msg_receive` will be called on this Object.
All extra kwargs will be passed on to the protocol.

### DefaultCharacter.msg_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L617)]

```python
msg_contents(self, text=None, exclude=None, from_obj=None, mapping=None, \
    **kwargs)
```


 > Emits a message to all objects inside this object.

#### Args:
 - **text** (str or tuple):  Message to send. If a tuple, this should be
  on the valid OOB outmessage form `(message, {kwargs})`,
  where kwargs are optional data passed to the `text`
  outputfunc.
 - **exclude** (list, optional):  A list of objects not to send to.
 - **from_obj** (Object, optional):  An object designated as the
  "sender" of the message. See `DefaultObject.msg()` for
  more info.
 - **mapping** (dict, optional):  A mapping of formatting keys
  `{"key":<object>, "key2":<object2>,...}. The keys
  must match `{key}` markers in the `text` if this is a string or
  in the internal `message` if `text` is a tuple. These
  formatting statements will be
  replaced by the return of `<object>.get_display_name(looker)`
  for every looker in contents that receives the
  message. This allows for every object to potentially
  get its own customized string.
#### Kwargs:
Keyword arguments will be passed on to `obj.msg()` for all
messaged objects.

#### Notes:
The `mapping` argument is required if `message` contains
{}-style format syntax. The keys of `mapping` should match
named format tokens, and its values will have their
`get_display_name()` function called for  each object in
the room before substitution. If an item in the mapping does
not have `get_display_name()`, its string value will be used.

#### Example:
Say Char is a Character object and Npc is an NPC object:

char.location.msg_contents(
  "{attacker} kicks {defender}",
  mapping=dict(attacker=char, defender=npc), exclude=(char, npc))

This will result in everyone in the room seeing 'Char kicks NPC'
where everyone may potentially see different results for Char and Npc
depending on the results of `char.get_display_name(looker)` and
`npc.get_display_name(looker)` for each particular onlooker

### DefaultCharacter.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1545)]

```python
return_appearance(self, looker, **kwargs)
```


 > This formats a description. It is the hook a 'look' command
 > should call.

#### Args:
 - **looker** (Object):  Object doing the looking.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultCharacter.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L333)]

```python
search(self, searchdata, global_search=False, use_nicks=True, \
    typeclass=None, location=None, attribute_name=None, quiet=False, \
    exact=False, candidates=None, nofound_string=None, \
    multimatch_string=None, use_dbref=None)
```


 > Returns an Object matching a search string/condition

 > Perform a standard object search in the database, handling
 > multiple results and lack thereof gracefully. By default, only
 > objects in the current `location` of `self` or its inventory are searched for.

#### Args:
 - **searchdata** (str or obj):  Primary search criterion. Will be matched
  against `object.key` (with `object.aliases` second) unless
  the keyword attribute_name specifies otherwise.
  **Special strings:**
  - `#<num>`: search by unique dbref. This is always
  a global search.
  - `me,self`: self-reference to this object
  - `<num>-<string>` - can be used to differentiate
  between multiple same-named matches
 - **global_search** (bool):  Search all objects globally. This is overruled
  by `location` keyword.
 - **use_nicks** (bool):  Use nickname-replace (nicktype "object") on `searchdata`.
 - **typeclass** (str or Typeclass, or list of either):  Limit search only
  to `Objects` with this typeclass. May be a list of typeclasses
  for a broader search.
 - **location** (Object or list):  Specify a location or multiple locations
  to search. Note that this is used to query the *contents* of a
  location and will not match for the location itself -
  if you want that, don't set this or use `candidates` to specify
  exactly which objects should be searched.
 - **attribute_name** (str):  Define which property to search. If set, no
  key+alias search will be performed. This can be used
  to search database fields (db_ will be automatically
  prepended), and if that fails, it will try to return
  objects having Attributes with this name and value
  equal to searchdata. A special use is to search for
  "key" here if you want to do a key-search without
  including aliases.
 - **quiet** (bool):  don't display default error messages - this tells the
  search method that the user wants to handle all errors
  themselves. It also changes the return value type, see
  below.
 - **exact** (bool):  if unset (default) - prefers to match to beginning of
  string rather than not matching at all. If set, requires
  exact matching of entire string.
 - **candidates** (list of objects):  this is an optional custom list of objects
  to search (filter) between. It is ignored if `global_search`
  is given. If not set, this list will automatically be defined
  to include the location, the contents of location and the
  caller's contents (inventory).
 - **nofound_string** (str):   optional custom string for not-found error message.
 - **multimatch_string** (str):  optional custom string for multimatch error header.
 - **use_dbref** (bool or None, optional):  if True/False, active/deactivate the use of
  #dbref as valid global search arguments. If None, check against a permission
  ('Builder' by default).

#### Returns:
 - **match** (Object, None or list):  will return an Object/None if `quiet=False`,
  otherwise it will return a list of 0, 1 or more matches.

#### Notes:
To find Accounts, use eg. `evennia.account_search`. If
`quiet=False`, error messages will be handled by
`settings.SEARCH_AT_RESULT` and echoed automatically (on
error, return will be `None`). If `quiet=True`, the error
messaging is assumed to be handled by the caller.

### DefaultCharacter.search_account
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L465)]

```python
search_account(self, searchdata, quiet=False)
```


 > Simple shortcut wrapper to search for accounts, not characters.

#### Args:
 - **searchdata** (str):  Search criterion - the key or dbref of the account
  to search for. If this is "here" or "me", search
  for the account connected to this object.
 - **quiet** (bool):  Returns the results as a list rather than
  echo eventual standard error messages. Default `False`.

#### Returns:
 - **result** (Account, None or list):  Just what is returned depends on
  the `quiet` setting:
  - `quiet=True`: No match or multumatch auto-echoes errors
  to self.msg, then returns `None`. The esults are passed
  through `settings.SEARCH_AT_RESULT` and
  `settings.SEARCH_AT_MULTIMATCH_INPUT`. If there is a
  unique match, this will be returned.
  - `quiet=True`: No automatic error messaging is done, and
  what is returned is always a list with 0, 1 or more
  matching Accounts.



-------------------

## DefaultExit
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2219)]


 > This is the base exit object - it connects a location to another.
 > This is done by the exit assigning a "command" on itself with the
 > same name as the exit object (to do this we need to remember to
 > re-create the command when the object is cached since it must be
 > created dynamically depending on what the exit is called). This
 > command (which has a high priority) will thus allow us to traverse
 > exits simply by giving the exit-object's name on its own.


#### DefaultExit.account
 
 > A wrapper for getting database field `db_account`.

#### DefaultExit.cmdset_storage
 
 > getter

#### DefaultExit.contents
 
 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### DefaultExit.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### DefaultExit.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultExit.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### DefaultExit.dbref
 
 > Returns the object's dbref on the form #NN.

#### DefaultExit.destination
 
 > A wrapper for getting database field `db_destination`.

#### DefaultExit.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### DefaultExit.has_account
 
 > Convenience property for checking if an active account is
 > currently connected to this object.

#### DefaultExit.home
 
 > A wrapper for getting database field `db_home`.

#### DefaultExit.is_connected
 


#### DefaultExit.is_superuser
 
 > Check if user has an account, and if so, if it is a superuser.

#### DefaultExit.key
 


#### DefaultExit.location
 
 > Get location

#### DefaultExit.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### DefaultExit.name
 


#### DefaultExit.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### DefaultExit.pk
 


#### DefaultExit.sessid
 
 > A wrapper for getting database field `db_sessid`.

#### DefaultExit.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### DefaultExit.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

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




#### DefaultExit.cmdset
 *Handler*
#### DefaultExit.nicks
 *Handler*
#### DefaultExit.scripts
 *Handler*
#### DefaultExit.sessions
 *Handler*

### DefaultExit.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1007)]

```python
access(self, accessing_obj, access_type="read", default=False, \
    no_superuser_bypass=False, **kwargs)
```


 > Determines if another object has permission to access this object
 > in whatever way.

#### Args:
 - **accessing_obj** (Object):  Object trying to access this one.
 - **access_type** (str, optional):  Type of access sought.
 - **default** (bool, optional):  What to return if no lock of access_type was found.
 - **no_superuser_bypass** (bool, optional):  If `True`, don't skip
  lock check for superuser (be careful with this one).

#### Kwargs:
Passed on to the at_access hook along with the result of the access check.

### DefaultExit.announce_move_from
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1299)]

```python
announce_move_from(self, destination, msg=None, mapping=None, **kwargs)
```


 > Called if the move is to be announced. This is
 > called while we are still standing in the old
 > location.

#### Args:
 - **destination** (Object):  The place we are going to.
 - **msg** (str, optional):  a replacement message.
 - **mapping** (dict, optional):  additional mapping objects.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

 > You can override this method and call its parent with a
 > message to simply change the default message.  In the string,
 > you can use the following as mappings (between braces):
 - **object**:  the object which is moving.
 - **exit**:  the exit from which the object is moving (if found).
 - **origin**:  the location of the object before the move.
 - **destination**:  the location of the object after moving.

### DefaultExit.announce_move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1342)]

```python
announce_move_to(self, source_location, msg=None, mapping=None, **kwargs)
```


 > Called after the move if the move was not quiet. At this point
 > we are standing in the new location.

#### Args:
 - **source_location** (Object):  The place we came from
 - **msg** (str, optional):  the replacement message if location.
 - **mapping** (dict, optional):  additional mapping objects.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
You can override this method and call its parent with a
message to simply change the default message.  In the string,
you can use the following as mappings (between braces):
 - **object**:  the object which is moving.
 - **exit**:  the exit from which the object is moving (if found).
 - **origin**:  the location of the object before the move.
 - **destination**:  the location of the object after moving.

### DefaultExit.at_access
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1256)]

```python
at_access(self, result, accessing_obj, access_type, **kwargs)
```


 > This is called with the result of an access call, along with
 > any kwargs used for that call. The return of this method does
 > not affect the result of the lock check. It can be used e.g. to
 > customize error messages in a central location or other effects
 > based on the access result.

#### Args:
 - **result** (bool):  The outcome of the access call.
 - **accessing_obj** (Object or Account):  The entity trying to gain access.
 - **access_type** (str):  The type of access that was requested.

#### Kwargs:
Not used by default, added for possible expandability in a
game.

### DefaultExit.at_after_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1398)]

```python
at_after_move(self, source_location, **kwargs)
```


 > Called after move has completed, regardless of quiet mode or
 > not.  Allows changes to the object due to the location it is
 > now in.

#### Args:
 - **source_location** (Object):  Wwhere we came from. This may be `None`.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultExit.at_after_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1458)]

```python
at_after_traverse(self, traversing_object, source_location, **kwargs)
```


 > Called just after an object successfully used this object to
 > traverse to another object (i.e. this object is a type of
 > Exit)

#### Args:
 - **traversing_object** (Object):  The object traversing us.
 - **source_location** (Object):  Where `traversing_object` came from.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
The target location should normally be available as `self.destination`.

### DefaultExit.at_before_drop
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1711)]

```python
at_before_drop(self, dropper, **kwargs)
```


 > Called by the default `drop` command before this object has been
 > dropped.

#### Args:
 - **dropper** (Object):  The object which will drop this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shoulddrop** (bool):  If the object should be dropped or not.

#### Notes:
If this method returns False/None, the dropping is cancelled
before it is even started.

### DefaultExit.at_before_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1636)]

```python
at_before_get(self, getter, **kwargs)
```


 > Called by the default `get` command before this object has been
 > picked up.

#### Args:
 - **getter** (Object):  The object about to get this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shouldget** (bool):  If the object should be gotten or not.

#### Notes:
If this method returns False/None, the getting is cancelled
before it is even started.

### DefaultExit.at_before_give
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1672)]

```python
at_before_give(self, giver, getter, **kwargs)
```


 > Called by the default `give` command before this object has been
 > given.

#### Args:
 - **giver** (Object):  The object about to give this object.
 - **getter** (Object):  The object about to get this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shouldgive** (bool):  If the object should be given or not.

#### Notes:
If this method returns False/None, the giving is cancelled
before it is even started.

### DefaultExit.at_before_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1278)]

```python
at_before_move(self, destination, **kwargs)
```


 > Called just before starting to move this object to
 > destination.

#### Args:
 - **destination** (Object):  The object we are moving to
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shouldmove** (bool):  If we should move or not.

#### Notes:
If this method returns False/None, the move is cancelled
before it is even started.

### DefaultExit.at_before_say
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1748)]

```python
at_before_say(self, message, **kwargs)
```


 > Before the object says something.

 > This hook is by default used by the 'say' and 'whisper'
 > commands as used by this command it is called before the text
 > is said/whispered and can be used to customize the outgoing
 > text from the object. Returning `None` aborts the command.

#### Args:
 - **message** (str):  The suggested say/whisper text spoken by self.
#### Kwargs:
 - **whisper** (bool):  If True, this is a whisper rather than
  a say. This is sent by the whisper command by default.
  Other verbal commands could use this hook in similar
  ways.
 - **receivers** (Object or iterable):  If set, this is the target or targets for the say/whisper.

#### Returns:
 - **message** (str):  The (possibly modified) text to be spoken.

### DefaultExit.at_cmdset_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2364)]

```python
at_cmdset_get(self, **kwargs)
```


 > Called just before cmdsets on this object are requested by the
 > command handler. If changes need to be done on the fly to the
 > cmdset before passing them on to the cmdhandler, this is the
 > place to do it. This is called also if the object currently
 > has no cmdsets.

#### Kwargs:
 - **force_init** (bool):  If `True`, force a re-build of the cmdset
  (for example to update aliases).

### DefaultExit.at_desc
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1624)]

```python
at_desc(self, looker=None, **kwargs)
```


 > This is called whenever someone looks at this object.

#### Args:
 - **looker** (Object, optional):  The object requesting the description.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultExit.at_drop
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1731)]

```python
at_drop(self, dropper, **kwargs)
```


 > Called by the default `drop` command when this object has been
 > dropped.

#### Args:
 - **dropper** (Object):  The object which just dropped this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
This hook cannot stop the drop from happening. Use
permissions or the at_before_drop() hook for that.

### DefaultExit.at_failed_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2413)]

```python
at_failed_traverse(self, traversing_object, **kwargs)
```


 > Overloads the default hook to implement a simple default error message.

#### Args:
 - **traversing_object** (Object):  The object that failed traversing us.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
Using the default exits, this hook will not be called if an
Attribute `err_traverse` is defined - this will in that case be
read for an error string instead.

### DefaultExit.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1032)]

```python
at_first_save(self)
```


 > This is called by the typeclass system whenever an instance of
 > this class is saved for the first time. It is a generic hook
 > for calling the startup hooks for the various game entities.
 > When overloading you generally don't overload this but
 > overload the hooks called by this method.

### DefaultExit.at_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1655)]

```python
at_get(self, getter, **kwargs)
```


 > Called by the default `get` command when this object has been
 > picked up.

#### Args:
 - **getter** (Object):  The object getting this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
This hook cannot stop the pickup from happening. Use
permissions or the at_before_get() hook for that.

### DefaultExit.at_give
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1693)]

```python
at_give(self, giver, getter, **kwargs)
```


 > Called by the default `give` command when this object has been
 > given.

#### Args:
 - **giver** (Object):  The object giving this object.
 - **getter** (Object):  The object getting this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
This hook cannot stop the give from happening. Use
permissions or the at_before_give() hook for that.

### DefaultExit.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2382)]

```python
at_init(self)
```


 > This is called when this objects is re-loaded from cache. When
 > that happens, we make sure to remove any old ExitCmdSet cmdset
 > (this most commonly occurs when renaming an existing exit)

### DefaultExit.at_look
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1592)]

```python
at_look(self, target, **kwargs)
```


 > Called when this object performs a look. It allows to
 > customize just what this means. It will not itself
 > send any data.

#### Args:
 - **target** (Object):  The target being looked at. This is
  commonly an object or the current location. It will
  be checked for the "view" type access.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **lookstring** (str):  A ready-processed look string
  potentially ready to return to the looker.

### DefaultExit.at_msg_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1493)]

```python
at_msg_receive(self, text=None, from_obj=None, **kwargs)
```


 > This hook is called whenever someone sends a message to this
 > object using the `msg` method.

 > Note that from_obj may be None if the sender did not include
 > itself as an argument to the obj.msg() call - so you have to
 > check for this. .

 > Consider this a pre-processing method before msg is passed on
 > to the user session. If this method returns False, the msg
 > will not be passed on.

#### Args:
 - **text** (str, optional):  The message received.
 - **from_obj** (any, optional):  The object sending the message.

#### Kwargs:
This includes any keywords sent to the `msg` method.

#### Returns:
 - **receive** (bool):  If this message should be received.

#### Notes:
If this method returns False, the `msg` operation
will abort without sending the message.

### DefaultExit.at_msg_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1523)]

```python
at_msg_send(self, text=None, to_obj=None, **kwargs)
```


 > This is a hook that is called when *this* object sends a
 > message to another object with `obj.msg(text, to_obj=obj)`.

#### Args:
 - **text** (str, optional):  Text to send.
 - **to_obj** (any, optional):  The object to send to.

#### Kwargs:
Keywords passed from msg()

#### Notes:
Since this method is executed by `from_obj`, if no `from_obj`
was passed to `DefaultCharacter.msg` this hook will never
get called.

### DefaultExit.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1132)]

```python
at_object_creation(self)
```


 > Called once, when this object is first created. This is the
 > normal hook to overload for most object types.

### DefaultExit.at_object_delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1140)]

```python
at_object_delete(self)
```


 > Called just before the database object is permanently
 > delete()d from the database. If this method returns False,
 > deletion is aborted.

### DefaultExit.at_object_leave
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1412)]

```python
at_object_leave(self, moved_obj, target_location, **kwargs)
```


 > Called just before an object leaves from inside this object

#### Args:
 - **moved_obj** (Object):  The object leaving
 - **target_location** (Object):  Where `moved_obj` is going.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultExit.at_object_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1425)]

```python
at_object_receive(self, moved_obj, source_location, **kwargs)
```


 > Called after an object has been moved into this object.

#### Args:
 - **moved_obj** (Object):  The object moved into this one
 - **source_location** (Object):  Where `moved_object` came from.
  Note that this could be `None`.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultExit.at_post_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1189)]

```python
at_post_puppet(self, **kwargs)
```


 > Called just after puppeting has been completed and all
 > Account<->Object links have been established.

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).
#### Note:
  You can use `self.account` and `self.sessions.get()` to get
  account and sessions at this point; the last entry in the
  list from `self.sessions.get()` is the latest Session
  puppeting this Object.

### DefaultExit.at_post_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1223)]

```python
at_post_unpuppet(self, account, session=None, **kwargs)
```


 > Called just after the Account successfully disconnected from
 > this object, severing all connections.

#### Args:
 - **account** (Account):  The account object that just disconnected
  from this object.
 - **session** (Session):  Session id controlling the connection that
  just disconnected.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultExit.at_pre_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1175)]

```python
at_pre_puppet(self, account, session=None, **kwargs)
```


 > Called just before an Account connects to this object to puppet
 > it.

#### Args:
 - **account** (Account):  This is the connecting account.
 - **session** (Session):  Session controlling the connection.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultExit.at_pre_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1206)]

```python
at_pre_unpuppet(self, **kwargs)
```


 > Called just before beginning to un-connect a puppeting from
 > this Account.

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).
#### Note:
  You can use `self.account` and `self.sessions.get()` to get
  account and sessions at this point; the last entry in the
  list from `self.sessions.get()` is the latest Session
  puppeting this Object.

### DefaultExit.at_say
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1772)]

```python
at_say(self, message, msg_self=None, msg_location=None, receivers=None, \
    msg_receivers=None, **kwargs)
```


 > Display the actual say (or whisper) of self.

 > This hook should display the actual say/whisper of the object in its
 > location.  It should both alert the object (self) and its
 > location that some text is spoken.  The overriding of messages or
 > `mapping` allows for simple customization of the hook without
 > re-writing it completely.

#### Args:
 - **message** (str):  The message to convey.
 - **msg_self** (bool or str, optional):  If boolean True, echo `message` to self. If a string,
  return that message. If False or unset, don't echo to self.
 - **msg_location** (str, optional):  The message to echo to self's location.
 - **receivers** (Object or iterable, optional):  An eventual receiver or receivers of the message
  (by default only used by whispers).
 - **msg_receivers** (str):  Specific message to pass to the receiver(s). This will parsed
  with the {receiver} placeholder replaced with the given receiver.
#### Kwargs:
 - **whisper** (bool):  If this is a whisper rather than a say. Kwargs
  can be used by other verbal commands in a similar way.
 - **mapping** (dict):  Pass an additional mapping to the message.

#### Notes:


Messages can contain {} markers. These are substituted against the values
passed in the `mapping` argument.

  msg_self = 'You say: "{speech}"'
  msg_location = '{object} says: "{speech}"'
  msg_receivers = '{object} whispers: "{speech}"'

Supported markers by default:
  {self}: text to self-reference with (default 'You')
  {speech}: the text spoken/whispered by self.
  {object}: the object speaking.
  {receiver}: replaced with a single receiver only for strings meant for a specific
  receiver (otherwise 'None').
  {all_receivers}: comma-separated list of all receivers,
  if more than one, otherwise same as receiver
  {location}: the location where object is.

### DefaultExit.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1239)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DefaultExit.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1248)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DefaultExit.at_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2390)]

```python
at_traverse(self, traversing_object, target_location, **kwargs)
```


 > This implements the actual traversal. The traverse lock has
 > already been checked (in the Exit command) at this point.

#### Args:
 - **traversing_object** (Object):  Object traversing us.
 - **target_location** (Object):  Where target is going.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultExit.basetype_posthook_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1120)]

```python
basetype_posthook_setup(self)
```


 > Called once, after basetype_setup and at_object_creation. This
 > should generally not be overloaded unless you are redefining
 > how a room/exit/object works. It allows for basetype-like
 > setup after the object is created. An example of this is
 > EXITs, who need to know keys, aliases, locks etc to set up
 > their exit-cmdsets.

### DefaultExit.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2345)]

```python
basetype_setup(self)
```


 > Setup exit-security

 > You should normally not need to overload this - if you do make
 > sure you include all the functionality in this method.

### DefaultExit.clear_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L823)]

```python
clear_contents(self)
```


 > Moves all objects (accounts/things) to their home location or
 > to default home.

### DefaultExit.clear_exits
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L813)]

```python
clear_exits(self)
```


 > Destroys all of the exits and any exits pointing to this
 > object as a destination.

### DefaultExit.contents_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L245)]

```python
contents_get(self, exclude=None)
```


 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

#### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

#### Returns:
 - **contents** (list):  List of contents of this Object.

#### Notes:
Also available as the `contents` property.

### DefaultExit.copy
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L928)]

```python
copy(self, new_key=None)
```


 > Makes an identical copy of this object, identical except for a
 > new dbref in the database. If you want to customize the copy
 > by changing some settings, use ObjectDB.object.copy_object()
 > directly.

#### Args:
 - **new_key** (string):  New key/name of copied object. If new_key is not
  specified, the copy will be named <old_key>_copy by default.
#### Returns:
 - **copy** (Object):  A copy of this object.

### DefaultExit.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2278)]

```python
create(cls, key, account, source, dest, **kwargs)
```


 > Creates a basic Exit with default parameters, unless otherwise
 > specified or extended.

 > Provides a friendlier interface to the utils.create_object() function.

#### Args:
 - **key** (str):  Name of the new Exit, as it should appear from the
  source room.
 - **account** (obj):  Account to associate this Exit with.
 - **source** (Room):  The room to create this exit in.
 - **dest** (Room):  The room to which this exit should go.

#### Kwargs:
 - **description** (str):  Brief description for this object.
 - **ip** (str):  IP address of creator (for object auditing).

#### Returns:
 - **exit** (Object):  A newly created Room of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.

### DefaultExit.create_exit_cmdset
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2244)]

```python
create_exit_cmdset(self, exidbobj)
```


 > Helper function for creating an exit command set + command.

 > The command of this cmdset has the same name as the Exit
 > object and allows the exit to react when the account enter the
 > exit's name, triggering the movement between rooms.

#### Args:
 - **exidbobj** (Object):  The DefaultExit object to base the command on.

### DefaultExit.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L956)]

```python
delete(self)
```


 > Deletes this object.  Before deletion, this method makes sure
 > to move all contained objects to their respective home
 > locations, as well as clean up all exits to/from the object.

#### Returns:
 - **noerror** (bool):  Returns whether or not the delete completed
  successfully or not.

### DefaultExit.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L500)]

```python
execute_cmd(self, raw_string, session=None, **kwargs)
```


 > Do something as this object. This is never called normally,
 > it's only used when wanting specifically to let an object be
 > the caller of a command. It makes use of nicks of eventual
 > connected accounts as well.

#### Args:
 - **raw_string** (string):  Raw command input
 - **session** (Session, optional):  Session to
  return results to

#### Kwargs:
Other keyword arguments will be added to the found command
object instace as variables before it executes.  This is
unused by default Evennia but may be used to set flags and
change operating paramaters for commands at run-time.

#### Returns:
 - **defer** (Deferred):  This is an asynchronous Twisted object that
  will not fire until the command has actually finished
  executing. To overload this one needs to attach
  callback functions to it, with addCallback(function).
  This function will be called with an eventual return
  value from the command execution. This return is not
  used at all by Evennia by default, but might be useful
  for coders intending to implement some sort of nested
  command structure.

### DefaultExit.for_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L595)]

```python
for_contents(self, func, exclude=None, **kwargs)
```


 > Runs a function on every object contained within this one.

#### Args:
 - **func** (callable):  Function to call. This must have the
  formal call sign func(obj, **kwargs), where obj is the
  object currently being processed and `**kwargs` are
  passed on from the call to `for_contents`.
 - **exclude** (list, optional):  A list of object not to call the
  function on.

#### Kwargs:
Keyword arguments will be passed to the function for all objects.

### DefaultExit.get_display_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L277)]

```python
get_display_name(self, looker, **kwargs)
```


 > Displays the name of the object in a viewer-aware manner.

#### Args:
 - **looker** (TypedObject):  The object or account that is looking
  at/getting inforamtion for this object.

#### Returns:
 - **name** (str):  A string containing the name of the object,
  including the DBREF if this user is privileged to control
  said object.

#### Notes:
This function could be extended to change how object names
appear to users in character, but be wary. This function
does not change an object's keys or aliases when
searching, and is expected to produce something useful for
builders.

### DefaultExit.get_numbered_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L302)]

```python
get_numbered_name(self, count, looker, **kwargs)
```


 > Return the numbered (singular, plural) forms of this object's key. This is by default called
 > by return_appearance and is used for grouping multiple same-named of this object. Note that
 > this will be called on *every* member of a group even though the plural name will be only
 > shown once. Also the singular display version, such as 'an apple', 'a tree' is determined
 > from this method.

#### Args:
 - **count** (int):  Number of objects of this type
 - **looker** (Object):  Onlooker. Not used by default.
#### Kwargs:
 - **key** (str):  Optional key to pluralize, if given, use this instead of the object's key.
#### Returns:
 - **singular** (str):  The singular form to display.
 - **plural** (str):  The determined plural form of the key, including the count.

### DefaultExit.move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L683)]

```python
move_to(self, destination, quiet=False, emit_to_obj=None, \
    use_destination=True, to_none=False, move_hooks=True, **kwargs)
```


 > Moves this object to a new location.

#### Args:
 - **destination** (Object):  Reference to the object to move to. This
  can also be an exit object, in which case the
  destination property is used as destination.
 - **quiet** (bool):  If true, turn off the calling of the emit hooks
  (announce_move_to/from etc)
 - **emit_to_obj** (Object):  object to receive error messages
 - **use_destination** (bool):  Default is for objects to use the "destination"
  property of destinations as the target to move to. Turning off this
  keyword allows objects to move "inside" exit objects.
 - **to_none** (bool):  Allow destination to be None. Note that no hooks are run when
  moving to a None location. If you want to run hooks, run them manually
  (and make sure they can manage None locations).
 - **move_hooks** (bool):  If False, turn off the calling of move-related hooks
  (at_before/after_move etc) with quiet=True, this is as quiet a move
  as can be done.

#### Kwargs:
Passed on to announce_move_to and announce_move_from hooks.

#### Returns:
 - **result** (bool):  True/False depending on if there were problems with the move.
  This method may also return various error messages to the
  `emit_to_obj`.

#### Notes:
No access checks are done in this method, these should be handled before
calling `move_to`.

The `DefaultObject` hooks called (if `move_hooks=True`) are, in order:

  1. `self.at_before_move(destination)` (if this returns False, move is aborted)
  2. `source_location.at_object_leave(self, destination)`
  3. `self.announce_move_from(destination)`
  4. (move happens here)
  5. `self.announce_move_to(source_location)`
  6. `destination.at_object_receive(self, source_location)`
  7. `self.at_after_move(source_location)`

### DefaultExit.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L536)]

```python
msg(self, text=None, from_obj=None, session=None, options=None, **kwargs)
```


 > Emits something to a session attached to the object.

#### Args:
 - **text** (str or tuple, optional):  The message to send. This
  is treated internally like any send-command, so its
  value can be a tuple if sending multiple arguments to
  the `text` oob command.
 - **from_obj** (obj or list, optional):  object that is sending. If
  given, at_msg_send will be called. This value will be
  passed on to the protocol. If iterable, will execute hook
  on all entities in it.
 - **session** (Session or list, optional):  Session or list of
  Sessions to relay data to, if any. If set, will force send
  to these sessions. If unset, who receives the message
  depends on the MULTISESSION_MODE.
 - **options** (dict, optional):  Message-specific option-value
  pairs. These will be applied at the protocol level.
#### Kwargs:
 - **any** (string or tuples):  All kwarg keys not listed above
  will be treated as send-command names and their arguments
  (which can be a string or a tuple).

#### Notes:
`at_msg_receive` will be called on this Object.
All extra kwargs will be passed on to the protocol.

### DefaultExit.msg_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L617)]

```python
msg_contents(self, text=None, exclude=None, from_obj=None, mapping=None, \
    **kwargs)
```


 > Emits a message to all objects inside this object.

#### Args:
 - **text** (str or tuple):  Message to send. If a tuple, this should be
  on the valid OOB outmessage form `(message, {kwargs})`,
  where kwargs are optional data passed to the `text`
  outputfunc.
 - **exclude** (list, optional):  A list of objects not to send to.
 - **from_obj** (Object, optional):  An object designated as the
  "sender" of the message. See `DefaultObject.msg()` for
  more info.
 - **mapping** (dict, optional):  A mapping of formatting keys
  `{"key":<object>, "key2":<object2>,...}. The keys
  must match `{key}` markers in the `text` if this is a string or
  in the internal `message` if `text` is a tuple. These
  formatting statements will be
  replaced by the return of `<object>.get_display_name(looker)`
  for every looker in contents that receives the
  message. This allows for every object to potentially
  get its own customized string.
#### Kwargs:
Keyword arguments will be passed on to `obj.msg()` for all
messaged objects.

#### Notes:
The `mapping` argument is required if `message` contains
{}-style format syntax. The keys of `mapping` should match
named format tokens, and its values will have their
`get_display_name()` function called for  each object in
the room before substitution. If an item in the mapping does
not have `get_display_name()`, its string value will be used.

#### Example:
Say Char is a Character object and Npc is an NPC object:

char.location.msg_contents(
  "{attacker} kicks {defender}",
  mapping=dict(attacker=char, defender=npc), exclude=(char, npc))

This will result in everyone in the room seeing 'Char kicks NPC'
where everyone may potentially see different results for Char and Npc
depending on the results of `char.get_display_name(looker)` and
`npc.get_display_name(looker)` for each particular onlooker

### DefaultExit.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1545)]

```python
return_appearance(self, looker, **kwargs)
```


 > This formats a description. It is the hook a 'look' command
 > should call.

#### Args:
 - **looker** (Object):  Object doing the looking.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultExit.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L333)]

```python
search(self, searchdata, global_search=False, use_nicks=True, \
    typeclass=None, location=None, attribute_name=None, quiet=False, \
    exact=False, candidates=None, nofound_string=None, \
    multimatch_string=None, use_dbref=None)
```


 > Returns an Object matching a search string/condition

 > Perform a standard object search in the database, handling
 > multiple results and lack thereof gracefully. By default, only
 > objects in the current `location` of `self` or its inventory are searched for.

#### Args:
 - **searchdata** (str or obj):  Primary search criterion. Will be matched
  against `object.key` (with `object.aliases` second) unless
  the keyword attribute_name specifies otherwise.
  **Special strings:**
  - `#<num>`: search by unique dbref. This is always
  a global search.
  - `me,self`: self-reference to this object
  - `<num>-<string>` - can be used to differentiate
  between multiple same-named matches
 - **global_search** (bool):  Search all objects globally. This is overruled
  by `location` keyword.
 - **use_nicks** (bool):  Use nickname-replace (nicktype "object") on `searchdata`.
 - **typeclass** (str or Typeclass, or list of either):  Limit search only
  to `Objects` with this typeclass. May be a list of typeclasses
  for a broader search.
 - **location** (Object or list):  Specify a location or multiple locations
  to search. Note that this is used to query the *contents* of a
  location and will not match for the location itself -
  if you want that, don't set this or use `candidates` to specify
  exactly which objects should be searched.
 - **attribute_name** (str):  Define which property to search. If set, no
  key+alias search will be performed. This can be used
  to search database fields (db_ will be automatically
  prepended), and if that fails, it will try to return
  objects having Attributes with this name and value
  equal to searchdata. A special use is to search for
  "key" here if you want to do a key-search without
  including aliases.
 - **quiet** (bool):  don't display default error messages - this tells the
  search method that the user wants to handle all errors
  themselves. It also changes the return value type, see
  below.
 - **exact** (bool):  if unset (default) - prefers to match to beginning of
  string rather than not matching at all. If set, requires
  exact matching of entire string.
 - **candidates** (list of objects):  this is an optional custom list of objects
  to search (filter) between. It is ignored if `global_search`
  is given. If not set, this list will automatically be defined
  to include the location, the contents of location and the
  caller's contents (inventory).
 - **nofound_string** (str):   optional custom string for not-found error message.
 - **multimatch_string** (str):  optional custom string for multimatch error header.
 - **use_dbref** (bool or None, optional):  if True/False, active/deactivate the use of
  #dbref as valid global search arguments. If None, check against a permission
  ('Builder' by default).

#### Returns:
 - **match** (Object, None or list):  will return an Object/None if `quiet=False`,
  otherwise it will return a list of 0, 1 or more matches.

#### Notes:
To find Accounts, use eg. `evennia.account_search`. If
`quiet=False`, error messages will be handled by
`settings.SEARCH_AT_RESULT` and echoed automatically (on
error, return will be `None`). If `quiet=True`, the error
messaging is assumed to be handled by the caller.

### DefaultExit.search_account
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L465)]

```python
search_account(self, searchdata, quiet=False)
```


 > Simple shortcut wrapper to search for accounts, not characters.

#### Args:
 - **searchdata** (str):  Search criterion - the key or dbref of the account
  to search for. If this is "here" or "me", search
  for the account connected to this object.
 - **quiet** (bool):  Returns the results as a list rather than
  echo eventual standard error messages. Default `False`.

#### Returns:
 - **result** (Account, None or list):  Just what is returned depends on
  the `quiet` setting:
  - `quiet=True`: No match or multumatch auto-echoes errors
  to self.msg, then returns `None`. The esults are passed
  through `settings.SEARCH_AT_RESULT` and
  `settings.SEARCH_AT_MULTIMATCH_INPUT`. If there is a
  unique match, this will be returned.
  - `quiet=True`: No automatic error messaging is done, and
  what is returned is always a list with 0, 1 or more
  matching Accounts.



-------------------

## DefaultObject
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L182)]


 > This is the root typeclass object, representing all entities that
 > have an actual presence in-game. DefaultObjects generally have a
 > location. They can also be manipulated and looked at. Game
 > entities you define should inherit from DefaultObject at some distance.

 > It is recommended to create children of this class using the
 > `evennia.create_object()` function rather than to initialize the class
 > directly - this will both set things up and efficiently save the object
 > without `obj.save()` having to be called explicitly.


#### DefaultObject.account
 
 > A wrapper for getting database field `db_account`.

#### DefaultObject.cmdset_storage
 
 > getter

#### DefaultObject.contents
 
 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### DefaultObject.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### DefaultObject.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultObject.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### DefaultObject.dbref
 
 > Returns the object's dbref on the form #NN.

#### DefaultObject.destination
 
 > A wrapper for getting database field `db_destination`.

#### DefaultObject.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### DefaultObject.has_account
 
 > Convenience property for checking if an active account is
 > currently connected to this object.

#### DefaultObject.home
 
 > A wrapper for getting database field `db_home`.

#### DefaultObject.is_connected
 


#### DefaultObject.is_superuser
 
 > Check if user has an account, and if so, if it is a superuser.

#### DefaultObject.key
 


#### DefaultObject.location
 
 > Get location

#### DefaultObject.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### DefaultObject.name
 


#### DefaultObject.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### DefaultObject.pk
 


#### DefaultObject.sessid
 
 > A wrapper for getting database field `db_sessid`.

#### DefaultObject.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### DefaultObject.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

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




#### DefaultObject.cmdset
 *Handler*
#### DefaultObject.nicks
 *Handler*
#### DefaultObject.scripts
 *Handler*
#### DefaultObject.sessions
 *Handler*

### DefaultObject.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1007)]

```python
access(self, accessing_obj, access_type="read", default=False, \
    no_superuser_bypass=False, **kwargs)
```


 > Determines if another object has permission to access this object
 > in whatever way.

#### Args:
 - **accessing_obj** (Object):  Object trying to access this one.
 - **access_type** (str, optional):  Type of access sought.
 - **default** (bool, optional):  What to return if no lock of access_type was found.
 - **no_superuser_bypass** (bool, optional):  If `True`, don't skip
  lock check for superuser (be careful with this one).

#### Kwargs:
Passed on to the at_access hook along with the result of the access check.

### DefaultObject.announce_move_from
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1299)]

```python
announce_move_from(self, destination, msg=None, mapping=None, **kwargs)
```


 > Called if the move is to be announced. This is
 > called while we are still standing in the old
 > location.

#### Args:
 - **destination** (Object):  The place we are going to.
 - **msg** (str, optional):  a replacement message.
 - **mapping** (dict, optional):  additional mapping objects.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

 > You can override this method and call its parent with a
 > message to simply change the default message.  In the string,
 > you can use the following as mappings (between braces):
 - **object**:  the object which is moving.
 - **exit**:  the exit from which the object is moving (if found).
 - **origin**:  the location of the object before the move.
 - **destination**:  the location of the object after moving.

### DefaultObject.announce_move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1342)]

```python
announce_move_to(self, source_location, msg=None, mapping=None, **kwargs)
```


 > Called after the move if the move was not quiet. At this point
 > we are standing in the new location.

#### Args:
 - **source_location** (Object):  The place we came from
 - **msg** (str, optional):  the replacement message if location.
 - **mapping** (dict, optional):  additional mapping objects.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
You can override this method and call its parent with a
message to simply change the default message.  In the string,
you can use the following as mappings (between braces):
 - **object**:  the object which is moving.
 - **exit**:  the exit from which the object is moving (if found).
 - **origin**:  the location of the object before the move.
 - **destination**:  the location of the object after moving.

### DefaultObject.at_access
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1256)]

```python
at_access(self, result, accessing_obj, access_type, **kwargs)
```


 > This is called with the result of an access call, along with
 > any kwargs used for that call. The return of this method does
 > not affect the result of the lock check. It can be used e.g. to
 > customize error messages in a central location or other effects
 > based on the access result.

#### Args:
 - **result** (bool):  The outcome of the access call.
 - **accessing_obj** (Object or Account):  The entity trying to gain access.
 - **access_type** (str):  The type of access that was requested.

#### Kwargs:
Not used by default, added for possible expandability in a
game.

### DefaultObject.at_after_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1398)]

```python
at_after_move(self, source_location, **kwargs)
```


 > Called after move has completed, regardless of quiet mode or
 > not.  Allows changes to the object due to the location it is
 > now in.

#### Args:
 - **source_location** (Object):  Wwhere we came from. This may be `None`.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultObject.at_after_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1458)]

```python
at_after_traverse(self, traversing_object, source_location, **kwargs)
```


 > Called just after an object successfully used this object to
 > traverse to another object (i.e. this object is a type of
 > Exit)

#### Args:
 - **traversing_object** (Object):  The object traversing us.
 - **source_location** (Object):  Where `traversing_object` came from.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
The target location should normally be available as `self.destination`.

### DefaultObject.at_before_drop
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1711)]

```python
at_before_drop(self, dropper, **kwargs)
```


 > Called by the default `drop` command before this object has been
 > dropped.

#### Args:
 - **dropper** (Object):  The object which will drop this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shoulddrop** (bool):  If the object should be dropped or not.

#### Notes:
If this method returns False/None, the dropping is cancelled
before it is even started.

### DefaultObject.at_before_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1636)]

```python
at_before_get(self, getter, **kwargs)
```


 > Called by the default `get` command before this object has been
 > picked up.

#### Args:
 - **getter** (Object):  The object about to get this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shouldget** (bool):  If the object should be gotten or not.

#### Notes:
If this method returns False/None, the getting is cancelled
before it is even started.

### DefaultObject.at_before_give
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1672)]

```python
at_before_give(self, giver, getter, **kwargs)
```


 > Called by the default `give` command before this object has been
 > given.

#### Args:
 - **giver** (Object):  The object about to give this object.
 - **getter** (Object):  The object about to get this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shouldgive** (bool):  If the object should be given or not.

#### Notes:
If this method returns False/None, the giving is cancelled
before it is even started.

### DefaultObject.at_before_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1278)]

```python
at_before_move(self, destination, **kwargs)
```


 > Called just before starting to move this object to
 > destination.

#### Args:
 - **destination** (Object):  The object we are moving to
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shouldmove** (bool):  If we should move or not.

#### Notes:
If this method returns False/None, the move is cancelled
before it is even started.

### DefaultObject.at_before_say
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1748)]

```python
at_before_say(self, message, **kwargs)
```


 > Before the object says something.

 > This hook is by default used by the 'say' and 'whisper'
 > commands as used by this command it is called before the text
 > is said/whispered and can be used to customize the outgoing
 > text from the object. Returning `None` aborts the command.

#### Args:
 - **message** (str):  The suggested say/whisper text spoken by self.
#### Kwargs:
 - **whisper** (bool):  If True, this is a whisper rather than
  a say. This is sent by the whisper command by default.
  Other verbal commands could use this hook in similar
  ways.
 - **receivers** (Object or iterable):  If set, this is the target or targets for the say/whisper.

#### Returns:
 - **message** (str):  The (possibly modified) text to be spoken.

### DefaultObject.at_cmdset_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1160)]

```python
at_cmdset_get(self, **kwargs)
```


 > Called just before cmdsets on this object are requested by the
 > command handler. If changes need to be done on the fly to the
 > cmdset before passing them on to the cmdhandler, this is the
 > place to do it. This is called also if the object currently
 > have no cmdsets.

#### Kwargs:
 - **caller** (Session, Object or Account):  The caller requesting
  this cmdset.

### DefaultObject.at_desc
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1624)]

```python
at_desc(self, looker=None, **kwargs)
```


 > This is called whenever someone looks at this object.

#### Args:
 - **looker** (Object, optional):  The object requesting the description.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultObject.at_drop
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1731)]

```python
at_drop(self, dropper, **kwargs)
```


 > Called by the default `drop` command when this object has been
 > dropped.

#### Args:
 - **dropper** (Object):  The object which just dropped this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
This hook cannot stop the drop from happening. Use
permissions or the at_before_drop() hook for that.

### DefaultObject.at_failed_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1475)]

```python
at_failed_traverse(self, traversing_object, **kwargs)
```


 > This is called if an object fails to traverse this object for
 > some reason.

#### Args:
 - **traversing_object** (Object):  The object that failed traversing us.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
Using the default exits, this hook will not be called if an
Attribute `err_traverse` is defined - this will in that case be
read for an error string instead.

### DefaultObject.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1032)]

```python
at_first_save(self)
```


 > This is called by the typeclass system whenever an instance of
 > this class is saved for the first time. It is a generic hook
 > for calling the startup hooks for the various game entities.
 > When overloading you generally don't overload this but
 > overload the hooks called by this method.

### DefaultObject.at_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1655)]

```python
at_get(self, getter, **kwargs)
```


 > Called by the default `get` command when this object has been
 > picked up.

#### Args:
 - **getter** (Object):  The object getting this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
This hook cannot stop the pickup from happening. Use
permissions or the at_before_get() hook for that.

### DefaultObject.at_give
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1693)]

```python
at_give(self, giver, getter, **kwargs)
```


 > Called by the default `give` command when this object has been
 > given.

#### Args:
 - **giver** (Object):  The object giving this object.
 - **getter** (Object):  The object getting this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
This hook cannot stop the give from happening. Use
permissions or the at_before_give() hook for that.

### DefaultObject.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1149)]

```python
at_init(self)
```


 > This is always called whenever this object is initiated --
 > that is, whenever it its typeclass is cached from memory. This
 > happens on-demand first time the object is used or activated
 > in some way after being created but also after each server
 > restart or reload.

### DefaultObject.at_look
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1592)]

```python
at_look(self, target, **kwargs)
```


 > Called when this object performs a look. It allows to
 > customize just what this means. It will not itself
 > send any data.

#### Args:
 - **target** (Object):  The target being looked at. This is
  commonly an object or the current location. It will
  be checked for the "view" type access.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **lookstring** (str):  A ready-processed look string
  potentially ready to return to the looker.

### DefaultObject.at_msg_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1493)]

```python
at_msg_receive(self, text=None, from_obj=None, **kwargs)
```


 > This hook is called whenever someone sends a message to this
 > object using the `msg` method.

 > Note that from_obj may be None if the sender did not include
 > itself as an argument to the obj.msg() call - so you have to
 > check for this. .

 > Consider this a pre-processing method before msg is passed on
 > to the user session. If this method returns False, the msg
 > will not be passed on.

#### Args:
 - **text** (str, optional):  The message received.
 - **from_obj** (any, optional):  The object sending the message.

#### Kwargs:
This includes any keywords sent to the `msg` method.

#### Returns:
 - **receive** (bool):  If this message should be received.

#### Notes:
If this method returns False, the `msg` operation
will abort without sending the message.

### DefaultObject.at_msg_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1523)]

```python
at_msg_send(self, text=None, to_obj=None, **kwargs)
```


 > This is a hook that is called when *this* object sends a
 > message to another object with `obj.msg(text, to_obj=obj)`.

#### Args:
 - **text** (str, optional):  Text to send.
 - **to_obj** (any, optional):  The object to send to.

#### Kwargs:
Keywords passed from msg()

#### Notes:
Since this method is executed by `from_obj`, if no `from_obj`
was passed to `DefaultCharacter.msg` this hook will never
get called.

### DefaultObject.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1132)]

```python
at_object_creation(self)
```


 > Called once, when this object is first created. This is the
 > normal hook to overload for most object types.

### DefaultObject.at_object_delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1140)]

```python
at_object_delete(self)
```


 > Called just before the database object is permanently
 > delete()d from the database. If this method returns False,
 > deletion is aborted.

### DefaultObject.at_object_leave
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1412)]

```python
at_object_leave(self, moved_obj, target_location, **kwargs)
```


 > Called just before an object leaves from inside this object

#### Args:
 - **moved_obj** (Object):  The object leaving
 - **target_location** (Object):  Where `moved_obj` is going.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultObject.at_object_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1425)]

```python
at_object_receive(self, moved_obj, source_location, **kwargs)
```


 > Called after an object has been moved into this object.

#### Args:
 - **moved_obj** (Object):  The object moved into this one
 - **source_location** (Object):  Where `moved_object` came from.
  Note that this could be `None`.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultObject.at_post_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1189)]

```python
at_post_puppet(self, **kwargs)
```


 > Called just after puppeting has been completed and all
 > Account<->Object links have been established.

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).
#### Note:
  You can use `self.account` and `self.sessions.get()` to get
  account and sessions at this point; the last entry in the
  list from `self.sessions.get()` is the latest Session
  puppeting this Object.

### DefaultObject.at_post_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1223)]

```python
at_post_unpuppet(self, account, session=None, **kwargs)
```


 > Called just after the Account successfully disconnected from
 > this object, severing all connections.

#### Args:
 - **account** (Account):  The account object that just disconnected
  from this object.
 - **session** (Session):  Session id controlling the connection that
  just disconnected.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultObject.at_pre_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1175)]

```python
at_pre_puppet(self, account, session=None, **kwargs)
```


 > Called just before an Account connects to this object to puppet
 > it.

#### Args:
 - **account** (Account):  This is the connecting account.
 - **session** (Session):  Session controlling the connection.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultObject.at_pre_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1206)]

```python
at_pre_unpuppet(self, **kwargs)
```


 > Called just before beginning to un-connect a puppeting from
 > this Account.

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).
#### Note:
  You can use `self.account` and `self.sessions.get()` to get
  account and sessions at this point; the last entry in the
  list from `self.sessions.get()` is the latest Session
  puppeting this Object.

### DefaultObject.at_say
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1772)]

```python
at_say(self, message, msg_self=None, msg_location=None, receivers=None, \
    msg_receivers=None, **kwargs)
```


 > Display the actual say (or whisper) of self.

 > This hook should display the actual say/whisper of the object in its
 > location.  It should both alert the object (self) and its
 > location that some text is spoken.  The overriding of messages or
 > `mapping` allows for simple customization of the hook without
 > re-writing it completely.

#### Args:
 - **message** (str):  The message to convey.
 - **msg_self** (bool or str, optional):  If boolean True, echo `message` to self. If a string,
  return that message. If False or unset, don't echo to self.
 - **msg_location** (str, optional):  The message to echo to self's location.
 - **receivers** (Object or iterable, optional):  An eventual receiver or receivers of the message
  (by default only used by whispers).
 - **msg_receivers** (str):  Specific message to pass to the receiver(s). This will parsed
  with the {receiver} placeholder replaced with the given receiver.
#### Kwargs:
 - **whisper** (bool):  If this is a whisper rather than a say. Kwargs
  can be used by other verbal commands in a similar way.
 - **mapping** (dict):  Pass an additional mapping to the message.

#### Notes:


Messages can contain {} markers. These are substituted against the values
passed in the `mapping` argument.

  msg_self = 'You say: "{speech}"'
  msg_location = '{object} says: "{speech}"'
  msg_receivers = '{object} whispers: "{speech}"'

Supported markers by default:
  {self}: text to self-reference with (default 'You')
  {speech}: the text spoken/whispered by self.
  {object}: the object speaking.
  {receiver}: replaced with a single receiver only for strings meant for a specific
  receiver (otherwise 'None').
  {all_receivers}: comma-separated list of all receivers,
  if more than one, otherwise same as receiver
  {location}: the location where object is.

### DefaultObject.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1239)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DefaultObject.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1248)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DefaultObject.at_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1439)]

```python
at_traverse(self, traversing_object, target_location, **kwargs)
```


 > This hook is responsible for handling the actual traversal,
 > normally by calling
 > `traversing_object.move_to(target_location)`. It is normally
 > only implemented by Exit objects. If it returns False (usually
 > because `move_to` returned False), `at_after_traverse` below
 > should not be called and instead `at_failed_traverse` should be
 > called.

#### Args:
 - **traversing_object** (Object):  Object traversing us.
 - **target_location** (Object):  Where target is going.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultObject.basetype_posthook_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1120)]

```python
basetype_posthook_setup(self)
```


 > Called once, after basetype_setup and at_object_creation. This
 > should generally not be overloaded unless you are redefining
 > how a room/exit/object works. It allows for basetype-like
 > setup after the object is created. An example of this is
 > EXITs, who need to know keys, aliases, locks etc to set up
 > their exit-cmdsets.

### DefaultObject.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1095)]

```python
basetype_setup(self)
```


 > This sets up the default properties of an Object, just before
 > the more general at_object_creation.

 > You normally don't need to change this unless you change some
 > fundamental things like names of permission groups.

### DefaultObject.clear_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L823)]

```python
clear_contents(self)
```


 > Moves all objects (accounts/things) to their home location or
 > to default home.

### DefaultObject.clear_exits
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L813)]

```python
clear_exits(self)
```


 > Destroys all of the exits and any exits pointing to this
 > object as a destination.

### DefaultObject.contents_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L245)]

```python
contents_get(self, exclude=None)
```


 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

#### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

#### Returns:
 - **contents** (list):  List of contents of this Object.

#### Notes:
Also available as the `contents` property.

### DefaultObject.copy
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L928)]

```python
copy(self, new_key=None)
```


 > Makes an identical copy of this object, identical except for a
 > new dbref in the database. If you want to customize the copy
 > by changing some settings, use ObjectDB.object.copy_object()
 > directly.

#### Args:
 - **new_key** (string):  New key/name of copied object. If new_key is not
  specified, the copy will be named <old_key>_copy by default.
#### Returns:
 - **copy** (Object):  A copy of this object.

### DefaultObject.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L867)]

```python
create(cls, key, account=None, **kwargs)
```


 > Creates a basic object with default parameters, unless otherwise
 > specified or extended.

 > Provides a friendlier interface to the utils.create_object() function.

#### Args:
 - **key** (str):  Name of the new object.
 - **account** (Account):  Account to attribute this object to.

#### Kwargs:
 - **description** (str):  Brief description for this object.
 - **ip** (str):  IP address of creator (for object auditing).

#### Returns:
 - **object** (Object):  A newly created object of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.

### DefaultObject.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L956)]

```python
delete(self)
```


 > Deletes this object.  Before deletion, this method makes sure
 > to move all contained objects to their respective home
 > locations, as well as clean up all exits to/from the object.

#### Returns:
 - **noerror** (bool):  Returns whether or not the delete completed
  successfully or not.

### DefaultObject.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L500)]

```python
execute_cmd(self, raw_string, session=None, **kwargs)
```


 > Do something as this object. This is never called normally,
 > it's only used when wanting specifically to let an object be
 > the caller of a command. It makes use of nicks of eventual
 > connected accounts as well.

#### Args:
 - **raw_string** (string):  Raw command input
 - **session** (Session, optional):  Session to
  return results to

#### Kwargs:
Other keyword arguments will be added to the found command
object instace as variables before it executes.  This is
unused by default Evennia but may be used to set flags and
change operating paramaters for commands at run-time.

#### Returns:
 - **defer** (Deferred):  This is an asynchronous Twisted object that
  will not fire until the command has actually finished
  executing. To overload this one needs to attach
  callback functions to it, with addCallback(function).
  This function will be called with an eventual return
  value from the command execution. This return is not
  used at all by Evennia by default, but might be useful
  for coders intending to implement some sort of nested
  command structure.

### DefaultObject.for_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L595)]

```python
for_contents(self, func, exclude=None, **kwargs)
```


 > Runs a function on every object contained within this one.

#### Args:
 - **func** (callable):  Function to call. This must have the
  formal call sign func(obj, **kwargs), where obj is the
  object currently being processed and `**kwargs` are
  passed on from the call to `for_contents`.
 - **exclude** (list, optional):  A list of object not to call the
  function on.

#### Kwargs:
Keyword arguments will be passed to the function for all objects.

### DefaultObject.get_display_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L277)]

```python
get_display_name(self, looker, **kwargs)
```


 > Displays the name of the object in a viewer-aware manner.

#### Args:
 - **looker** (TypedObject):  The object or account that is looking
  at/getting inforamtion for this object.

#### Returns:
 - **name** (str):  A string containing the name of the object,
  including the DBREF if this user is privileged to control
  said object.

#### Notes:
This function could be extended to change how object names
appear to users in character, but be wary. This function
does not change an object's keys or aliases when
searching, and is expected to produce something useful for
builders.

### DefaultObject.get_numbered_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L302)]

```python
get_numbered_name(self, count, looker, **kwargs)
```


 > Return the numbered (singular, plural) forms of this object's key. This is by default called
 > by return_appearance and is used for grouping multiple same-named of this object. Note that
 > this will be called on *every* member of a group even though the plural name will be only
 > shown once. Also the singular display version, such as 'an apple', 'a tree' is determined
 > from this method.

#### Args:
 - **count** (int):  Number of objects of this type
 - **looker** (Object):  Onlooker. Not used by default.
#### Kwargs:
 - **key** (str):  Optional key to pluralize, if given, use this instead of the object's key.
#### Returns:
 - **singular** (str):  The singular form to display.
 - **plural** (str):  The determined plural form of the key, including the count.

### DefaultObject.move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L683)]

```python
move_to(self, destination, quiet=False, emit_to_obj=None, \
    use_destination=True, to_none=False, move_hooks=True, **kwargs)
```


 > Moves this object to a new location.

#### Args:
 - **destination** (Object):  Reference to the object to move to. This
  can also be an exit object, in which case the
  destination property is used as destination.
 - **quiet** (bool):  If true, turn off the calling of the emit hooks
  (announce_move_to/from etc)
 - **emit_to_obj** (Object):  object to receive error messages
 - **use_destination** (bool):  Default is for objects to use the "destination"
  property of destinations as the target to move to. Turning off this
  keyword allows objects to move "inside" exit objects.
 - **to_none** (bool):  Allow destination to be None. Note that no hooks are run when
  moving to a None location. If you want to run hooks, run them manually
  (and make sure they can manage None locations).
 - **move_hooks** (bool):  If False, turn off the calling of move-related hooks
  (at_before/after_move etc) with quiet=True, this is as quiet a move
  as can be done.

#### Kwargs:
Passed on to announce_move_to and announce_move_from hooks.

#### Returns:
 - **result** (bool):  True/False depending on if there were problems with the move.
  This method may also return various error messages to the
  `emit_to_obj`.

#### Notes:
No access checks are done in this method, these should be handled before
calling `move_to`.

The `DefaultObject` hooks called (if `move_hooks=True`) are, in order:

  1. `self.at_before_move(destination)` (if this returns False, move is aborted)
  2. `source_location.at_object_leave(self, destination)`
  3. `self.announce_move_from(destination)`
  4. (move happens here)
  5. `self.announce_move_to(source_location)`
  6. `destination.at_object_receive(self, source_location)`
  7. `self.at_after_move(source_location)`

### DefaultObject.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L536)]

```python
msg(self, text=None, from_obj=None, session=None, options=None, **kwargs)
```


 > Emits something to a session attached to the object.

#### Args:
 - **text** (str or tuple, optional):  The message to send. This
  is treated internally like any send-command, so its
  value can be a tuple if sending multiple arguments to
  the `text` oob command.
 - **from_obj** (obj or list, optional):  object that is sending. If
  given, at_msg_send will be called. This value will be
  passed on to the protocol. If iterable, will execute hook
  on all entities in it.
 - **session** (Session or list, optional):  Session or list of
  Sessions to relay data to, if any. If set, will force send
  to these sessions. If unset, who receives the message
  depends on the MULTISESSION_MODE.
 - **options** (dict, optional):  Message-specific option-value
  pairs. These will be applied at the protocol level.
#### Kwargs:
 - **any** (string or tuples):  All kwarg keys not listed above
  will be treated as send-command names and their arguments
  (which can be a string or a tuple).

#### Notes:
`at_msg_receive` will be called on this Object.
All extra kwargs will be passed on to the protocol.

### DefaultObject.msg_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L617)]

```python
msg_contents(self, text=None, exclude=None, from_obj=None, mapping=None, \
    **kwargs)
```


 > Emits a message to all objects inside this object.

#### Args:
 - **text** (str or tuple):  Message to send. If a tuple, this should be
  on the valid OOB outmessage form `(message, {kwargs})`,
  where kwargs are optional data passed to the `text`
  outputfunc.
 - **exclude** (list, optional):  A list of objects not to send to.
 - **from_obj** (Object, optional):  An object designated as the
  "sender" of the message. See `DefaultObject.msg()` for
  more info.
 - **mapping** (dict, optional):  A mapping of formatting keys
  `{"key":<object>, "key2":<object2>,...}. The keys
  must match `{key}` markers in the `text` if this is a string or
  in the internal `message` if `text` is a tuple. These
  formatting statements will be
  replaced by the return of `<object>.get_display_name(looker)`
  for every looker in contents that receives the
  message. This allows for every object to potentially
  get its own customized string.
#### Kwargs:
Keyword arguments will be passed on to `obj.msg()` for all
messaged objects.

#### Notes:
The `mapping` argument is required if `message` contains
{}-style format syntax. The keys of `mapping` should match
named format tokens, and its values will have their
`get_display_name()` function called for  each object in
the room before substitution. If an item in the mapping does
not have `get_display_name()`, its string value will be used.

#### Example:
Say Char is a Character object and Npc is an NPC object:

char.location.msg_contents(
  "{attacker} kicks {defender}",
  mapping=dict(attacker=char, defender=npc), exclude=(char, npc))

This will result in everyone in the room seeing 'Char kicks NPC'
where everyone may potentially see different results for Char and Npc
depending on the results of `char.get_display_name(looker)` and
`npc.get_display_name(looker)` for each particular onlooker

### DefaultObject.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1545)]

```python
return_appearance(self, looker, **kwargs)
```


 > This formats a description. It is the hook a 'look' command
 > should call.

#### Args:
 - **looker** (Object):  Object doing the looking.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultObject.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L333)]

```python
search(self, searchdata, global_search=False, use_nicks=True, \
    typeclass=None, location=None, attribute_name=None, quiet=False, \
    exact=False, candidates=None, nofound_string=None, \
    multimatch_string=None, use_dbref=None)
```


 > Returns an Object matching a search string/condition

 > Perform a standard object search in the database, handling
 > multiple results and lack thereof gracefully. By default, only
 > objects in the current `location` of `self` or its inventory are searched for.

#### Args:
 - **searchdata** (str or obj):  Primary search criterion. Will be matched
  against `object.key` (with `object.aliases` second) unless
  the keyword attribute_name specifies otherwise.
  **Special strings:**
  - `#<num>`: search by unique dbref. This is always
  a global search.
  - `me,self`: self-reference to this object
  - `<num>-<string>` - can be used to differentiate
  between multiple same-named matches
 - **global_search** (bool):  Search all objects globally. This is overruled
  by `location` keyword.
 - **use_nicks** (bool):  Use nickname-replace (nicktype "object") on `searchdata`.
 - **typeclass** (str or Typeclass, or list of either):  Limit search only
  to `Objects` with this typeclass. May be a list of typeclasses
  for a broader search.
 - **location** (Object or list):  Specify a location or multiple locations
  to search. Note that this is used to query the *contents* of a
  location and will not match for the location itself -
  if you want that, don't set this or use `candidates` to specify
  exactly which objects should be searched.
 - **attribute_name** (str):  Define which property to search. If set, no
  key+alias search will be performed. This can be used
  to search database fields (db_ will be automatically
  prepended), and if that fails, it will try to return
  objects having Attributes with this name and value
  equal to searchdata. A special use is to search for
  "key" here if you want to do a key-search without
  including aliases.
 - **quiet** (bool):  don't display default error messages - this tells the
  search method that the user wants to handle all errors
  themselves. It also changes the return value type, see
  below.
 - **exact** (bool):  if unset (default) - prefers to match to beginning of
  string rather than not matching at all. If set, requires
  exact matching of entire string.
 - **candidates** (list of objects):  this is an optional custom list of objects
  to search (filter) between. It is ignored if `global_search`
  is given. If not set, this list will automatically be defined
  to include the location, the contents of location and the
  caller's contents (inventory).
 - **nofound_string** (str):   optional custom string for not-found error message.
 - **multimatch_string** (str):  optional custom string for multimatch error header.
 - **use_dbref** (bool or None, optional):  if True/False, active/deactivate the use of
  #dbref as valid global search arguments. If None, check against a permission
  ('Builder' by default).

#### Returns:
 - **match** (Object, None or list):  will return an Object/None if `quiet=False`,
  otherwise it will return a list of 0, 1 or more matches.

#### Notes:
To find Accounts, use eg. `evennia.account_search`. If
`quiet=False`, error messages will be handled by
`settings.SEARCH_AT_RESULT` and echoed automatically (on
error, return will be `None`). If `quiet=True`, the error
messaging is assumed to be handled by the caller.

### DefaultObject.search_account
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L465)]

```python
search_account(self, searchdata, quiet=False)
```


 > Simple shortcut wrapper to search for accounts, not characters.

#### Args:
 - **searchdata** (str):  Search criterion - the key or dbref of the account
  to search for. If this is "here" or "me", search
  for the account connected to this object.
 - **quiet** (bool):  Returns the results as a list rather than
  echo eventual standard error messages. Default `False`.

#### Returns:
 - **result** (Account, None or list):  Just what is returned depends on
  the `quiet` setting:
  - `quiet=True`: No match or multumatch auto-echoes errors
  to self.msg, then returns `None`. The esults are passed
  through `settings.SEARCH_AT_RESULT` and
  `settings.SEARCH_AT_MULTIMATCH_INPUT`. If there is a
  unique match, this will be returned.
  - `quiet=True`: No automatic error messaging is done, and
  what is returned is always a list with 0, 1 or more
  matching Accounts.



-------------------

## DefaultRoom
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2084)]


 > This is the base room object. It's just like any Object except its
 > location is always `None`.


#### DefaultRoom.account
 
 > A wrapper for getting database field `db_account`.

#### DefaultRoom.cmdset_storage
 
 > getter

#### DefaultRoom.contents
 
 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### DefaultRoom.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### DefaultRoom.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultRoom.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### DefaultRoom.dbref
 
 > Returns the object's dbref on the form #NN.

#### DefaultRoom.destination
 
 > A wrapper for getting database field `db_destination`.

#### DefaultRoom.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### DefaultRoom.has_account
 
 > Convenience property for checking if an active account is
 > currently connected to this object.

#### DefaultRoom.home
 
 > A wrapper for getting database field `db_home`.

#### DefaultRoom.is_connected
 


#### DefaultRoom.is_superuser
 
 > Check if user has an account, and if so, if it is a superuser.

#### DefaultRoom.key
 


#### DefaultRoom.location
 
 > Get location

#### DefaultRoom.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### DefaultRoom.name
 


#### DefaultRoom.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### DefaultRoom.pk
 


#### DefaultRoom.sessid
 
 > A wrapper for getting database field `db_sessid`.

#### DefaultRoom.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### DefaultRoom.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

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




#### DefaultRoom.cmdset
 *Handler*
#### DefaultRoom.nicks
 *Handler*
#### DefaultRoom.scripts
 *Handler*
#### DefaultRoom.sessions
 *Handler*

### DefaultRoom.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1007)]

```python
access(self, accessing_obj, access_type="read", default=False, \
    no_superuser_bypass=False, **kwargs)
```


 > Determines if another object has permission to access this object
 > in whatever way.

#### Args:
 - **accessing_obj** (Object):  Object trying to access this one.
 - **access_type** (str, optional):  Type of access sought.
 - **default** (bool, optional):  What to return if no lock of access_type was found.
 - **no_superuser_bypass** (bool, optional):  If `True`, don't skip
  lock check for superuser (be careful with this one).

#### Kwargs:
Passed on to the at_access hook along with the result of the access check.

### DefaultRoom.announce_move_from
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1299)]

```python
announce_move_from(self, destination, msg=None, mapping=None, **kwargs)
```


 > Called if the move is to be announced. This is
 > called while we are still standing in the old
 > location.

#### Args:
 - **destination** (Object):  The place we are going to.
 - **msg** (str, optional):  a replacement message.
 - **mapping** (dict, optional):  additional mapping objects.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

 > You can override this method and call its parent with a
 > message to simply change the default message.  In the string,
 > you can use the following as mappings (between braces):
 - **object**:  the object which is moving.
 - **exit**:  the exit from which the object is moving (if found).
 - **origin**:  the location of the object before the move.
 - **destination**:  the location of the object after moving.

### DefaultRoom.announce_move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1342)]

```python
announce_move_to(self, source_location, msg=None, mapping=None, **kwargs)
```


 > Called after the move if the move was not quiet. At this point
 > we are standing in the new location.

#### Args:
 - **source_location** (Object):  The place we came from
 - **msg** (str, optional):  the replacement message if location.
 - **mapping** (dict, optional):  additional mapping objects.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
You can override this method and call its parent with a
message to simply change the default message.  In the string,
you can use the following as mappings (between braces):
 - **object**:  the object which is moving.
 - **exit**:  the exit from which the object is moving (if found).
 - **origin**:  the location of the object before the move.
 - **destination**:  the location of the object after moving.

### DefaultRoom.at_access
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1256)]

```python
at_access(self, result, accessing_obj, access_type, **kwargs)
```


 > This is called with the result of an access call, along with
 > any kwargs used for that call. The return of this method does
 > not affect the result of the lock check. It can be used e.g. to
 > customize error messages in a central location or other effects
 > based on the access result.

#### Args:
 - **result** (bool):  The outcome of the access call.
 - **accessing_obj** (Object or Account):  The entity trying to gain access.
 - **access_type** (str):  The type of access that was requested.

#### Kwargs:
Not used by default, added for possible expandability in a
game.

### DefaultRoom.at_after_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1398)]

```python
at_after_move(self, source_location, **kwargs)
```


 > Called after move has completed, regardless of quiet mode or
 > not.  Allows changes to the object due to the location it is
 > now in.

#### Args:
 - **source_location** (Object):  Wwhere we came from. This may be `None`.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultRoom.at_after_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1458)]

```python
at_after_traverse(self, traversing_object, source_location, **kwargs)
```


 > Called just after an object successfully used this object to
 > traverse to another object (i.e. this object is a type of
 > Exit)

#### Args:
 - **traversing_object** (Object):  The object traversing us.
 - **source_location** (Object):  Where `traversing_object` came from.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
The target location should normally be available as `self.destination`.

### DefaultRoom.at_before_drop
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1711)]

```python
at_before_drop(self, dropper, **kwargs)
```


 > Called by the default `drop` command before this object has been
 > dropped.

#### Args:
 - **dropper** (Object):  The object which will drop this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shoulddrop** (bool):  If the object should be dropped or not.

#### Notes:
If this method returns False/None, the dropping is cancelled
before it is even started.

### DefaultRoom.at_before_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1636)]

```python
at_before_get(self, getter, **kwargs)
```


 > Called by the default `get` command before this object has been
 > picked up.

#### Args:
 - **getter** (Object):  The object about to get this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shouldget** (bool):  If the object should be gotten or not.

#### Notes:
If this method returns False/None, the getting is cancelled
before it is even started.

### DefaultRoom.at_before_give
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1672)]

```python
at_before_give(self, giver, getter, **kwargs)
```


 > Called by the default `give` command before this object has been
 > given.

#### Args:
 - **giver** (Object):  The object about to give this object.
 - **getter** (Object):  The object about to get this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shouldgive** (bool):  If the object should be given or not.

#### Notes:
If this method returns False/None, the giving is cancelled
before it is even started.

### DefaultRoom.at_before_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1278)]

```python
at_before_move(self, destination, **kwargs)
```


 > Called just before starting to move this object to
 > destination.

#### Args:
 - **destination** (Object):  The object we are moving to
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **shouldmove** (bool):  If we should move or not.

#### Notes:
If this method returns False/None, the move is cancelled
before it is even started.

### DefaultRoom.at_before_say
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1748)]

```python
at_before_say(self, message, **kwargs)
```


 > Before the object says something.

 > This hook is by default used by the 'say' and 'whisper'
 > commands as used by this command it is called before the text
 > is said/whispered and can be used to customize the outgoing
 > text from the object. Returning `None` aborts the command.

#### Args:
 - **message** (str):  The suggested say/whisper text spoken by self.
#### Kwargs:
 - **whisper** (bool):  If True, this is a whisper rather than
  a say. This is sent by the whisper command by default.
  Other verbal commands could use this hook in similar
  ways.
 - **receivers** (Object or iterable):  If set, this is the target or targets for the say/whisper.

#### Returns:
 - **message** (str):  The (possibly modified) text to be spoken.

### DefaultRoom.at_cmdset_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1160)]

```python
at_cmdset_get(self, **kwargs)
```


 > Called just before cmdsets on this object are requested by the
 > command handler. If changes need to be done on the fly to the
 > cmdset before passing them on to the cmdhandler, this is the
 > place to do it. This is called also if the object currently
 > have no cmdsets.

#### Kwargs:
 - **caller** (Session, Object or Account):  The caller requesting
  this cmdset.

### DefaultRoom.at_desc
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1624)]

```python
at_desc(self, looker=None, **kwargs)
```


 > This is called whenever someone looks at this object.

#### Args:
 - **looker** (Object, optional):  The object requesting the description.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultRoom.at_drop
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1731)]

```python
at_drop(self, dropper, **kwargs)
```


 > Called by the default `drop` command when this object has been
 > dropped.

#### Args:
 - **dropper** (Object):  The object which just dropped this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
This hook cannot stop the drop from happening. Use
permissions or the at_before_drop() hook for that.

### DefaultRoom.at_failed_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1475)]

```python
at_failed_traverse(self, traversing_object, **kwargs)
```


 > This is called if an object fails to traverse this object for
 > some reason.

#### Args:
 - **traversing_object** (Object):  The object that failed traversing us.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
Using the default exits, this hook will not be called if an
Attribute `err_traverse` is defined - this will in that case be
read for an error string instead.

### DefaultRoom.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1032)]

```python
at_first_save(self)
```


 > This is called by the typeclass system whenever an instance of
 > this class is saved for the first time. It is a generic hook
 > for calling the startup hooks for the various game entities.
 > When overloading you generally don't overload this but
 > overload the hooks called by this method.

### DefaultRoom.at_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1655)]

```python
at_get(self, getter, **kwargs)
```


 > Called by the default `get` command when this object has been
 > picked up.

#### Args:
 - **getter** (Object):  The object getting this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
This hook cannot stop the pickup from happening. Use
permissions or the at_before_get() hook for that.

### DefaultRoom.at_give
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1693)]

```python
at_give(self, giver, getter, **kwargs)
```


 > Called by the default `give` command when this object has been
 > given.

#### Args:
 - **giver** (Object):  The object giving this object.
 - **getter** (Object):  The object getting this object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Notes:
This hook cannot stop the give from happening. Use
permissions or the at_before_give() hook for that.

### DefaultRoom.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1149)]

```python
at_init(self)
```


 > This is always called whenever this object is initiated --
 > that is, whenever it its typeclass is cached from memory. This
 > happens on-demand first time the object is used or activated
 > in some way after being created but also after each server
 > restart or reload.

### DefaultRoom.at_look
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1592)]

```python
at_look(self, target, **kwargs)
```


 > Called when this object performs a look. It allows to
 > customize just what this means. It will not itself
 > send any data.

#### Args:
 - **target** (Object):  The target being looked at. This is
  commonly an object or the current location. It will
  be checked for the "view" type access.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **lookstring** (str):  A ready-processed look string
  potentially ready to return to the looker.

### DefaultRoom.at_msg_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1493)]

```python
at_msg_receive(self, text=None, from_obj=None, **kwargs)
```


 > This hook is called whenever someone sends a message to this
 > object using the `msg` method.

 > Note that from_obj may be None if the sender did not include
 > itself as an argument to the obj.msg() call - so you have to
 > check for this. .

 > Consider this a pre-processing method before msg is passed on
 > to the user session. If this method returns False, the msg
 > will not be passed on.

#### Args:
 - **text** (str, optional):  The message received.
 - **from_obj** (any, optional):  The object sending the message.

#### Kwargs:
This includes any keywords sent to the `msg` method.

#### Returns:
 - **receive** (bool):  If this message should be received.

#### Notes:
If this method returns False, the `msg` operation
will abort without sending the message.

### DefaultRoom.at_msg_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1523)]

```python
at_msg_send(self, text=None, to_obj=None, **kwargs)
```


 > This is a hook that is called when *this* object sends a
 > message to another object with `obj.msg(text, to_obj=obj)`.

#### Args:
 - **text** (str, optional):  Text to send.
 - **to_obj** (any, optional):  The object to send to.

#### Kwargs:
Keywords passed from msg()

#### Notes:
Since this method is executed by `from_obj`, if no `from_obj`
was passed to `DefaultCharacter.msg` this hook will never
get called.

### DefaultRoom.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1132)]

```python
at_object_creation(self)
```


 > Called once, when this object is first created. This is the
 > normal hook to overload for most object types.

### DefaultRoom.at_object_delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1140)]

```python
at_object_delete(self)
```


 > Called just before the database object is permanently
 > delete()d from the database. If this method returns False,
 > deletion is aborted.

### DefaultRoom.at_object_leave
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1412)]

```python
at_object_leave(self, moved_obj, target_location, **kwargs)
```


 > Called just before an object leaves from inside this object

#### Args:
 - **moved_obj** (Object):  The object leaving
 - **target_location** (Object):  Where `moved_obj` is going.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultRoom.at_object_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1425)]

```python
at_object_receive(self, moved_obj, source_location, **kwargs)
```


 > Called after an object has been moved into this object.

#### Args:
 - **moved_obj** (Object):  The object moved into this one
 - **source_location** (Object):  Where `moved_object` came from.
  Note that this could be `None`.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultRoom.at_post_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1189)]

```python
at_post_puppet(self, **kwargs)
```


 > Called just after puppeting has been completed and all
 > Account<->Object links have been established.

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).
#### Note:
  You can use `self.account` and `self.sessions.get()` to get
  account and sessions at this point; the last entry in the
  list from `self.sessions.get()` is the latest Session
  puppeting this Object.

### DefaultRoom.at_post_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1223)]

```python
at_post_unpuppet(self, account, session=None, **kwargs)
```


 > Called just after the Account successfully disconnected from
 > this object, severing all connections.

#### Args:
 - **account** (Account):  The account object that just disconnected
  from this object.
 - **session** (Session):  Session id controlling the connection that
  just disconnected.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultRoom.at_pre_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1175)]

```python
at_pre_puppet(self, account, session=None, **kwargs)
```


 > Called just before an Account connects to this object to puppet
 > it.

#### Args:
 - **account** (Account):  This is the connecting account.
 - **session** (Session):  Session controlling the connection.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultRoom.at_pre_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1206)]

```python
at_pre_unpuppet(self, **kwargs)
```


 > Called just before beginning to un-connect a puppeting from
 > this Account.

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).
#### Note:
  You can use `self.account` and `self.sessions.get()` to get
  account and sessions at this point; the last entry in the
  list from `self.sessions.get()` is the latest Session
  puppeting this Object.

### DefaultRoom.at_say
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1772)]

```python
at_say(self, message, msg_self=None, msg_location=None, receivers=None, \
    msg_receivers=None, **kwargs)
```


 > Display the actual say (or whisper) of self.

 > This hook should display the actual say/whisper of the object in its
 > location.  It should both alert the object (self) and its
 > location that some text is spoken.  The overriding of messages or
 > `mapping` allows for simple customization of the hook without
 > re-writing it completely.

#### Args:
 - **message** (str):  The message to convey.
 - **msg_self** (bool or str, optional):  If boolean True, echo `message` to self. If a string,
  return that message. If False or unset, don't echo to self.
 - **msg_location** (str, optional):  The message to echo to self's location.
 - **receivers** (Object or iterable, optional):  An eventual receiver or receivers of the message
  (by default only used by whispers).
 - **msg_receivers** (str):  Specific message to pass to the receiver(s). This will parsed
  with the {receiver} placeholder replaced with the given receiver.
#### Kwargs:
 - **whisper** (bool):  If this is a whisper rather than a say. Kwargs
  can be used by other verbal commands in a similar way.
 - **mapping** (dict):  Pass an additional mapping to the message.

#### Notes:


Messages can contain {} markers. These are substituted against the values
passed in the `mapping` argument.

  msg_self = 'You say: "{speech}"'
  msg_location = '{object} says: "{speech}"'
  msg_receivers = '{object} whispers: "{speech}"'

Supported markers by default:
  {self}: text to self-reference with (default 'You')
  {speech}: the text spoken/whispered by self.
  {object}: the object speaking.
  {receiver}: replaced with a single receiver only for strings meant for a specific
  receiver (otherwise 'None').
  {all_receivers}: comma-separated list of all receivers,
  if more than one, otherwise same as receiver
  {location}: the location where object is.

### DefaultRoom.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1239)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DefaultRoom.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1248)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DefaultRoom.at_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1439)]

```python
at_traverse(self, traversing_object, target_location, **kwargs)
```


 > This hook is responsible for handling the actual traversal,
 > normally by calling
 > `traversing_object.move_to(target_location)`. It is normally
 > only implemented by Exit objects. If it returns False (usually
 > because `move_to` returned False), `at_after_traverse` below
 > should not be called and instead `at_failed_traverse` should be
 > called.

#### Args:
 - **traversing_object** (Object):  Object traversing us.
 - **target_location** (Object):  Where target is going.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultRoom.basetype_posthook_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1120)]

```python
basetype_posthook_setup(self)
```


 > Called once, after basetype_setup and at_object_creation. This
 > should generally not be overloaded unless you are redefining
 > how a room/exit/object works. It allows for basetype-like
 > setup after the object is created. An example of this is
 > EXITs, who need to know keys, aliases, locks etc to set up
 > their exit-cmdsets.

### DefaultRoom.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2156)]

```python
basetype_setup(self)
```


 > Simple room setup setting locks to make sure the room
 > cannot be picked up.

### DefaultRoom.clear_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L823)]

```python
clear_contents(self)
```


 > Moves all objects (accounts/things) to their home location or
 > to default home.

### DefaultRoom.clear_exits
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L813)]

```python
clear_exits(self)
```


 > Destroys all of the exits and any exits pointing to this
 > object as a destination.

### DefaultRoom.contents_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L245)]

```python
contents_get(self, exclude=None)
```


 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

#### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

#### Returns:
 - **contents** (list):  List of contents of this Object.

#### Notes:
Also available as the `contents` property.

### DefaultRoom.copy
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L928)]

```python
copy(self, new_key=None)
```


 > Makes an identical copy of this object, identical except for a
 > new dbref in the database. If you want to customize the copy
 > by changing some settings, use ObjectDB.object.copy_object()
 > directly.

#### Args:
 - **new_key** (string):  New key/name of copied object. If new_key is not
  specified, the copy will be named <old_key>_copy by default.
#### Returns:
 - **copy** (Object):  A copy of this object.

### DefaultRoom.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2095)]

```python
create(cls, key, account, **kwargs)
```


 > Creates a basic Room with default parameters, unless otherwise
 > specified or extended.

 > Provides a friendlier interface to the utils.create_object() function.

#### Args:
 - **key** (str):  Name of the new Room.
 - **account** (obj):  Account to associate this Room with.

#### Kwargs:
 - **description** (str):  Brief description for this object.
 - **ip** (str):  IP address of creator (for object auditing).

#### Returns:
 - **room** (Object):  A newly created Room of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.

### DefaultRoom.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L956)]

```python
delete(self)
```


 > Deletes this object.  Before deletion, this method makes sure
 > to move all contained objects to their respective home
 > locations, as well as clean up all exits to/from the object.

#### Returns:
 - **noerror** (bool):  Returns whether or not the delete completed
  successfully or not.

### DefaultRoom.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L500)]

```python
execute_cmd(self, raw_string, session=None, **kwargs)
```


 > Do something as this object. This is never called normally,
 > it's only used when wanting specifically to let an object be
 > the caller of a command. It makes use of nicks of eventual
 > connected accounts as well.

#### Args:
 - **raw_string** (string):  Raw command input
 - **session** (Session, optional):  Session to
  return results to

#### Kwargs:
Other keyword arguments will be added to the found command
object instace as variables before it executes.  This is
unused by default Evennia but may be used to set flags and
change operating paramaters for commands at run-time.

#### Returns:
 - **defer** (Deferred):  This is an asynchronous Twisted object that
  will not fire until the command has actually finished
  executing. To overload this one needs to attach
  callback functions to it, with addCallback(function).
  This function will be called with an eventual return
  value from the command execution. This return is not
  used at all by Evennia by default, but might be useful
  for coders intending to implement some sort of nested
  command structure.

### DefaultRoom.for_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L595)]

```python
for_contents(self, func, exclude=None, **kwargs)
```


 > Runs a function on every object contained within this one.

#### Args:
 - **func** (callable):  Function to call. This must have the
  formal call sign func(obj, **kwargs), where obj is the
  object currently being processed and `**kwargs` are
  passed on from the call to `for_contents`.
 - **exclude** (list, optional):  A list of object not to call the
  function on.

#### Kwargs:
Keyword arguments will be passed to the function for all objects.

### DefaultRoom.get_display_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L277)]

```python
get_display_name(self, looker, **kwargs)
```


 > Displays the name of the object in a viewer-aware manner.

#### Args:
 - **looker** (TypedObject):  The object or account that is looking
  at/getting inforamtion for this object.

#### Returns:
 - **name** (str):  A string containing the name of the object,
  including the DBREF if this user is privileged to control
  said object.

#### Notes:
This function could be extended to change how object names
appear to users in character, but be wary. This function
does not change an object's keys or aliases when
searching, and is expected to produce something useful for
builders.

### DefaultRoom.get_numbered_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L302)]

```python
get_numbered_name(self, count, looker, **kwargs)
```


 > Return the numbered (singular, plural) forms of this object's key. This is by default called
 > by return_appearance and is used for grouping multiple same-named of this object. Note that
 > this will be called on *every* member of a group even though the plural name will be only
 > shown once. Also the singular display version, such as 'an apple', 'a tree' is determined
 > from this method.

#### Args:
 - **count** (int):  Number of objects of this type
 - **looker** (Object):  Onlooker. Not used by default.
#### Kwargs:
 - **key** (str):  Optional key to pluralize, if given, use this instead of the object's key.
#### Returns:
 - **singular** (str):  The singular form to display.
 - **plural** (str):  The determined plural form of the key, including the count.

### DefaultRoom.move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L683)]

```python
move_to(self, destination, quiet=False, emit_to_obj=None, \
    use_destination=True, to_none=False, move_hooks=True, **kwargs)
```


 > Moves this object to a new location.

#### Args:
 - **destination** (Object):  Reference to the object to move to. This
  can also be an exit object, in which case the
  destination property is used as destination.
 - **quiet** (bool):  If true, turn off the calling of the emit hooks
  (announce_move_to/from etc)
 - **emit_to_obj** (Object):  object to receive error messages
 - **use_destination** (bool):  Default is for objects to use the "destination"
  property of destinations as the target to move to. Turning off this
  keyword allows objects to move "inside" exit objects.
 - **to_none** (bool):  Allow destination to be None. Note that no hooks are run when
  moving to a None location. If you want to run hooks, run them manually
  (and make sure they can manage None locations).
 - **move_hooks** (bool):  If False, turn off the calling of move-related hooks
  (at_before/after_move etc) with quiet=True, this is as quiet a move
  as can be done.

#### Kwargs:
Passed on to announce_move_to and announce_move_from hooks.

#### Returns:
 - **result** (bool):  True/False depending on if there were problems with the move.
  This method may also return various error messages to the
  `emit_to_obj`.

#### Notes:
No access checks are done in this method, these should be handled before
calling `move_to`.

The `DefaultObject` hooks called (if `move_hooks=True`) are, in order:

  1. `self.at_before_move(destination)` (if this returns False, move is aborted)
  2. `source_location.at_object_leave(self, destination)`
  3. `self.announce_move_from(destination)`
  4. (move happens here)
  5. `self.announce_move_to(source_location)`
  6. `destination.at_object_receive(self, source_location)`
  7. `self.at_after_move(source_location)`

### DefaultRoom.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L536)]

```python
msg(self, text=None, from_obj=None, session=None, options=None, **kwargs)
```


 > Emits something to a session attached to the object.

#### Args:
 - **text** (str or tuple, optional):  The message to send. This
  is treated internally like any send-command, so its
  value can be a tuple if sending multiple arguments to
  the `text` oob command.
 - **from_obj** (obj or list, optional):  object that is sending. If
  given, at_msg_send will be called. This value will be
  passed on to the protocol. If iterable, will execute hook
  on all entities in it.
 - **session** (Session or list, optional):  Session or list of
  Sessions to relay data to, if any. If set, will force send
  to these sessions. If unset, who receives the message
  depends on the MULTISESSION_MODE.
 - **options** (dict, optional):  Message-specific option-value
  pairs. These will be applied at the protocol level.
#### Kwargs:
 - **any** (string or tuples):  All kwarg keys not listed above
  will be treated as send-command names and their arguments
  (which can be a string or a tuple).

#### Notes:
`at_msg_receive` will be called on this Object.
All extra kwargs will be passed on to the protocol.

### DefaultRoom.msg_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L617)]

```python
msg_contents(self, text=None, exclude=None, from_obj=None, mapping=None, \
    **kwargs)
```


 > Emits a message to all objects inside this object.

#### Args:
 - **text** (str or tuple):  Message to send. If a tuple, this should be
  on the valid OOB outmessage form `(message, {kwargs})`,
  where kwargs are optional data passed to the `text`
  outputfunc.
 - **exclude** (list, optional):  A list of objects not to send to.
 - **from_obj** (Object, optional):  An object designated as the
  "sender" of the message. See `DefaultObject.msg()` for
  more info.
 - **mapping** (dict, optional):  A mapping of formatting keys
  `{"key":<object>, "key2":<object2>,...}. The keys
  must match `{key}` markers in the `text` if this is a string or
  in the internal `message` if `text` is a tuple. These
  formatting statements will be
  replaced by the return of `<object>.get_display_name(looker)`
  for every looker in contents that receives the
  message. This allows for every object to potentially
  get its own customized string.
#### Kwargs:
Keyword arguments will be passed on to `obj.msg()` for all
messaged objects.

#### Notes:
The `mapping` argument is required if `message` contains
{}-style format syntax. The keys of `mapping` should match
named format tokens, and its values will have their
`get_display_name()` function called for  each object in
the room before substitution. If an item in the mapping does
not have `get_display_name()`, its string value will be used.

#### Example:
Say Char is a Character object and Npc is an NPC object:

char.location.msg_contents(
  "{attacker} kicks {defender}",
  mapping=dict(attacker=char, defender=npc), exclude=(char, npc))

This will result in everyone in the room seeing 'Char kicks NPC'
where everyone may potentially see different results for Char and Npc
depending on the results of `char.get_display_name(looker)` and
`npc.get_display_name(looker)` for each particular onlooker

### DefaultRoom.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1545)]

```python
return_appearance(self, looker, **kwargs)
```


 > This formats a description. It is the hook a 'look' command
 > should call.

#### Args:
 - **looker** (Object):  Object doing the looking.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultRoom.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L333)]

```python
search(self, searchdata, global_search=False, use_nicks=True, \
    typeclass=None, location=None, attribute_name=None, quiet=False, \
    exact=False, candidates=None, nofound_string=None, \
    multimatch_string=None, use_dbref=None)
```


 > Returns an Object matching a search string/condition

 > Perform a standard object search in the database, handling
 > multiple results and lack thereof gracefully. By default, only
 > objects in the current `location` of `self` or its inventory are searched for.

#### Args:
 - **searchdata** (str or obj):  Primary search criterion. Will be matched
  against `object.key` (with `object.aliases` second) unless
  the keyword attribute_name specifies otherwise.
  **Special strings:**
  - `#<num>`: search by unique dbref. This is always
  a global search.
  - `me,self`: self-reference to this object
  - `<num>-<string>` - can be used to differentiate
  between multiple same-named matches
 - **global_search** (bool):  Search all objects globally. This is overruled
  by `location` keyword.
 - **use_nicks** (bool):  Use nickname-replace (nicktype "object") on `searchdata`.
 - **typeclass** (str or Typeclass, or list of either):  Limit search only
  to `Objects` with this typeclass. May be a list of typeclasses
  for a broader search.
 - **location** (Object or list):  Specify a location or multiple locations
  to search. Note that this is used to query the *contents* of a
  location and will not match for the location itself -
  if you want that, don't set this or use `candidates` to specify
  exactly which objects should be searched.
 - **attribute_name** (str):  Define which property to search. If set, no
  key+alias search will be performed. This can be used
  to search database fields (db_ will be automatically
  prepended), and if that fails, it will try to return
  objects having Attributes with this name and value
  equal to searchdata. A special use is to search for
  "key" here if you want to do a key-search without
  including aliases.
 - **quiet** (bool):  don't display default error messages - this tells the
  search method that the user wants to handle all errors
  themselves. It also changes the return value type, see
  below.
 - **exact** (bool):  if unset (default) - prefers to match to beginning of
  string rather than not matching at all. If set, requires
  exact matching of entire string.
 - **candidates** (list of objects):  this is an optional custom list of objects
  to search (filter) between. It is ignored if `global_search`
  is given. If not set, this list will automatically be defined
  to include the location, the contents of location and the
  caller's contents (inventory).
 - **nofound_string** (str):   optional custom string for not-found error message.
 - **multimatch_string** (str):  optional custom string for multimatch error header.
 - **use_dbref** (bool or None, optional):  if True/False, active/deactivate the use of
  #dbref as valid global search arguments. If None, check against a permission
  ('Builder' by default).

#### Returns:
 - **match** (Object, None or list):  will return an Object/None if `quiet=False`,
  otherwise it will return a list of 0, 1 or more matches.

#### Notes:
To find Accounts, use eg. `evennia.account_search`. If
`quiet=False`, error messages will be handled by
`settings.SEARCH_AT_RESULT` and echoed automatically (on
error, return will be `None`). If `quiet=True`, the error
messaging is assumed to be handled by the caller.

### DefaultRoom.search_account
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L465)]

```python
search_account(self, searchdata, quiet=False)
```


 > Simple shortcut wrapper to search for accounts, not characters.

#### Args:
 - **searchdata** (str):  Search criterion - the key or dbref of the account
  to search for. If this is "here" or "me", search
  for the account connected to this object.
 - **quiet** (bool):  Returns the results as a list rather than
  echo eventual standard error messages. Default `False`.

#### Returns:
 - **result** (Account, None or list):  Just what is returned depends on
  the `quiet` setting:
  - `quiet=True`: No match or multumatch auto-echoes errors
  to self.msg, then returns `None`. The esults are passed
  through `settings.SEARCH_AT_RESULT` and
  `settings.SEARCH_AT_MULTIMATCH_INPUT`. If there is a
  unique match, this will be returned.
  - `quiet=True`: No automatic error messaging is done, and
  what is returned is always a list with 0, 1 or more
  matching Accounts.



-------------------

## ExitCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2173)]


 > This is a command that simply cause the caller to traverse
 > the object it is attached to.



### ExitCommand.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### ExitCommand.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2181)]

```python
func(self)
```


 > Default exit traverse if no syscommand is defined.

### ExitCommand.get_extra_info
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2198)]

```python
get_extra_info(self, caller, **kwargs)
```


 > Shows a bit of information on where the exit leads.

#### Args:
 - **caller** (Object):  The object (usually a character) that entered an ambiguous command.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
A string with identifying information to disambiguate the command, conventionally with a preceding space.



-------------------

## ObjectSessionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L44)]


 > Handles the get/setting of the sessid
 > comma-separated integer field



### ObjectSessionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L50)]

```python
__init__(self, obj)
```


 > Initializes the handler.

#### Args:
 - **obj** (Object):  The object on which the handler is defined.





### ObjectSessionHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L111)]

```python
add(self, session)
```


 > Add session to handler.

#### Args:
 - **session** (Session or int):  Session or session id to add.

#### Notes:
We will only add a session/sessid if this actually also exists
in the the core sessionhandler.

### ObjectSessionHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L101)]

```python
all(self)
```


 > Alias to get(), returning all sessions.

#### Returns:
 - **sessions** (list):  All sessions.

### ObjectSessionHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L158)]

```python
clear(self)
```


 > Clear all handled sessids.

### ObjectSessionHandler.count
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L167)]

```python
count(self)
```


 > Get amount of sessions connected.

#### Returns:
 - **sesslen** (int):  Number of sessions handled.

### ObjectSessionHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L73)]

```python
get(self, sessid=None)
```


 > Get the sessions linked to this Object.

#### Args:
 - **sessid** (int, optional):  A specific session id.

#### Returns:
 - **sessions** (list):  The sessions connected to this object. If `sessid` is given,
  this is a list of one (or zero) elements.

#### Notes:
Aliased to `self.all()`.

### ObjectSessionHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L139)]

```python
remove(self, session)
```


 > Remove session from handler.

#### Args:
 - **session** (Session or int):  Session or session id to remove.





