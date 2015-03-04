
----------------
|[evennia/comms/comms.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L0) | **[^up](evennia.comms)** |
----------------

(_**bold**_ classes are found in this module)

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

> Default Typeclass for Comms.
> 
> See objects.objects for more information on Typeclassing.

-------------------

## DefaultChannel

--------
|[evennia/comms/comms.py#L13](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L13)|
--------

> This is the base class for all Comms. Inherit from this to create different
> types of communication channels.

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





### DefaultChannel.access

```python
access(self, accessing_obj, access_type="listen", default=False)
```
--------
|[evennia/comms/comms.py#L97](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L97)|
--------

> Determines if another object has permission to access.
> accessing_obj - object trying to access this one
> access_type - type of access sought
> default - what to return if no lock of access_type was found

### DefaultChannel.at_channel_creation

```python
at_channel_creation(self)
```
--------
|[evennia/comms/comms.py#L49](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L49)|
--------

> Called once, when the channel is first created.

### DefaultChannel.at_first_save

```python
at_first_save(self)
```
--------
|[evennia/comms/comms.py#L21](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L21)|
--------

> Called by the typeclass system the very first time the channel
> is saved to the database. Generally, don't overload this but
> the hooks called by this method.

### DefaultChannel.at_init

```python
at_init(self)
```
--------
|[evennia/comms/comms.py#L325](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L325)|
--------

> This is always called whenever this channel is initiated --
> that is, whenever it its typeclass is cached from memory. This
> happens on-demand first time the channel is used or activated
> in some way after being created but also after each server
> restart or reload.

### DefaultChannel.channel_prefix

```python
channel_prefix(self, msg=None, emit=False)
```
--------
|[evennia/comms/comms.py#L211](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L211)|
--------

> How the channel should prefix itself for users. Return a string.

### DefaultChannel.connect

```python
connect(self, player=None)
```
--------
|[evennia/comms/comms.py#L66](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L66)|
--------

> Connect the user to this channel. This checks access.

### DefaultChannel.delete

```python
delete(self)
```
--------
|[evennia/comms/comms.py#L106](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L106)|
--------

> Deletes channel while also cleaning up channelhandler

### DefaultChannel.disconnect

```python
disconnect(self, player=None)
```
--------
|[evennia/comms/comms.py#L83](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L83)|
--------

> Disconnect user from this channel.

### DefaultChannel.distribute_message

```python
distribute_message(self, msg, online=False)
```
--------
|[evennia/comms/comms.py#L130](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L130)|
--------

> Method for grabbing all listeners that a message should be sent to on
> this channel, and sending them a message.

### DefaultChannel.format_external

```python
format_external(self, msg, senders, emit=False)
```
--------
|[evennia/comms/comms.py#L248](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L248)|
--------

> Used for formatting external messages. This is needed as a separate
> operation because the senders of external messages may not be in-game
> objects/players, and so cannot have things like custom user
> preferences.
> 
> senders should be a list of strings, each containing a sender.
> msg should contain the body of the message to be sent.

### DefaultChannel.format_message

```python
format_message(self, msg, emit=False)
```
--------
|[evennia/comms/comms.py#L265](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L265)|
--------

> Formats a message body for display.
> 
> If emit is True, it means the message is intended to be posted detached
> from an identity.

### DefaultChannel.format_senders

```python
format_senders(self, senders=None)
```
--------
|[evennia/comms/comms.py#L218](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L218)|
--------

> Function used to format a list of sender names.
> 
> This function exists separately so that external sources can use
> it to format source names in the same manner as normal object/player
> names.

### DefaultChannel.has_connection

```python
has_connection(self, player=None)
```
--------
|[evennia/comms/comms.py#L57](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L57)|
--------

> Checks so this player is actually listening
> to this channel.

### DefaultChannel.message_transform

```python
message_transform(self, msg, emit=False, prefix=True, sender_strings=None, external=False)
```
--------
|[evennia/comms/comms.py#L116](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L116)|
--------

> Generates the formatted string sent to listeners on a channel.

### DefaultChannel.msg

```python
msg(self, msgobj, header=None, senders=None, sender_strings=None, persistent=False, online=False, emit=False, external=False)
```
--------
|[evennia/comms/comms.py#L144](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L144)|
--------

> Send the given message to all players connected to channel. Note that
> no permission-checking is done here; it is assumed to have been
> done before calling this method. The optional keywords are not used if
> persistent is False.
> 
> msgobj - a Msg/TempMsg instance or a message string. If one of the
>   former, the remaining keywords will be ignored. If a string,
>   this will either be sent as-is (if persistent=False) or it
>   will be used together with header and senders keywords to
>   create a Msg instance on the fly.
> senders - an object, player or a list of objects or players.
>   Optional if persistent=False.
> sender_strings - Name strings of senders. Used for external
>   connections where the sender is not a player or object. When
>   this is defined, external will be assumed.
> external - Treat this message agnostic of its sender.
> persistent (default False) - ignored if msgobj is a Msg or TempMsg.
>   If True, a Msg will be created, using header and senders
>   keywords. If False, other keywords will be ignored.
> online (bool) - If this is set true, only messages people who are
>   online. Otherwise, messages all players connected. This can
>   make things faster, but may not trigger listeners on players
>   that are offline.
> emit (bool) - Signals to the message formatter that this message is
>   not to be directly associated with a name.

### DefaultChannel.pose_transform

```python
pose_transform(self, msg, sender_string=None)
```
--------
|[evennia/comms/comms.py#L230](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L230)|
--------

> Detects if the sender is posing, and modifies the message accordingly.

### DefaultChannel.post_join_channel

```python
post_join_channel(self, joiner=None)
```
--------
|[evennia/comms/comms.py#L291](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L291)|
--------

> Run right after an object or player joins a channel.

### DefaultChannel.post_leave_channel

```python
post_leave_channel(self, leaver=None)
```
--------
|[evennia/comms/comms.py#L304](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L304)|
--------

> Run right after an object or player leaves a channel.

### DefaultChannel.post_send_message

```python
post_send_message(self, msg=None)
```
--------
|[evennia/comms/comms.py#L319](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L319)|
--------

> Run after a message is sent to the channel.

### DefaultChannel.pre_join_channel

```python
pre_join_channel(self, joiner=None)
```
--------
|[evennia/comms/comms.py#L284](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L284)|
--------

> Run right before a channel is joined. If this returns a false value,
> channel joining is aborted.

### DefaultChannel.pre_leave_channel

```python
pre_leave_channel(self, leaver=None)
```
--------
|[evennia/comms/comms.py#L297](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L297)|
--------

> Run right before a user leaves a channel. If this returns a false
> value, leaving the channel will be aborted.

### DefaultChannel.pre_send_message

```python
pre_send_message(self, msg=None)
```
--------
|[evennia/comms/comms.py#L310](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L310)|
--------

> Run before a message is sent to the channel.
> 
> This should return the message object, after any transformations.
> If the message is to be discarded, return a false value.

### DefaultChannel.tempmsg

```python
tempmsg(self, message, header=None, senders=None)
```
--------
|[evennia/comms/comms.py#L202](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L202)|
--------

> A wrapper for sending non-persistent messages.





