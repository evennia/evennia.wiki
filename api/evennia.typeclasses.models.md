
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
  - newobject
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L72)]

```python
post_save(sender, instance, created, **kwargs)
```


 > Receives a signal just after the object is saved.



-------------------

## DbHolder
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L116)]


 > Holder for allowing property access of attributes


#### DbHolder.all
 



### DbHolder.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L118)]

```python
__init__(self, obj, name, manager_name="attributes")
```








### DbHolder.get_all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L135)]

```python
get_all(self)
```






-------------------

## TypeclassBase
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L79)]


 > Metaclass which should be set for the root of model proxies
 > that don't define any new fields, like Object, Script etc. This
 > is the basis for the typeclassing system.









-------------------

## TypedObject
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L144)]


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
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L237)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L539)]

```python
access(self, accessing_obj, access_type="read", default=False, \
    no_superuser_bypass=False, **kwargs)
```


 > Determines if another object has permission to access this one.

#### Args:
 - **accessing_obj** (str):  Object trying to access this one.
 - **access_type** (str, optional):  Type of access sought.
 - **default** (bool, optional):  What to return if no lock of
  access_type was found
 - **no_superuser_bypass** (bool, optional):  Turn off the
  superuser lock bypass (be careful with this one).

#### Kwargs:
 - **kwargs** (any):  Ignored, but is there to make the api
  consistent with the object-typeclass method access, which
  use it to feed to its hook methods.

### TypedObject.at_idmapper_flush
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L386)]

```python
at_idmapper_flush(self)
```


 > This is called when the idmapper cache is flushed and
 > allows customized actions when this happens.

#### Returns:
 - **do_flush** (bool):  If True, flush this object as normal. If
  False, don't flush and expect this object to handle
  the flushing on its own.

#### Notes:
The default implementation relies on being able to clear
Django's Foreignkey cache on objects not affected by the
flush (notably objects with an NAttribute stored). We rely
on this cache being stored on the format "_<fieldname>_cache".
If Django were to change this name internally, we need to
update here (unlikely, but marking just in case).

### TypedObject.at_rename
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L747)]

```python
at_rename(self, oldname, newname)
```


 > This Hook is called by @name on a successful rename.

#### Args:
 - **oldname** (str):  The instance's original name.
 - **newname** (str):  The new name for the instance.

### TypedObject.check_permstring
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L560)]

```python
check_permstring(self, permstring)
```


 > This explicitly checks if we hold particular permission
 > without involving any locks.

#### Args:
 - **permstring** (str):  The permission string to check against.

#### Returns:
 - **result** (bool):  If the permstring is passed or not.

### TypedObject.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L603)]

```python
delete(self)
```


 > Cleaning up handlers on the typeclass level

### TypedObject.get_display_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L698)]

```python
get_display_name(self, looker, **kwargs)
```


 > Displays the name of the object in a viewer-aware manner.

#### Args:
 - **looker** (TypedObject):  The object or player that is looking
  at/getting inforamtion for this object.

#### Returns:
 - **name** (str):  A string containing the name of the object,
  including the DBREF if this user is privileged to control
  said object.

#### Notes:
This function could be extended to change how object names
appear to users in character, but be wary. This function
does not change an object's keys or aliases when
searching, and is expected to produce something useful for
builders.

### TypedObject.get_extra_info
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L723)]

```python
get_extra_info(self, looker, **kwargs)
```


 > Used when an object is in a list of ambiguous objects as an
 > additional information tag.

 > For instance, if you had potions which could have varying
 > levels of liquid left in them, you might want to display how
 > many drinks are left in each when selecting which to drop, but
 > not in your normal inventory listing.

#### Args:
 - **looker** (TypedObject):  The object or player that is looking
  at/getting information for this object.

#### Returns:
 - **info** (str):  A string with disambiguating information,
  conventionally with a leading space.

### TypedObject.is_typeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L425)]

```python
is_typeclass(self, typeclass, exact=True)
```


 > Returns true if this object has this type OR has a typeclass
 > which is an subclass of the given typeclass. This operates on
 > the actually loaded typeclass (this is important since a
 > failing typeclass may instead have its default currently
 > loaded) typeclass - can be a class object or the python path
 > to such an object to match against.

#### Args:
 - **typeclass** (str or class):  A class or the full python path
  to the class to check.
 - **exact** (bool, optional):  Returns true only if the object's
  type is exactly this typeclass, ignoring parents.

#### Returns:
 - **is_typeclass** (bool):  If this typeclass matches the given
  typeclass.

### TypedObject.set_class_from_typeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

```python
set_class_from_typeclass(self, typeclass_path=None)
```




### TypedObject.swap_typeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L458)]

```python
swap_typeclass(self, new_typeclass, clean_attributes=False, \
    run_start_hooks="all", no_default=True, clean_cmdsets=False)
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

#### Args:
 - **new_typeclass** (str or classobj):  Type to switch to.
 - **clean_attributes** (bool or list, optional):  Will delete all
  attributes stored on this object (but not any of the
  database fields such as name or location). You can't get
  attributes back, but this is often the safest bet to make
  sure nothing in the new typeclass clashes with the old
  one. If you supply a list, only those named attributes
  will be cleared.
 - **run_start_hooks** (str or None, optional):  This is either None,
  to not run any hooks, "all" to run all hooks defined by
  at_first_start, or a string giving the name of the hook
  to run (for example 'at_object_creation'). This will
  always be called without arguments.
 - **no_default** (bool, optiona):  If set, the swapper will not
  allow for swapping to a default typeclass in case the
  given one fails for some reason. Instead the old one will
  be preserved.
 - **clean_cmdsets** (bool, optional):  Delete all cmdsets on the object.





