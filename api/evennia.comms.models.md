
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L352)]


 > This is the basis of a comm channel, only implementing
 > the very basics of distributing messages.

 > The Channel class defines the following properties:
  key - main name for channel
  desc - optional description of channel
  aliases - alternative names for the channel
  permissions - perm strings

### ChannelDB.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.




 - **channel_set**
 - **date_created**
 - **db**
 - **db_attributes**
 - **db_subscriptions**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **hide_from_channels_set**
 - **key**
 - **lock_storage**
 - **name**
 - **ndb**
 - **pk**
 - **typeclass_path**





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

### Msg.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L109)]

```python
__init__(self, *args, **kwargs)
```







 - **channels**
 - **date_sent**
 - **db_hide_from_channels**
 - **db_hide_from_objects**
 - **db_hide_from_players**
 - **db_receivers_channels**
 - **db_receivers_objects**
 - **db_receivers_players**
 - **db_sender_objects**
 - **db_sender_players**
 - **header**
 - **hide_from**
 - **lock_storage**
 - **message**
 - **pk**
 - **receivers**
 - **sender_external**
 - **senders**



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









#### Handler: `TempMsg.locks`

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





