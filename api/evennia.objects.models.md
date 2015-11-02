
**Source:** [evennia/objects/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/objects/models.py#L0) | **[^up](evennia.objects)**

-------------------

This module defines the database models for all in-game objects, that
is, all objects that has an actual existence in-game.

Each database object is 'decorated' with a 'typeclass', a normal
python class that implements all the various logics needed by the game
in question. Objects created of this class transparently communicate
with its related database object for storing all attributes. The
admin should usually not have to deal directly with this database
object layer.

Attributes are separate objects that store values persistently onto
the database object. Like everything else, they can be accessed
transparently through the decorating TypeClass.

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
    - _**[ContentsHandler](evennia.objects.models#contentshandler)**_
    - [lazy_property](evennia.utils.utils#lazy_property)
- [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
  - [ObjectDBManager](evennia.objects.manager#objectdbmanager)
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [TypedObject](evennia.typeclasses.models#typedobject)
    - _**[ObjectDB](evennia.objects.models#objectdb)**_
- Exception
  - ObjectDoesNotExist

-------------------

*No functions found.*

-------------------

## ContentsHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/models.py#L28)]


 > Handles and caches the contents of an object to avoid excessive
 > lookups (this is done very often due to cmdhandler needing to look
 > for object-cmdsets). It is stored on the 'contents_cache' property
 > of the ObjectDB.



### ContentsHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/models.py#L35)]

```python
__init__(self, obj)
```


 > Sets up the contents handler.

#### Args:
 - **obj** (Object):   The object on which the
  handler is defined





### ContentsHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/models.py#L79)]

```python
add(self, obj)
```


 > Add a new object to this location

#### Args:
 - **obj** (Object):  object to add

### ContentsHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/models.py#L99)]

```python
clear(self)
```


 > Clear the contents cache and re-initialize

### ContentsHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/models.py#L57)]

```python
get(self, exclude=None)
```


 > Return the contents of the cache.

#### Args:
 - **exclude** (Object or list of Object):  object(s) to ignore

#### Returns:
 - **objects** (list):  the Objects inside this location

### ContentsHandler.init
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/models.py#L49)]

```python
init(self)
```


 > Re-initialize the content cache

### ContentsHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/models.py#L89)]

```python
remove(self, obj)
```


 > Remove object from this location

#### Args:
 - **obj** (Object):  object to remove



-------------------

## ObjectDB
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/models.py#L113)]


 > All objects in the game use the ObjectDB model to store
 > data in the database. This is handled transparently through
 > the typeclass system.

 > Note that the base objectdb is very simple, with
 > few defined fields. Use attributes to extend your
 > type class with new database-stored variables.

 > The TypedObject supplies the following (inherited) properties:

  - key - main name
  - name - alias for key
  - db_typeclass_path - the path to the decorating typeclass
  - db_date_created - time stamp of object creation
  - permissions - perm strings
  - locks - lock definitions (handler)
  - dbref - #id of object
  - db - persistent attribute storage
  - ndb - non-persistent attribute storage

 > The ObjectDB adds the following properties:

  - player - optional connected player (always together with sessid)
  - sessid - optional connection session id (always together with player)
  - location - in-game location of object
  - home - safety location for object (handler)
  - scripts - scripts assigned to object (handler from typeclass)
  - cmdset - active cmdset on object (handler from typeclass)
  - aliases - aliases for this object (property)
  - nicks - nicknames for *other* things in Evennia (handler)
  - sessions - sessions connected to this object (see also player)
  - has_player - bool if an active player is currently connected
  - contents - other objects having this object as location
  - exits - exits from this object


#### ObjectDB.cmdset_storage
 
 > getter

#### ObjectDB.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### ObjectDB.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### ObjectDB.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### ObjectDB.dbref
 
 > Returns the object's dbref on the form #NN.

#### ObjectDB.destination
 
 > A wrapper for getting database field `db_destination`.

#### ObjectDB.home
 
 > A wrapper for getting database field `db_home`.

#### ObjectDB.key
 
 > A wrapper for getting database field `db_key`.

#### ObjectDB.location
 
 > Get location

#### ObjectDB.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### ObjectDB.name
 


#### ObjectDB.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### ObjectDB.pk
 


#### ObjectDB.player
 
 > A wrapper for getting database field `db_player`.

#### ObjectDB.sessid
 
 > A wrapper for getting database field `db_sessid`.

#### ObjectDB.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### ObjectDB.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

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




#### ObjectDB.contents_cache
 *Handler*

### ObjectDB.at_db_location_postsave
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/models.py#L282)]

```python
at_db_location_postsave(self, new)
```


 > This is called automatically after the location field was
 > saved, no matter how. It checks for a variable
 > _safe_contents_update to know if the save was triggered via
 > the location handler (which updates the contents cache) or
 > not.

#### Args:
 - **new** (bool):  Set if this location has not yet been saved before.





