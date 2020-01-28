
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

-------------------

**Module functions**

- [call_at_first_save](evennia.typeclasses.models#call_at_first_save)
- [remove_attributes_on_delete](evennia.typeclasses.models#remove_attributes_on_delete)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Exception
  - ObjectDoesNotExist
- object
  - [LockHandler](evennia.locks.lockhandler#lockhandler)
  - [AttributeHandler](evennia.typeclasses.attributes#attributehandler)
  - [NAttributeHandler](evennia.typeclasses.attributes#nattributehandler)
  - _**[DbHolder](evennia.typeclasses.models#dbholder)**_
  - [TagHandler](evennia.typeclasses.tags#taghandler)
    - [AliasHandler](evennia.typeclasses.tags#aliashandler)
    - [PermissionHandler](evennia.typeclasses.tags#permissionhandler)
  - [lazy_property](evennia.utils.utils#lazy_property)
- type
  - ModelBase
    - [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
      - _**[TypeclassBase](evennia.typeclasses.models#typeclassbase)**_
- Model
  - ContentType
  - [Tag](evennia.typeclasses.tags#tag)
  - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
    - [Attribute](evennia.typeclasses.attributes#attribute)
    - _**[TypedObject](evennia.typeclasses.models#typedobject)**_

-------------------

### call_at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L63)]

```python
call_at_first_save(sender, instance, created, **kwargs)
```


 *Receives a signal just after the object is saved.*


### remove_attributes_on_delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L71)]

```python
remove_attributes_on_delete(sender, instance, **kwargs)
```


 *Wipe object's Attributes when it's deleted*



-------------------

## DbHolder
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L125)]


 *Holder for allowing property access of attributes*


#### DbHolder.all
 



### DbHolder.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L128)]

```python
__init__(self, obj, name, manager_name="attributes")
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## TypeclassBase
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L90)]


 *Metaclass which should be set for the root of model proxies*
 *that don't define any new fields, like Object, Script etc. This*
 *is the basis for the typeclassing system.*









-------------------

## TypedObject
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L156)]


 *Abstract Django model.*

 *This is the basis for a typed object. It also contains all the*
 *mechanics for managing connected attributes.*

 *The TypedObject has the following properties:*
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
 
 *A wrapper for getting database field `db_date_created`.*

#### TypedObject.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### TypedObject.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### TypedObject.dbref
 
 *Returns the object's dbref on the form #NN.*

#### TypedObject.key
 


#### TypedObject.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### TypedObject.name
 


#### TypedObject.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### TypedObject.pk
 


#### TypedObject.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### TypedObject.`__init__`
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

### TypedObject.web_get_create_url
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L831)]

```python
web_get_create_url(cls)
```


 *Returns the URI path for a View that allows users to create new*
 *instances of this object.*

 *ex. Chargen = '/characters/create/'*

 *For this to work, the developer must have defined a named view somewhere*
 *in urls.py that follows the format 'modelname-action', so in this case*
 *a named view of 'character-create' would be referenced by this method.*

 *ex.*
 *url(r'characters/create/', ChargenView.as_view(), name='character-create')*

 *If no View has been created and defined in urls.py, returns an*
 *HTML anchor.*

 *This method is naive and simply returns a path. Securing access to*
 *the actual view and limiting who can create new objects is the*
 *developer's responsibility.*

#### Returns:
 - **path** (str):  URI path to object creation page, if defined.





