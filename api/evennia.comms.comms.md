
**Source:** [evennia/comms/comms.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L0) | **[^up](evennia.comms)**

-------------------

Default Typeclass for Comms.

See objects.objects for more information on Typeclassing.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [TempMsg](evennia.comms.models#tempmsg)
- [ChannelDBManager](evennia.comms.managers#channeldbmanager)
  - [ChannelManager](evennia.comms.managers#channelmanager)
- [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
  - [ChannelManager](evennia.comms.managers#channelmanager)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ChannelDB](evennia.comms.models#channeldb)
    - _**[DefaultChannel](evennia.comms.comms#defaultchannel)**_
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [Msg](evennia.comms.models#msg)
- [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
  - [TypeclassBase](evennia.typeclasses.models#typeclassbase)

-------------------

*No functions found.*

-------------------

## DefaultChannel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L14)]


 > This is the base class for all Comms. Inherit from this to create different
 > types of communication channels.


#### DefaultChannel.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### DefaultChannel.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultChannel.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### DefaultChannel.dbref
 
 > Returns the object's dbref on the form #NN.

#### DefaultChannel.key
 
 > A wrapper for getting database field `db_key`.

#### DefaultChannel.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### DefaultChannel.name
 


#### DefaultChannel.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### DefaultChannel.pk
 


#### DefaultChannel.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### DefaultChannel.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L199)]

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





### DefaultChannel.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L133)]

```python
access(self, accessing_obj, access_type="listen", default=False)
```


 > Determines if another object has permission to access.
 > accessing_obj - object trying to access this one
 > access_type - type of access sought
 > default - what to return if no lock of access_type was found

### DefaultChannel.at_channel_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L51)]

```python
at_channel_creation(self)
```


 > Called once, when the channel is first created.

### DefaultChannel.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L23)]

```python
at_first_save(self)
```


 > Called by the typeclass system the very first time the channel
 > is saved to the database. Generally, don't overload this but
 > the hooks called by this method.

### DefaultChannel.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L361)]

```python
at_init(self)
```


 > This is always called whenever this channel is initiated --
 > that is, whenever it its typeclass is cached from memory. This
 > happens on-demand first time the channel is used or activated
 > in some way after being created but also after each server
 > restart or reload.

### DefaultChannel.channel_prefix
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L247)]

```python
channel_prefix(self, msg=None, emit=False)
```


 > How the channel should prefix itself for users. Return a string.

### DefaultChannel.connect
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L84)]

```python
connect(self, subscriber)
```


 > Connect the user to this channel. This checks access.

#### Args:
 - **subscriber** (Player or Object):  the entity to subscribe
  to this channel.

#### Returns:
 - **success** (bool):  Whether or not the addition was
  successful.

### DefaultChannel.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L142)]

```python
delete(self)
```


 > Deletes channel while also cleaning up channelhandler

### DefaultChannel.disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L110)]

```python
disconnect(self, subscriber)
```


 > Disconnect entity from this channel.

#### Args:
 - **subscriber** (Player of Object):  the
  entity to disconnect.

#### Returns:
 - **success** (bool):  Whether or not the removal was
  successful.

### DefaultChannel.distribute_message
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L166)]

```python
distribute_message(self, msg, online=False)
```


 > Method for grabbing all listeners that a message should be
 > sent to on this channel, and sending them a message.

### DefaultChannel.format_external
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L284)]

```python
format_external(self, msg, senders, emit=False)
```


 > Used for formatting external messages. This is needed as a separate
 > operation because the senders of external messages may not be in-game
 > objects/players, and so cannot have things like custom user
 > preferences.

 > senders should be a list of strings, each containing a sender.
 > msg should contain the body of the message to be sent.

### DefaultChannel.format_message
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L301)]

```python
format_message(self, msg, emit=False)
```


 > Formats a message body for display.

 > If emit is True, it means the message is intended to be posted detached
 > from an identity.

### DefaultChannel.format_senders
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L254)]

```python
format_senders(self, senders=None)
```


 > Function used to format a list of sender names.

 > This function exists separately so that external sources can use
 > it to format source names in the same manner as normal object/player
 > names.

### DefaultChannel.has_connection
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L59)]

```python
has_connection(self, subscriber)
```


 > Checks so this player is actually listening
 > to this channel.

#### Args:
 - **subscriber** (Player or Object):  Entity to check.

#### Returns:
 - **has_sub** (bool):  Whether the subscriber is subscribing to
  this channel or not.

#### Notes:
This will first try Player subscribers and only try Object
  if the Player fails.

### DefaultChannel.message_transform
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L152)]

```python
message_transform(self, msg, emit=False, prefix=True, sender_strings=None, \
    external=False)
```


 > Generates the formatted string sent to listeners on a channel.

### DefaultChannel.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L180)]

```python
msg(self, msgobj, header=None, senders=None, sender_strings=None, \
    persistent=False, online=False, emit=False, external=False)
```


 > Send the given message to all players connected to channel. Note that
 > no permission-checking is done here; it is assumed to have been
 > done before calling this method. The optional keywords are not used if
 > persistent is False.

 > msgobj - a Msg/TempMsg instance or a message string. If one of the
  former, the remaining keywords will be ignored. If a string,
  this will either be sent as-is (if persistent=False) or it
  will be used together with header and senders keywords to
  create a Msg instance on the fly.
 > senders - an object, player or a list of objects or players.
  Optional if persistent=False.
 > sender_strings - Name strings of senders. Used for external
  connections where the sender is not a player or object. When
  this is defined, external will be assumed.
 > external - Treat this message agnostic of its sender.
 > persistent (default False) - ignored if msgobj is a Msg or TempMsg.
  If True, a Msg will be created, using header and senders
  keywords. If False, other keywords will be ignored.
 > online (bool) - If this is set true, only messages people who are
  online. Otherwise, messages all players connected. This can
  make things faster, but may not trigger listeners on players
  that are offline.
 > emit (bool) - Signals to the message formatter that this message is
  not to be directly associated with a name.

### DefaultChannel.pose_transform
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L266)]

```python
pose_transform(self, msg, sender_string)
```


 > Detects if the sender is posing, and modifies the message accordingly.

### DefaultChannel.post_join_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L327)]

```python
post_join_channel(self, joiner)
```


 > Run right after an object or player joins a channel.

### DefaultChannel.post_leave_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L340)]

```python
post_leave_channel(self, leaver)
```


 > Run right after an object or player leaves a channel.

### DefaultChannel.post_send_message
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L355)]

```python
post_send_message(self, msg)
```


 > Run after a message is sent to the channel.

### DefaultChannel.pre_join_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L320)]

```python
pre_join_channel(self, joiner)
```


 > Run right before a channel is joined. If this returns a false value,
 > channel joining is aborted.

### DefaultChannel.pre_leave_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L333)]

```python
pre_leave_channel(self, leaver)
```


 > Run right before a user leaves a channel. If this returns a false
 > value, leaving the channel will be aborted.

### DefaultChannel.pre_send_message
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L346)]

```python
pre_send_message(self, msg)
```


 > Run before a message is sent to the channel.

 > This should return the message object, after any transformations.
 > If the message is to be discarded, return a false value.

### DefaultChannel.tempmsg
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L238)]

```python
tempmsg(self, message, header=None, senders=None)
```


 > A wrapper for sending non-persistent messages.





