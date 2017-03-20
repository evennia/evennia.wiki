
**Source:** [evennia/comms/managers.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L0) | **[^up](evennia.comms)**

-------------------

These managers define helper methods for accessing the database from
Comm system components.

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

- Node
  - Q
- [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
  - [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
    - _**[ChannelDBManager](evennia.comms.managers#channeldbmanager)**_
      - _**[ChannelManager](evennia.comms.managers#channelmanager)**_
    - _**[MsgManager](evennia.comms.managers#msgmanager)**_
    - [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
      - _**[ChannelManager](evennia.comms.managers#channelmanager)**_
- Exception
  - _**[CommError](evennia.comms.managers#commerror)**_

-------------------

### dbref
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L34)]

```python
dbref(inp, reqhash=True)
```


 > Valid forms of dbref (database reference number) are either a
 > string '#N' or an integer N.

#### Args:
 - **inp** (int or str):  A possible dbref to check syntactically.
 - **reqhash** (bool):  Require an initial hash `#` to accept.

#### Returns:
 - **is_dbref** (int or None):  The dbref integer part if a valid
  dbref, otherwise `None`.


### identify_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L60)]

```python
identify_object(inp)
```


 > Helper function. Identifies if an object is a player or an object;
 > return its database model

#### Args:
 - **inp** (any):  Entity to be idtified.

#### Returns:
 - **identified** (tuple):  This is a tuple with (`inp`, identifier)
  where `identifier` is one of "player", "object", "channel",
  "string", "dbref" or None.


### to_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L90)]

```python
to_object(inp, objtype="player")
```


 > Locates the object related to the given playername or channel key.
 > If input was already the correct object, return it.

#### Args:
 - **inp** (any):  The input object/string
 - **objtype** (str):  Either 'player' or 'channel'.

#### Returns:
 - **obj** (object):  The correct object related to `inp`.



-------------------

## ChannelDBManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L321)]


 > This ChannelManager implements methods for searching and
 > manipulating Channels directly from the database.

 > These methods will all return database objects (or QuerySets)
 > directly.

 > A Channel is an in-game venue for communication. It's essentially
 > representation of a re-sender: Users sends Messages to the
 > Channel, and the Channel re-sends those messages to all users
 > subscribed to the Channel.


#### ChannelDBManager.db
 



### ChannelDBManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/vienv/local/lib/python2.7/site-packages/django/db/models/manager.py#L65)]

```python
__init__(self)
```








### ChannelDBManager.search_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
search_channel(self, *args, **kwargs)
```


 > Search the channel database for a particular channel.

#### Args:
 - **ostring** (str):  The key or database id of the channel.
 - **exact** (bool, optional):  Require an exact (but not
  case sensitive) match.

### ChannelDBManager.get_all_channels
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
get_all_channels(self, *args, **kwargs)
```


 > Get all channels.

#### Returns:
 - **channels** (list):  All channels in game.

### ChannelDBManager.get_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L41)]

```python
get_channel(self, *args, **kwargs)
```


 > Return the channel object if given its key.
 > Also searches its aliases.

#### Args:
 - **channelkey** (str):  Channel key to search for.

#### Returns:
 - **channel** (Channel or None):  A channel match.

### ChannelDBManager.get_subscriptions
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
get_subscriptions(self, *args, **kwargs)
```


 > Return all channels a given entity is subscribed to.

#### Args:
 - **subscriber** (Object or Player):  The one subscribing.

#### Returns:
 - **subscriptions** (list):  Channel subscribed to.

### ChannelDBManager.search_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
search_channel(self, *args, **kwargs)
```


 > Search the channel database for a particular channel.

#### Args:
 - **ostring** (str):  The key or database id of the channel.
 - **exact** (bool, optional):  Require an exact (but not
  case sensitive) match.



-------------------

## ChannelManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L423)]


 > Wrapper to group the typeclass manager to a consistent name.


#### ChannelManager.db
 



### ChannelManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/vienv/local/lib/python2.7/site-packages/django/db/models/manager.py#L65)]

```python
__init__(self)
```








### ChannelManager.search_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
search_channel(self, *args, **kwargs)
```


 > Search the channel database for a particular channel.

#### Args:
 - **ostring** (str):  The key or database id of the channel.
 - **exact** (bool, optional):  Require an exact (but not
  case sensitive) match.

### ChannelManager.get_all_channels
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
get_all_channels(self, *args, **kwargs)
```


 > Get all channels.

#### Returns:
 - **channels** (list):  All channels in game.

### ChannelManager.get_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L41)]

```python
get_channel(self, *args, **kwargs)
```


 > Return the channel object if given its key.
 > Also searches its aliases.

#### Args:
 - **channelkey** (str):  Channel key to search for.

#### Returns:
 - **channel** (Channel or None):  A channel match.

### ChannelManager.get_subscriptions
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
get_subscriptions(self, *args, **kwargs)
```


 > Return all channels a given entity is subscribed to.

#### Args:
 - **subscriber** (Object or Player):  The one subscribing.

#### Returns:
 - **subscriptions** (list):  Channel subscribed to.

### ChannelManager.search_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
search_channel(self, *args, **kwargs)
```


 > Search the channel database for a particular channel.

#### Args:
 - **ostring** (str):  The key or database id of the channel.
 - **exact** (bool, optional):  Require an exact (but not
  case sensitive) match.



-------------------

## CommError
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L23)]


 > Raised by comm system, to allow feedback to player when caught.









-------------------

## MsgManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L138)]


 > This MsgManager implements methods for searching and manipulating
 > Messages directly from the database.

 > These methods will all return database objects (or QuerySets)
 > directly.

 > A Message represents one unit of communication, be it over a
 > Channel or via some form of in-game mail system. Like an e-mail,
 > it always has a sender and can have any number of receivers (some
 > of which may be Channels).


#### MsgManager.db
 



### MsgManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/vienv/local/lib/python2.7/site-packages/django/db/models/manager.py#L65)]

```python
__init__(self)
```








### MsgManager.get_message_by_id
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L168)]

```python
get_message_by_id(self, idnum)
```


 > Retrieve message by its id.

#### Args:
 - **idnum** (int or str):  The dbref to retrieve.

#### Returns:
 - **message** (Msg):  The message.

### MsgManager.get_messages_by_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L245)]

```python
get_messages_by_channel(self, channel)
```


 > Get all persistent messages sent to one channel.

#### Args:
 - **channel** (Channel):  The channel to find messages for.

#### Returns:
 - **messages** (list):  Persistent Msg objects saved for this channel.

### MsgManager.get_messages_by_receiver
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L221)]

```python
get_messages_by_receiver(self, recipient)
```


 > Get all messages sent to one given recipient.

#### Args:
 - **recipient** (Object, Player or Channel):  The recipient of the messages to search for.

#### Returns:
 - **messages** (list):  Matching messages.

#### Raises:
 - **CommError**:  If the `recipient` is not of a valid type.

### MsgManager.get_messages_by_sender
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L184)]

```python
get_messages_by_sender(self, sender, exclude_channel_messages=False)
```


 > Get all messages sent by one entity - this could be either a
 > player or an object

#### Args:
 - **sender** (Player or Object):  The sender of the message.
 - **exclude_channel_messages** (bool, optional):  Only return messages
  not aimed at a channel (that is, private tells for example)

#### Returns:
 - **messages** (list):  List of matching messages

#### Raises:
 - **CommError**:  For incorrect sender types.

### MsgManager.identify_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L153)]

```python
identify_object(self, inp)
```


 > Wrapper to identify_object if accessing via the manager directly.

#### Args:
 - **inp** (any):  Entity to be idtified.

#### Returns:
 - **identified** (tuple):  This is a tuple with (`inp`, identifier)
  where `identifier` is one of "player", "object", "channel",
  "string", "dbref" or None.

### MsgManager.search_message
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L258)]

```python
search_message(self, sender=None, receiver=None, freetext=None, \
    dbref=None)
```


 > Search the message database for particular messages. At least
 > one of the arguments must be given to do a search.

#### Args:
 - **sender** (Object or Player, optional):  Get messages sent by a particular player or object
 - **receiver** (Object, Player or Channel, optional):  Get messages
  received by a certain player,object or channel
 - **freetext** (str):  Search for a text string in a message.  NOTE:
  This can potentially be slow, so make sure to supply one of
  the other arguments to limit the search.
 - **dbref** (int):  The exact database id of the message. This will override
  all other search criteria since it's unique and
  always gives only one match.

#### Returns:
 - **messages** (list or Msg):  A list of message matches or a single match if `dbref` was given.

### MsgManager.search_message
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L258)]

```python
search_message(self, sender=None, receiver=None, freetext=None, \
    dbref=None)
```


 > Search the message database for particular messages. At least
 > one of the arguments must be given to do a search.

#### Args:
 - **sender** (Object or Player, optional):  Get messages sent by a particular player or object
 - **receiver** (Object, Player or Channel, optional):  Get messages
  received by a certain player,object or channel
 - **freetext** (str):  Search for a text string in a message.  NOTE:
  This can potentially be slow, so make sure to supply one of
  the other arguments to limit the search.
 - **dbref** (int):  The exact database id of the message. This will override
  all other search criteria since it's unique and
  always gives only one match.

#### Returns:
 - **messages** (list or Msg):  A list of message matches or a single match if `dbref` was given.





