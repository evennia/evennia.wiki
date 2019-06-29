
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

- Exception
  - _**[CommError](evennia.comms.managers#commerror)**_
- Node
  - Q
- [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
  - [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
    - _**[ChannelDBManager](evennia.comms.managers#channeldbmanager)**_
      - _**[ChannelManager](evennia.comms.managers#channelmanager)**_
    - _**[MsgManager](evennia.comms.managers#msgmanager)**_
    - [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
      - _**[ChannelManager](evennia.comms.managers#channelmanager)**_

-------------------

### dbref
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L32)]

```python
dbref(inp, reqhash=True)
```


 *Valid forms of dbref (database reference number) are either a*
 *string '#N' or an integer N.*

#### Args:
 - **inp** (int or str):  A possible dbref to check syntactically.
 - **reqhash** (bool):  Require an initial hash `#` to accept.

#### Returns:
 - **is_dbref** (int or None):  The dbref integer part if a valid
  dbref, otherwise `None`.


### identify_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L58)]

```python
identify_object(inp)
```


 *Helper function. Identifies if an object is an account or an object;*
 *return its database model*

#### Args:
 - **inp** (any):  Entity to be idtified.

#### Returns:
 - **identified** (tuple):  This is a tuple with (`inp`, identifier)
  where `identifier` is one of "account", "object", "channel",
  "string", "dbref" or None.


### to_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L88)]

```python
to_object(inp, objtype="account")
```


 *Locates the object related to the given accountname or channel key.*
 *If input was already the correct object, return it.*

#### Args:
 - **inp** (any):  The input object/string
 - **objtype** (str):  Either 'account' or 'channel'.

#### Returns:
 - **obj** (object):  The correct object related to `inp`.



-------------------

## ChannelDBManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L321)]


 *This ChannelManager implements methods for searching and*
 *manipulating Channels directly from the database.*

 *These methods will all return database objects (or QuerySets)*
 *directly.*

 *A Channel is an in-game venue for communication. It's essentially*
 *representation of a re-sender: Users sends Messages to the*
 *Channel, and the Channel re-sends those messages to all users*
 *subscribed to the Channel.*


#### ChannelDBManager.db
 



### ChannelDBManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/db/models/manager.py#L26)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## ChannelManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L416)]


 *Wrapper to group the typeclass manager to a consistent name.*


#### ChannelManager.db
 



### ChannelManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/db/models/manager.py#L26)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## CommError
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L21)]


 *Raised by comm system, to allow feedback to player when caught.*









-------------------

## MsgManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/managers.py#L137)]


 *This MsgManager implements methods for searching and manipulating*
 *Messages directly from the database.*

 *These methods will all return database objects (or QuerySets)*
 *directly.*

 *A Message represents one unit of communication, be it over a*
 *Channel or via some form of in-game mail system. Like an e-mail,*
 *it always has a sender and can have any number of receivers (some*
 *of which may be Channels).*


#### MsgManager.db
 



### MsgManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/db/models/manager.py#L26)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









