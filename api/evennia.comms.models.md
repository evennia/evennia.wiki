
----------------
|[evennia/comms/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L0) | **[^up](evennia.comms)** |
----------------

(_**bold**_ classes are found in this module)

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

> Models for the comsystem. The Commsystem is intended to be
> used by Players (thematic IC communication is probably
> best handled by custom commands instead).
> 
> The comm system could take the form of channels, but can also
> be adopted for storing tells or in-game mail.
> 
> The comsystem's main component is the Message (Msg), which
> carries the actual information between two parties.
> Msgs are stored in the database and usually not
> deleted.
> A Msg always have one sender (a user), but can have
> any number targets, both users and channels.
> 
> Channels are central objects that act as targets for
> Msgs. Players can connect to channels by use of a
> ChannelConnect object (this object is necessary to easily
> be able to delete connections on the fly).

-------------------

## ChannelDB

--------
|[evennia/comms/models.py#L352](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L352)|
--------

> This is the basis of a comm channel, only implementing
> the very basics of distributing messages.
> 
> The Channel class defines the following properties:
>   key - main name for channel
>   desc - optional description of channel
>   aliases - alternative names for the channel
>   permissions - perm strings

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.







-------------------

## Msg

--------
|[evennia/comms/models.py#L45](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L45)|
--------

> A single message. This model describes all ooc messages
> sent in-game, both to channels and between players.
> 
> The Msg class defines the following properties:
>   sender - sender of message
>   receivers - list of target objects for message
>   channels - list of channels message was sent to
>   message - the text being sent
>   date_sent - time message was sent
>   hide_from_sender - bool if message should be hidden from sender
>   hide_from_receivers - list of receiver objects to hide message from
>   hide_from_channels - list of channels objects to hide message from
>   permissions - perm strings

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/comms/models.py#L109](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L109)|
--------

> 





### Msg.remove_receiver

```python
remove_receiver(self, receivers=None)
```
--------
|[evennia/comms/models.py#L212](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L212)|
--------

> Remove a single receiver or a list of receivers

### Msg.remove_sender

```python
remove_sender(self, senders=None)
```
--------
|[evennia/comms/models.py#L162](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L162)|
--------

> Remove a single sender or a list of senders



-------------------

## TempMsg

--------
|[evennia/comms/models.py#L296](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L296)|
--------

> This is a non-persistent object for sending
> temporary messages that will not be stored.
> It mimics the "real" Msg object, but don't require
> sender to be given.

### `__init__`

```python
__init__(self, senders=None, receivers=None, channels=None, message="", header="", type="", lockstring="", hide_from=None)
```
--------
|[evennia/comms/models.py#L303](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L303)|
--------

> 




#### Handler: `TempMsg.locks`

### TempMsg.access

```python
access(self, accessing_obj, access_type="read", default=False)
```
--------
|[evennia/comms/models.py#L340](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L340)|
--------

> checks lock access

### TempMsg.remove_receiver

```python
remove_receiver(self, obj=None)
```
--------
|[evennia/comms/models.py#L332](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L332)|
--------

> Remove a sender or a list of senders

### TempMsg.remove_sender

```python
remove_sender(self, obj=None)
```
--------
|[evennia/comms/models.py#L324](https://github.com/evennia/evennia/blob/master/evennia/comms/models.py#L324)|
--------

> Remove a sender or a list of senders





