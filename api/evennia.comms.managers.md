
**Source:** [evennia/comms/managers.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L0) | **[^up](evennia.comms)**

-------------------

These managers handles the

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [dbref](evennia.comms.managers#dbref)
- [identify_object](evennia.comms.managers#identify_object)
- [to_object](evennia.comms.managers#to_object)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Manager
  - _**[MsgManager](evennia.comms.managers#msgmanager)**_
- Node
  - Q
- [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
  - [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
    - _**[ChannelDBManager](evennia.comms.managers#channeldbmanager)**_
      - _**[ChannelManager](evennia.comms.managers#channelmanager)**_
    - [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
      - _**[ChannelManager](evennia.comms.managers#channelmanager)**_
- Exception
  - _**[CommError](evennia.comms.managers#commerror)**_

-------------------

### dbref
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L28)]

```python
dbref(dbref, reqhash=True)
```


 > Valid forms of dbref (database reference number)
 > are either a string '#N' or an integer N.
 > Output is the integer part.


### identify_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L46)]

```python
identify_object(inp)
```


 > identify if an object is a player or an object; return its database model


### to_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L64)]

```python
to_object(inp, objtype="player")
```


 > Locates the object related to the given
 > playername or channel key. If input was already
 > the correct object, return it.
 > inp - the input object/string
 > objtype - 'player' or 'channel'



-------------------

## ChannelDBManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L242)]


 > This ChannelManager implements methods for searching
 > and manipulating Channels directly from the database.

 > These methods will all return database objects
 > (or QuerySets) directly.

 > A Channel is an in-game venue for communication. It's
 > essentially representation of a re-sender: Users sends
 > Messages to the Channel, and the Channel re-sends those
 > messages to all users subscribed to the Channel.

 > Evennia-specific:
 > get_all_channels
 > get_channel(channel)
 > get_subscriptions(player)
 > channel_search (equivalent to evennia.search_channel)


#### ChannelDBManager.db
 







### ChannelDBManager.channel_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
channel_search(self, *args, **kwargs)
```


 > Search the channel database for a particular channel.

 > ostring - the key or database id of the channel.
 > exact - require an exact key match (still not case sensitive)

### ChannelDBManager.get_all_channels
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_all_channels(self, *args, **kwargs)
```


 > Returns all channels in game.

### ChannelDBManager.get_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L39)]

```python
get_channel(self, *args, **kwargs)
```


 > Return the channel object if given its key.
 > Also searches its aliases.

### ChannelDBManager.get_subscriptions
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_subscriptions(self, *args, **kwargs)
```


 > Return all channels a given player is subscribed to



-------------------

## ChannelManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L326)]





#### ChannelManager.db
 







### ChannelManager.channel_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
channel_search(self, *args, **kwargs)
```


 > Search the channel database for a particular channel.

 > ostring - the key or database id of the channel.
 > exact - require an exact key match (still not case sensitive)

### ChannelManager.get_all_channels
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_all_channels(self, *args, **kwargs)
```


 > Returns all channels in game.

### ChannelManager.get_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L39)]

```python
get_channel(self, *args, **kwargs)
```


 > Return the channel object if given its key.
 > Also searches its aliases.

### ChannelManager.get_subscriptions
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_subscriptions(self, *args, **kwargs)
```


 > Return all channels a given player is subscribed to



-------------------

## CommError
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L19)]


 > Raise by comm system, to allow feedback to player when caught.









-------------------

## MsgManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L105)]


 > This MsgManager implements methods for searching
 > and manipulating Messages directly from the database.

 > These methods will all return database objects
 > (or QuerySets) directly.

 > A Message represents one unit of communication, be it over a
 > Channel or via some form of in-game mail system. Like an e-mail,
 > it always has a sender and can have any number of receivers (some
 > of which may be Channels).

 > Evennia-specific:
get_message_by_id
get_messages_by_sender
get_messages_by_receiver
get_messages_by_channel
text_search
message_search (equivalent to evennia.search_messages)


#### MsgManager.db
 







### MsgManager.get_message_by_id
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L131)]

```python
get_message_by_id(self, idnum)
```


 > Retrieve message by its id.

### MsgManager.get_messages_by_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L180)]

```python
get_messages_by_channel(self, channel)
```


 > Get all messages sent to one channel

### MsgManager.get_messages_by_receiver
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L166)]

```python
get_messages_by_receiver(self, obj)
```


 > Get all messages sent to one give recipient

### MsgManager.get_messages_by_sender
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L138)]

```python
get_messages_by_sender(self, obj, exclude_channel_messages=False)
```


 > Get all messages sent by one entity - this could be either a
 > player or an object

 > only_non_channel: only return messages -not- aimed at a channel
 > (e.g. private tells)

### MsgManager.identify_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L127)]

```python
identify_object(self, obj)
```


 > method version for easy access

### MsgManager.message_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L186)]

```python
message_search(self, sender=None, receiver=None, freetext=None, \
    dbref=None)
```


 > Search the message database for particular messages. At least one
 > of the arguments must be given to do a search.

 > sender - get messages sent by a particular player or object
 > receiver - get messages received by a certain player,object or channel
 > freetext - Search for a text string in a message.
#### NOTE: This can potentially be slow, so make sure to supply
 > one of the other arguments to limit the search.
 > dbref - (int) the exact database id of the message. This will override
 > all other search criteria since it's unique and
 > always gives a list with only one match.





