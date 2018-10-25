
**Source:** [evennia/comms/comms.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L0) | **[^up](evennia.comms)**

-------------------

Base typeclass for in-game Channels.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- [ChannelDBManager](evennia.comms.managers#channeldbmanager)
  - [ChannelManager](evennia.comms.managers#channelmanager)
- [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
  - [ChannelManager](evennia.comms.managers#channelmanager)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ChannelDB](evennia.comms.models#channeldb)
    - _**[DefaultChannel](evennia.comms.comms#defaultchannel)**_
- [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
  - [TypeclassBase](evennia.typeclasses.models#typeclassbase)
- newobject
  - [TempMsg](evennia.comms.models#tempmsg)

-------------------

*No functions found.*

-------------------

## DefaultChannel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L14)]


 *This is the base class for all Channel Comms. Inherit from this to*
 *create different types of communication channels.*


#### DefaultChannel.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DefaultChannel.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultChannel.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DefaultChannel.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DefaultChannel.key
 


#### DefaultChannel.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DefaultChannel.mutelist
 


#### DefaultChannel.name
 


#### DefaultChannel.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DefaultChannel.pk
 


#### DefaultChannel.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*

#### DefaultChannel.wholist
 



### DefaultChannel.`__init__`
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





### DefaultChannel.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L203)]

```python
access(self, accessing_obj, access_type="listen", default=False, \
    no_superuser_bypass=False, **kwargs)
```


 *Determines if another object has permission to access.*

#### Args:
 - **accessing_obj** (Object):  Object trying to access this one.
 - **access_type** (str, optional):  Type of access sought.
 - **default** (bool, optional):  What to return if no lock of access_type was found
 - **no_superuser_bypass** (bool, optional):  Turns off superuser
  lock bypass. Be careful with this one.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **return** (bool):  Result of lock check.

### DefaultChannel.at_channel_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L60)]

```python
at_channel_creation(self)
```


 *Called once, when the channel is first created.*

### DefaultChannel.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L22)]

```python
at_first_save(self)
```


 *Called by the typeclass system the very first time the channel*
 *is saved to the database. Generally, don't overload this but*
 *the hooks called by this method.*

### DefaultChannel.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L615)]

```python
at_init(self)
```


 *Hook method. This is always called whenever this channel is*
 *initiated -- that is, whenever it its typeclass is cached from*
 *memory. This happens on-demand first time the channel is used*
 *or activated in some way after being created but also after*
 *each server restart or reload.*

### DefaultChannel.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L50)]

```python
basetype_setup(self)
```




### DefaultChannel.channel_prefix
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L410)]

```python
channel_prefix(self, msg=None, emit=False, **kwargs)
```


 *Hook method. How the channel should prefix itself for users.*

#### Args:
 - **msg** (str, optional):  Prefix text
 - **emit** (bool, optional):  Switches to emit mode, which usually
  means to not prefix the channel's info.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **prefix** (str):  The created channel prefix.

### DefaultChannel.connect
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L146)]

```python
connect(self, subscriber, **kwargs)
```


 *Connect the user to this channel. This checks access.*

#### Args:
 - **subscriber** (Account or Object):  the entity to subscribe
  to this channel.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **success** (bool):  Whether or not the addition was
  successful.

### DefaultChannel.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L223)]

```python
create(cls, key, account=None, *args, **kwargs)
```


 *Creates a basic Channel with default parameters, unless otherwise*
 *specified or extended.*

 *Provides a friendlier interface to the utils.create_channel() function.*

#### Args:
 - **key** (str):  This must be unique.
 - **account** (Account):  Account to attribute this object to.

#### Kwargs:
 - **aliases** (list of str):  List of alternative (likely shorter) keynames.
 - **description** (str):  A description of the channel, for use in listings.
 - **locks** (str):  Lockstring.
 - **keep_log** (bool):  Log channel throughput.
 - **typeclass** (str or class):  The typeclass of the Channel (not
  often used).
 - **ip** (str):  IP address of creator (for object auditing).

#### Returns:
 - **channel** (Channel):  A newly created Channel.
 - **errors** (list):  A list of errors in string form, if any.


### DefaultChannel.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L267)]

```python
delete(self)
```


 *Deletes channel while also cleaning up channelhandler.*

### DefaultChannel.disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L176)]

```python
disconnect(self, subscriber, **kwargs)
```


 *Disconnect entity from this channel.*

#### Args:
 - **subscriber** (Account of Object):  the
  entity to disconnect.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **success** (bool):  Whether or not the removal was
  successful.

### DefaultChannel.distribute_message
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L303)]

```python
distribute_message(self, msgobj, online=False, **kwargs)
```


 *Method for grabbing all listeners that a message should be*
 *sent to on this channel, and sending them a message.*

#### Args:
 - **msgobj** (Msg or TempMsg):  Message to distribute.
 - **online** (bool):  Only send to receivers who are actually online
 - **** (not currently used): 
**kwargs (dict): Arbitrary, optional arguments for users
overriding the call (unused by default).

#### Notes:
This is also where logging happens, if enabled.

### DefaultChannel.format_external
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L481)]

```python
format_external(self, msgobj, senders, emit=False, **kwargs)
```


 *Hook method. Used for formatting external messages. This is*
 *needed as a separate operation because the senders of external*
 *messages may not be in-game objects/accounts, and so cannot*
 *have things like custom user preferences.*

#### Args:
 - **msgobj** (Msg or TempMsg):  The message to send.
 - **senders** (list):  Strings, one per sender.
 - **emit** (bool, optional):  A sender-agnostic message or not.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **transformed** (str):  A formatted string.

### DefaultChannel.format_message
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L504)]

```python
format_message(self, msgobj, emit=False, **kwargs)
```


 *Hook method. Formats a message body for display.*

#### Args:
 - **msgobj** (Msg or TempMsg):  The message object to send.
 - **emit** (bool, optional):  The message is agnostic of senders.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **transformed** (str):  The formatted message.

### DefaultChannel.format_senders
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L427)]

```python
format_senders(self, senders=None, **kwargs)
```


 *Hook method. Function used to format a list of sender names.*

#### Args:
 - **senders** (list):  Sender object names.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **formatted_list** (str):  The list of names formatted appropriately.

#### Notes:
This function exists separately so that external sources
can use it to format source names in the same manner as
normal object/account names.

### DefaultChannel.has_connection
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L69)]

```python
has_connection(self, subscriber)
```


 *Checks so this account is actually listening*
 *to this channel.*

#### Args:
 - **subscriber** (Account or Object):  Entity to check.

#### Returns:
 - **has_sub** (bool):  Whether the subscriber is subscribing to
  this channel or not.

#### Notes:
This will first try Account subscribers and only try Object
  if the Account fails.

### DefaultChannel.message_transform
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L278)]

```python
message_transform(self, msgobj, emit=False, prefix=True, \
    sender_strings=None, external=False, **kwargs)
```


 *Generates the formatted string sent to listeners on a channel.*

#### Args:
 - **msgobj** (Msg):  Message object to send.
 - **emit** (bool, optional):  In emit mode the message is not associated
  with a specific sender name.
 - **prefix** (bool, optional):  Prefix `msg` with a text given by `self.channel_prefix`.
 - **sender_strings** (list, optional):  Used by bots etc, one string per external sender.
 - **external** (bool, optional):  If this is an external sender or not.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultChannel.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L339)]

```python
msg(self, msgobj, header=None, senders=None, sender_strings=None, \
    keep_log=None, online=False, emit=False, external=False)
```


 *Send the given message to all accounts connected to channel. Note that*
 *no permission-checking is done here; it is assumed to have been*
 *done before calling this method. The optional keywords are not used if*
 *persistent is False.*

#### Args:
 - **msgobj** (Msg, TempMsg or str):  If a Msg/TempMsg, the remaining
  keywords will be ignored (since the Msg/TempMsg object already
  has all the data). If a string, this will either be sent as-is
  (if persistent=False) or it will be used together with `header`
  and `senders` keywords to create a Msg instance on the fly.
 - **header** (str, optional):  A header for building the message.
 - **senders** (Object, Account or list, optional):  Optional if persistent=False, used
  to build senders for the message.
 - **sender_strings** (list, optional):  Name strings of senders. Used for external
  connections where the sender is not an account or object.
  When this is defined, external will be assumed.
 - **keep_log** (bool or None, optional):  This allows to temporarily change the logging status of
  this channel message. If `None`, the Channel's `keep_log` Attribute will
  be used. If `True` or `False`, that logging status will be used for this
  message only (note that for unlogged channels, a `True` value here will
  create a new log file only for this message).
online (bool, optional) - If this is set true, only messages people who are
  online. Otherwise, messages all accounts connected. This can
  make things faster, but may not trigger listeners on accounts
  that are offline.
emit (bool, optional) - Signals to the message formatter that this message is
  not to be directly associated with a name.
 - **external** (bool, optional):  Treat this message as being
  agnostic of its sender.

#### Returns:
 - **success** (bool):  Returns `True` if message sending was
  successful, `False` otherwise.

### DefaultChannel.mute
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L109)]

```python
mute(self, subscriber, **kwargs)
```


 *Adds an entity to the list of muted subscribers.*
 *A muted subscriber will no longer see channel messages,*
 *but may use channel commands.*

#### Args:
 - **subscriber** (Object or Account):  Subscriber to mute.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultChannel.pose_transform
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L449)]

```python
pose_transform(self, msgobj, sender_string, **kwargs)
```


 *Hook method. Detects if the sender is posing, and modifies the*
 *message accordingly.*

#### Args:
 - **msgobj** (Msg or TempMsg):  The message to analyze for a pose.
 - **sender_string** (str):  The name of the sender/poser.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **string** (str):  A message that combines the `sender_string`
  component with `msg` in different ways depending on if a
  pose was performed or not (this must be analyzed by the
  hook).

### DefaultChannel.post_join_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L546)]

```python
post_join_channel(self, joiner, **kwargs)
```


 *Hook method. Runs right after an object or account joins a channel.*

#### Args:
 - **joiner** (object):  The joining object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultChannel.post_leave_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L574)]

```python
post_leave_channel(self, leaver, **kwargs)
```


 *Hook method. Runs right after an object or account leaves a channel.*

#### Args:
 - **leaver** (object):  The leaving object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultChannel.post_send_message
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L603)]

```python
post_send_message(self, msg, **kwargs)
```


 *Hook method. Run after a message is sent to the channel.*

#### Args:
 - **msg** (Msg or TempMsg):  Message sent.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultChannel.pre_join_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L530)]

```python
pre_join_channel(self, joiner, **kwargs)
```


 *Hook method. Runs right before a channel is joined. If this*
 *returns a false value, channel joining is aborted.*

#### Args:
 - **joiner** (object):  The joining object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **should_join** (bool):  If `False`, channel joining is aborted.

### DefaultChannel.pre_leave_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L558)]

```python
pre_leave_channel(self, leaver, **kwargs)
```


 *Hook method. Runs right before a user leaves a channel. If this returns a false*
 *value, leaving the channel will be aborted.*

#### Args:
 - **leaver** (object):  The leaving object.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **should_leave** (bool):  If `False`, channel parting is aborted.

### DefaultChannel.pre_send_message
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L586)]

```python
pre_send_message(self, msg, **kwargs)
```


 *Hook method.  Runs before a message is sent to the channel and*
 *should return the message object, after any transformations.*
 *If the message is to be discarded, return a false value.*

#### Args:
 - **msg** (Msg or TempMsg):  Message to send.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

#### Returns:
 - **result** (Msg, TempMsg or bool):  If False, abort send.

### DefaultChannel.tempmsg
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L396)]

```python
tempmsg(self, message, header=None, senders=None)
```


 *A wrapper for sending non-persistent messages.*

#### Args:
 - **message** (str):  Message to send.
 - **header** (str, optional):  Header of message to send.
 - **senders** (Object or list, optional):  Senders of message to send.

### DefaultChannel.unmute
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L128)]

```python
unmute(self, subscriber, **kwargs)
```


 *Removes an entity to the list of muted subscribers.  A muted subscriber will no longer see channel messages,*
 *but may use channel commands.*

#### Args:
 - **subscriber** (Object or Account):  The subscriber to unmute.
**kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).





