
**Source:** [evennia/comms/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L0) | **[^up](evennia.comms)**

-------------------

Models for the comsystem. The Commsystem is intended to be
used by Players (thematic IC communication is probably
best handled by custom commands instead).

The comm system could take the form of channels, but can also
be adopted for storing tells or in-game mail.

The comsystem's main component is the Message (Msg), which
carries the actual information between two parties.
Msgs are stored in the database and usually not
deleted.
A Msg always have one sender (a user), but can have
any number targets, both users and channels.

Channels are central objects that act as targets for
Msgs. Players can connect to channels by use of a
ChannelConnect object (this object is necessary to easily
be able to delete connections on the fly).

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - _**[SubscriptionHandler](evennia.comms.models#subscriptionhandler)**_
  - _**[TempMsg](evennia.comms.models#tempmsg)**_
  - [LockHandler](evennia.locks.lockhandler#lockhandler)
  - [lazy_property](evennia.utils.utils#lazy_property)
- date
  - datetime
- Model
  - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
    - _**[Msg](evennia.comms.models#msg)**_
    - [TypedObject](evennia.typeclasses.models#typedobject)
      - _**[ChannelDB](evennia.comms.models#channeldb)**_

-------------------

*No functions found.*

-------------------

## ChannelDB
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L451)]


 > This is the basis of a comm channel, only implementing
 > the very basics of distributing messages.

 > The Channel class defines the following properties:
  key - main name for channel
  desc - optional description of channel
  aliases - alternative names for the channel
  permissions - perm strings


#### ChannelDB.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### ChannelDB.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### ChannelDB.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### ChannelDB.dbref
 
 > Returns the object's dbref on the form #NN.

#### ChannelDB.key
 
 > A wrapper for getting database field `db_key`.

#### ChannelDB.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### ChannelDB.name
 


#### ChannelDB.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### ChannelDB.pk
 


#### ChannelDB.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### ChannelDB.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L213)]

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




#### ChannelDB.subscriptions
 *Handler*



-------------------

## Msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L45)]


 > A single message. This model describes all ooc messages
 > sent in-game, both to channels and between players.

 > The Msg class defines the following properties:
  sender - sender of message
  receivers - list of target objects for message
  channels - list of channels message was sent to
  message - the text being sent
  date_sent - time message was sent
  hide_from_sender - bool if message should be hidden from sender
  hide_from_receivers - list of receiver objects to hide message from
  hide_from_channels - list of channels objects to hide message from
  permissions - perm strings


#### Msg.channels
 
 > Getter. Allows for value = self.channels. Returns a list of channels.

#### Msg.date_sent
 
 > A wrapper for getting database field `db_date_sent`.

#### Msg.header
 
 > A wrapper for getting database field `db_header`.

#### Msg.hide_from
 
 > Getter. Allows for value = self.hide_from.
 > Returns 3 lists of players, objects and channels

#### Msg.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### Msg.message
 
 > A wrapper for getting database field `db_message`.

#### Msg.pk
 


#### Msg.receivers
 
 > Getter. Allows for value = self.receivers.
 > Returns three lists of receivers: players, objects and channels.

#### Msg.sender_external
 
 > A wrapper for getting database field `db_sender_external`.

#### Msg.senders
 
 > Getter. Allows for value = self.sender


### Msg.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L109)]

```python
__init__(self, *args, **kwargs)
```








### Msg.remove_receiver
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L212)]

```python
remove_receiver(self, receivers)
```


 > Remove a single receiver or a list of receivers

### Msg.remove_sender
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L162)]

```python
remove_sender(self, senders)
```


 > Remove a single sender or a list of senders



-------------------

## SubscriptionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L352)]


 > This handler manages subscriptions to the
 > channel and hides away which type of entity is
 > subscribing (Player or Object)



### SubscriptionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L358)]

```python
__init__(self, obj)
```


 > Initialize the handler

 > Attr:
 - **obj** (ChannelDB):  The channel the handler sits on.





### SubscriptionHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L389)]

```python
add(self, entity)
```


 > Subscribe an entity to this channel.

#### Args:
 - **entity** (Player, Object or list):  The entity or
  list of entities to subscribe to this channel.

#### Note:
No access-checking is done here, this must have
  been done before calling this method. Also
  no hooks will be called.

### SubscriptionHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L430)]

```python
all(self)
```


 > Get all subscriptions to this channel.

#### Returns:
 - **subscribers** (list):  The subscribers. This
  may be a mix of Players and Objects!

### SubscriptionHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L442)]

```python
clear(self)
```


 > Remove all subscribers from channel.

### SubscriptionHandler.has
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L368)]

```python
has(self, entity)
```


 > Check if the given entity subscribe to this channel

#### Args:
 - **entity** (str, Player or Object):  The entity to return. If
  a string, it assumed to be the key or the #dbref
  of the entity.

#### Returns:
 - **subscriber** (Player, Object or None):  The given
  subscriber.

### SubscriptionHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L412)]

```python
remove(self, entity)
```


 > Remove a subecriber from the channel.

#### Args:
 - **entity** (Player, Object or list):  The entity or
  entities to un-subscribe from the channel.



-------------------

## TempMsg
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L296)]


 > This is a non-persistent object for sending
 > temporary messages that will not be stored.
 > It mimics the "real" Msg object, but don't require
 > sender to be given.



### TempMsg.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L303)]

```python
__init__(self, senders=None, receivers=None, channels=None, message="", \
    header="", type="", lockstring="", hide_from=None)
```







#### TempMsg.locks
 *Handler*

### TempMsg.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L340)]

```python
access(self, accessing_obj, access_type="read", default=False)
```


 > checks lock access

### TempMsg.remove_receiver
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L332)]

```python
remove_receiver(self, obj)
```


 > Remove a sender or a list of senders

### TempMsg.remove_sender
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L324)]

```python
remove_sender(self, obj)
```


 > Remove a sender or a list of senders





