
**Source:** [evennia/comms/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L0) | **[^up](evennia.comms)**

-------------------

Models for the in-game communication system.

The comm system could take the form of channels, but can also be
adopted for storing tells or in-game mail.

The comsystem's main component is the Message (Msg), which carries the
actual information between two parties.  Msgs are stored in the
database and usually not deleted.  A Msg always have one sender (a
user), but can have any number targets, both users and channels.

For non-persistent (and slightly faster) use one can also use the
TempMsg, which mimics the Msg API but without actually saving to the
database.

Channels are central objects that act as targets for Msgs. Accounts can
connect to channels by use of a ChannelConnect object (this object is
necessary to easily be able to delete connections on the fly).

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - newobject
    - _**[SubscriptionHandler](evennia.comms.models#subscriptionhandler)**_
    - _**[TempMsg](evennia.comms.models#tempmsg)**_
    - [LockHandler](evennia.locks.lockhandler#lockhandler)
    - [TagHandler](evennia.typeclasses.tags#taghandler)
    - [lazy_property](evennia.utils.utils#lazy_property)
- Model
  - [Tag](evennia.typeclasses.tags#tag)
  - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
    - _**[Msg](evennia.comms.models#msg)**_
    - [TypedObject](evennia.typeclasses.models#typedobject)
      - _**[ChannelDB](evennia.comms.models#channeldb)**_

-------------------

*No functions found.*

-------------------

## ChannelDB
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L613)]


 > This is the basis of a comm channel, only implementing
 > the very basics of distributing messages.

 > The Channel class defines the following database fields
 > beyond the ones inherited from TypedObject:

  - db_account_subscriptions: The Account subscriptions.
  - db_object_subscriptions: The Object subscriptions.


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
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L227)]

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




#### ChannelDB.subscriptions
 *Handler*



-------------------

## Msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L48)]


 > A single message. This model describes all ooc messages
 > sent in-game, both to channels and between accounts.

 > The Msg class defines the following database fields (all
 > accessed via specific handler methods):

 > - db_sender_accounts: Account senders
 > - db_sender_objects: Object senders
 > - db_sender_scripts: Script senders
 > - db_sender_external: External senders (defined as string names)
 > - db_receivers_accounts: Receiving accounts
 > - db_receivers_objects: Receiving objects
 > - db_receivers_scripts: Receiveing scripts
 > - db_receivers_channels: Receiving channels
 > - db_header: Header text
 > - db_message: The actual message text
 > - db_date_created: time message was created / sent
 > - db_hide_from_sender: bool if message should be hidden from sender
 > - db_hide_from_receivers: list of receiver objects to hide message from
 > - db_hide_from_channels: list of channels objects to hide message from
 > - db_lock_storage: Internal storage of lock strings.


#### Msg.channels
 
 > Getter. Allows for value = self.channels. Returns a list of channels.

#### Msg.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### Msg.header
 
 > A wrapper for getting database field `db_header`.

#### Msg.hide_from
 
 > Getter. Allows for value = self.hide_from.
 > Returns 3 lists of accounts, objects and channels

#### Msg.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### Msg.message
 
 > A wrapper for getting database field `db_message`.

#### Msg.pk
 


#### Msg.receivers
 
 > Getter. Allows for value = self.receivers.
 > Returns four lists of receivers: accounts, objects, scripts and channels.

#### Msg.sender_external
 
 > A wrapper for getting database field `db_sender_external`.

#### Msg.senders
 
 > Getter. Allows for value = self.sender


### Msg.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L131)]

```python
__init__(self, *args, **kwargs)
```







#### Msg.locks
 *Handler*
#### Msg.tags
 *Handler*

### Msg.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L350)]

```python
access(self, accessing_obj, access_type="read", default=False)
```


 > Checks lock access.

#### Args:
 - **accessing_obj** (Object or Account):  The object trying to gain access.
 - **access_type** (str, optional):  The type of lock access to check.
 - **default** (bool):  Fallback to use if `access_type` lock is not defined.

#### Returns:
 - **result** (bool):  If access was granted or not.

### Msg.remove_receiver
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L263)]

```python
remove_receiver(self, receivers)
```


 > Remove a single receiver or a list of receivers.

#### Args:
 - **receivers** (Account, Object, Script, Channel or list):  Receiver to remove.

### Msg.remove_sender
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L196)]

```python
remove_sender(self, senders)
```


 > Remove a single sender or a list of senders.

#### Args:
 - **senders** (Account, Object, str or list):  Senders to remove.



-------------------

## SubscriptionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L469)]


 > This handler manages subscriptions to the
 > channel and hides away which type of entity is
 > subscribing (Account or Object)



### SubscriptionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L476)]

```python
__init__(self, obj)
```


 > Initialize the handler

 > Attr:
 - **obj** (ChannelDB):  The channel the handler sits on.





### SubscriptionHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L511)]

```python
add(self, entity)
```


 > Subscribe an entity to this channel.

#### Args:
 - **entity** (Account, Object or list):  The entity or
  list of entities to subscribe to this channel.

#### Note:
No access-checking is done here, this must have
  been done before calling this method. Also
  no hooks will be called.

### SubscriptionHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L562)]

```python
all(self)
```


 > Get all subscriptions to this channel.

#### Returns:
 - **subscribers** (list):  The subscribers. This
  may be a mix of Accounts and Objects!

### SubscriptionHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L603)]

```python
clear(self)
```


 > Remove all subscribers from channel.

### SubscriptionHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L562)]

```python
all(self)
```


 > Get all subscriptions to this channel.

#### Returns:
 - **subscribers** (list):  The subscribers. This
  may be a mix of Accounts and Objects!

### SubscriptionHandler.has
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L493)]

```python
has(self, entity)
```


 > Check if the given entity subscribe to this channel

#### Args:
 - **entity** (str, Account or Object):  The entity to return. If
  a string, it assumed to be the key or the #dbref
  of the entity.

#### Returns:
 - **subscriber** (Account, Object or None):  The given
  subscriber.

### SubscriptionHandler.online
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L576)]

```python
online(self)
```


 > Get all online accounts from our cache
#### Returns:
 - **subscribers** (list):  Subscribers who are online or
  are puppeted by an online account.

### SubscriptionHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L539)]

```python
remove(self, entity)
```


 > Remove a subscriber from the channel.

#### Args:
 - **entity** (Account, Object or list):  The entity or
  entities to un-subscribe from the channel.



-------------------

## TempMsg
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L373)]


 > This is a non-persistent object for sending temporary messages
 > that will not be stored.  It mimics the "real" Msg object, but
 > doesn't require sender to be given.



### TempMsg.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L381)]

```python
__init__(self, senders=None, receivers=None, channels=None, message="", \
    header="", type="", lockstring="", hide_from=None)
```


 > Creates the temp message.

#### Args:
 - **senders** (any or list, optional):  Senders of the message.
 - **receivers** (Account, Object, Channel or list, optional):  Receivers of this message.
 - **channels** (Channel or list, optional):  Channels to send to.
 - **message** (str, optional):  Message to send.
 - **header** (str, optional):  Header of message.
 - **type** (str, optional):  Message class, if any.
 - **lockstring** (str, optional):  Lock for the message.
 - **hide_from** (Account, Object, Channel or list, optional):  Entities to hide this message from.




#### TempMsg.locks
 *Handler*

### TempMsg.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L446)]

```python
access(self, accessing_obj, access_type="read", default=False)
```


 > Checks lock access.

#### Args:
 - **accessing_obj** (Object or Account):  The object trying to gain access.
 - **access_type** (str, optional):  The type of lock access to check.
 - **default** (bool):  Fallback to use if `access_type` lock is not defined.

#### Returns:
 - **result** (bool):  If access was granted or not.

### TempMsg.remove_receiver
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L432)]

```python
remove_receiver(self, receiver)
```


 > Remove a receiver or a list of receivers

#### Args:
 - **receiver** (Object, Account, Channel, str or list):  Receivers to remove.

### TempMsg.remove_sender
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L418)]

```python
remove_sender(self, sender)
```


 > Remove a sender or a list of senders.

#### Args:
 - **sender** (Object, Account, str or list):  Senders to remove.





