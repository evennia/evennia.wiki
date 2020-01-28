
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

- object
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L694)]


 *This is the basis of a comm channel, only implementing*
 *the very basics of distributing messages.*

 *The Channel class defines the following database fields*
 *beyond the ones inherited from TypedObject:*

  - db_account_subscriptions: The Account subscriptions.
  - db_object_subscriptions: The Object subscriptions.


#### ChannelDB.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### ChannelDB.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### ChannelDB.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### ChannelDB.dbref
 
 *Returns the object's dbref on the form #NN.*

#### ChannelDB.key
 


#### ChannelDB.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### ChannelDB.name
 


#### ChannelDB.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### ChannelDB.pk
 


#### ChannelDB.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### ChannelDB.`__init__`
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




#### ChannelDB.subscriptions
 *Handler*



-------------------

## Msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L47)]


 *A single message. This model describes all ooc messages*
 *sent in-game, both to channels and between accounts.*

 *The Msg class defines the following database fields (all*
 *accessed via specific handler methods):*

 *- db_sender_accounts: Account senders*
 *- db_sender_objects: Object senders*
 *- db_sender_scripts: Script senders*
 *- db_sender_external: External senders (defined as string names)*
 *- db_receivers_accounts: Receiving accounts*
 *- db_receivers_objects: Receiving objects*
 *- db_receivers_scripts: Receiveing scripts*
 *- db_receivers_channels: Receiving channels*
 *- db_header: Header text*
 *- db_message: The actual message text*
 *- db_date_created: time message was created / sent*
 *- db_hide_from_sender: bool if message should be hidden from sender*
 *- db_hide_from_receivers: list of receiver objects to hide message from*
 *- db_hide_from_channels: list of channels objects to hide message from*
 *- db_lock_storage: Internal storage of lock strings.*


#### Msg.channels
 
 *Getter. Allows for value = self.channels. Returns a list of channels.*

#### Msg.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### Msg.header
 
 *A wrapper for getting database field `db_header`.*

#### Msg.hide_from
 
 *Getter. Allows for value = self.hide_from.*
 *Returns 3 lists of accounts, objects and channels*

#### Msg.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### Msg.message
 
 *A wrapper for getting database field `db_message`.*

#### Msg.pk
 


#### Msg.receivers
 
 *Getter. Allows for value = self.receivers.*
 *Returns four lists of receivers: accounts, objects, scripts and channels.*

#### Msg.sender_external
 
 *A wrapper for getting database field `db_sender_external`.*

#### Msg.senders
 
 *Getter. Allows for value = self.sender*


### Msg.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L176)]

```python
__init__(self, *args, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*




#### Msg.locks
 *Handler*
#### Msg.tags
 *Handler*



-------------------

## SubscriptionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L542)]


 *This handler manages subscriptions to the*
 *channel and hides away which type of entity is*
 *subscribing (Account or Object)*



### SubscriptionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L549)]

```python
__init__(self, obj)
```


 *Initialize the handler*

 *Attr:*
 - **obj** (ChannelDB):  The channel the handler sits on.







-------------------

## TempMsg
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L434)]


 *This is a non-persistent object for sending temporary messages*
 *that will not be stored.  It mimics the "real" Msg object, but*
 *doesn't require sender to be given.*



### TempMsg.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L442)]

```python
__init__(self, senders=None, receivers=None, channels=None, message="", \
    header="", type="", lockstring="", hide_from=None)
```


 *Creates the temp message.*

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





