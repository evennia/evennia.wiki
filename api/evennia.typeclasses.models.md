
**Source:** [evennia/typeclasses/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L0) | **[^up](evennia.typeclasses)**

-------------------

This is the *abstract* django models for many of the database objects
in Evennia. A django abstract (obs, not the same as a Python metaclass!) is
a model which is not actually created in the database, but which only exists
for other models to inherit from, to avoid code duplication. Any model can
import and inherit from these classes.

Attributes are database objects stored on other objects. The implementing
class needs to supply a ForeignKey field attr_object pointing to the kind
of object being mapped. Attributes storing iterables actually store special
types of iterables named PackedList/PackedDict respectively. These make
sure to save changes to them to database - this is criticial in order to
allow for obj.db.mylist[2] = data. Also, all dbobjects are saved as
dbrefs but are also aggressively cached.

TypedObjects are objects 'decorated' with a typeclass - that is, the typeclass
(which is a normal Python class implementing some special tricks with its
get/set attribute methods, allows for the creation of all sorts of different
objects all with the same database object underneath. Usually attributes are
used to permanently store things not hard-coded as field on the database object.
The admin should usually not have to deal directly  with the database object
layer.

This module also contains the Managers for the respective models; inherit from
these to create custom managers.

-------------------

**Module global variables**

- **TICKER_HANDLER**
- **p**

-------------------

**Module functions**

- [post_save](evennia.typeclasses.models#post_save)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [LockHandler](evennia.locks.lockhandler#lockhandler)
  - [AttributeHandler](evennia.typeclasses.attributes#attributehandler)
  - [NAttributeHandler](evennia.typeclasses.attributes#nattributehandler)
  - _**[DbHolder](evennia.typeclasses.models#dbholder)**_
  - [TagHandler](evennia.typeclasses.tags#taghandler)
    - [AliasHandler](evennia.typeclasses.tags#aliashandler)
    - [PermissionHandler](evennia.typeclasses.tags#permissionhandler)
  - [lazy_property](evennia.utils.utils#lazy_property)
- Model
  - [Tag](evennia.typeclasses.tags#tag)
  - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
    - [Attribute](evennia.typeclasses.attributes#attribute)
    - _**[TypedObject](evennia.typeclasses.models#typedobject)**_
- ModelBase
  - [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
    - _**[TypeclassBase](evennia.typeclasses.models#typeclassbase)**_
- Exception
  - ObjectDoesNotExist

-------------------

### post_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L71)]

```python
post_save(sender, instance, created, **kwargs)
```


 > Receives a signal just after the object is saved.



-------------------

## DbHolder
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L129)]


 > Holder for allowing property access of attributes


#### DbHolder.all
 



### DbHolder.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L131)]

```python
__init__(self, obj, name, manager_name="attributes")
```








### DbHolder.get_all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L150)]

```python
get_all(self)
```






-------------------

## TypeclassBase
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L78)]


 > Metaclass which should be set for the root of model proxies
 > that don't define any new fields, like Object, Script etc. This
 > is the basis for the typeclassing system.









-------------------

## TypedObject
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L159)]


 > Abstract Django model.

 > This is the basis for a typed object. It also contains all the
 > mechanics for managing connected attributes.

 > The TypedObject has the following properties:
  key - main name
  name - alias for key
  typeclass_path - the path to the decorating typeclass
  typeclass - auto-linked typeclass
  date_created - time stamp of object creation
  permissions - perm strings
  dbref - #id of object
  db - persistent attribute storage
  ndb - non-persistent attribute storage


#### TypedObject.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### TypedObject.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### TypedObject.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### TypedObject.dbref
 
 > Returns the object's dbref on the form #NN.

#### TypedObject.key
 
 > A wrapper for getting database field `db_key`.

#### TypedObject.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### TypedObject.name
 


#### TypedObject.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### TypedObject.pk
 


#### TypedObject.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### TypedObject.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L213)]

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
  1. Attempt to load typeclass stored in db_typeclass_path
  1. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  1. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  1. If everything else fails, use the database model.

  Normal operation is to load successfully at either step 1
  or 2 depending on how the class was called. Tracebacks
  will be logged for every step the loader must take beyond
  2.




#### TypedObject.aliases
 *Handler*
#### TypedObject.attributes
 *Handler*
#### TypedObject.locks
 *Handler*
#### TypedObject.nattributes
 *Handler*
#### TypedObject.permissions
 *Handler*
#### TypedObject.tags
 *Handler*

### TypedObject.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L480)]

```python
access(self, accessing_obj, access_type="read", default=False, **kwargs)
```


 > Determines if another object has permission to access.
 > accessing_obj - object trying to access this one
 > access_type - type of access sought
 > default - what to return if no lock of access_type was found
 > **kwargs - this is ignored, but is there to make the api consistent with the
  object-typeclass method access, which use it to feed to its hook methods.

### TypedObject.check_permstring
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L491)]

```python
check_permstring(self, permstring)
```


 > This explicitly checks if we hold particular permission without
 > involving any locks. It does -not- trigger the at_access hook.

### TypedObject.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L525)]

```python
delete(self)
```


 > Cleaning up handlers on the typeclass level

### TypedObject.flush_from_cache
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L545)]

```python
flush_from_cache(self)
```


 > Flush this object instance from cache, forcing an object reload.
 > Note that this will kill all temporary attributes on this object
since it will be recreated as a new Typeclass instance.

### TypedObject.is_typeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L379)]

```python
is_typeclass(self, typeclass, exact=True)
```


 > Returns true if this object has this type OR has a typeclass
 > which is an subclass of the given typeclass. This operates on
 > the actually loaded typeclass (this is important since a
 > failing typeclass may instead have its default currently
 > loaded) typeclass - can be a class object or the python path
 > to such an object to match against.

 > typeclass - a class or the full python path to the class
 > exact - returns true only
  if the object's type is exactly this typeclass, ignoring
  parents.

### TypedObject.swap_typeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L406)]

```python
swap_typeclass(self, new_typeclass, clean_attributes=False, \
    run_start_hooks=True, no_default=True)
```


 > This performs an in-situ swap of the typeclass. This means
 > that in-game, this object will suddenly be something else.
 > Player will not be affected. To 'move' a player to a different
 > object entirely (while retaining this object's type), use
 > self.player.swap_object().

 > Note that this might be an error prone operation if the
 > old/new typeclass was heavily customized - your code
 > might expect one and not the other, so be careful to
 > bug test your code if using this feature! Often its easiest
 > to create a new object and just swap the player over to
 > that one instead.

 > Arguments:
 > new_typeclass (path/classobj) - type to switch to
 > clean_attributes (bool/list) - will delete all attributes
  stored on this object (but not any
  of the database fields such as name or
  location). You can't get attributes back,
  but this is often the safest bet to make
  sure nothing in the new typeclass clashes
  with the old one. If you supply a list,
  only those named attributes will be cleared.
 > run_start_hooks - trigger the start hooks of the object, as if
  it was created for the first time.
 > no_default - if this is active, the swapper will not allow for
  swapping to a default typeclass in case the given
  one fails for some reason. Instead the old one
  will be preserved.
#### Returns:
  boolean True/False depending on if the swap worked or not.





