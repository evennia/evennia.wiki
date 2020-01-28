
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

- object
  - [TempMsg](evennia.comms.models#tempmsg)
- Model
  - ContentType
- [ChannelDBManager](evennia.comms.managers#channeldbmanager)
  - [ChannelManager](evennia.comms.managers#channelmanager)
- [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
  - [ChannelManager](evennia.comms.managers#channelmanager)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ChannelDB](evennia.comms.models#channeldb)
    - _**[DefaultChannel](evennia.comms.comms#defaultchannel)**_
- [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
  - [TypeclassBase](evennia.typeclasses.models#typeclassbase)

-------------------

*No functions found.*

-------------------

## DefaultChannel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L18)]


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





### DefaultChannel.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L244)]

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

### DefaultChannel.web_get_create_url
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/comms.py#L684)]

```python
web_get_create_url(cls)
```


 *Returns the URI path for a View that allows users to create new*
 *instances of this object.*

 *ex. Chargen = '/characters/create/'*

 *For this to work, the developer must have defined a named view somewhere*
 *in urls.py that follows the format 'modelname-action', so in this case*
 *a named view of 'channel-create' would be referenced by this method.*

 *ex.*
 *url(r'channels/create/', ChannelCreateView.as_view(), name='channel-create')*

 *If no View has been created and defined in urls.py, returns an*
 *HTML anchor.*

 *This method is naive and simply returns a path. Securing access to*
 *the actual view and limiting who can create new objects is the*
 *developer's responsibility.*

#### Returns:
 - **path** (str):  URI path to object creation page, if defined.





