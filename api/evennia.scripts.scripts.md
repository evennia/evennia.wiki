
**Source:** [evennia/scripts/scripts.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L0) | **[^up](evennia.scripts)**

-------------------

This module defines Scripts, out-of-character entities that can store
data both on themselves and on other objects while also having the
ability to run timers.

-------------------

**Module global variables**

- **FLUSHING_INSTANCES**
- **SCRIPT_FLUSH_TIMERS**

-------------------

**Module functions**

- [restart_scripts_after_flush](evennia.scripts.scripts#restart_scripts_after_flush)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Exception
  - ObjectDoesNotExist
- object
  - Deferred
  - LoopingCall
    - _**[ExtendedLoopingCall](evennia.scripts.scripts#extendedloopingcall)**_
- [ScriptDBManager](evennia.scripts.manager#scriptdbmanager)
  - [ScriptManager](evennia.scripts.manager#scriptmanager)
- [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
  - [ScriptManager](evennia.scripts.manager#scriptmanager)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ScriptDB](evennia.scripts.models#scriptdb)
    - _**[ScriptBase](evennia.scripts.scripts#scriptbase)**_
      - _**[DefaultScript](evennia.scripts.scripts#defaultscript)**_
        - _**[DoNothing](evennia.scripts.scripts#donothing)**_
        - _**[Store](evennia.scripts.scripts#store)**_
- [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
  - [TypeclassBase](evennia.typeclasses.models#typeclassbase)

-------------------

### restart_scripts_after_flush
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L25)]

```python
restart_scripts_after_flush()
```


 *After instances are flushed, validate scripts so they're not dead for a long period of time*



-------------------

## DefaultScript
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L325)]


 *This is the base TypeClass for all Scripts. Scripts describe*
 *events, timers and states in game, they can have a time component*
 *or describe a state that changes under certain conditions.*


#### DefaultScript.account
 
 *A wrapper for getting database field `db_account`.*

#### DefaultScript.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DefaultScript.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultScript.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DefaultScript.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DefaultScript.desc
 
 *A wrapper for getting database field `db_desc`.*

#### DefaultScript.interval
 
 *A wrapper for getting database field `db_interval`.*

#### DefaultScript.is_active
 
 *A wrapper for getting database field `db_is_active`.*

#### DefaultScript.key
 


#### DefaultScript.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DefaultScript.name
 


#### DefaultScript.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DefaultScript.obj
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### DefaultScript.object
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### DefaultScript.persistent
 
 *A wrapper for getting database field `db_persistent`.*

#### DefaultScript.pk
 


#### DefaultScript.repeats
 
 *A wrapper for getting database field `db_repeats`.*

#### DefaultScript.start_delay
 
 *A wrapper for getting database field `db_start_delay`.*

#### DefaultScript.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### DefaultScript.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L248)]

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





### DefaultScript.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L333)]

```python
create(cls, key, **kwargs)
```


 *Provides a passthrough interface to the utils.create_script() function.*

#### Args:
 - **key** (str):  Name of the new object.

#### Returns:
 - **object** (Object):  A newly created object of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.



-------------------

## DoNothing
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L697)]


 *A script that does nothing. Used as default fallback.*


#### DoNothing.account
 
 *A wrapper for getting database field `db_account`.*

#### DoNothing.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DoNothing.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DoNothing.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DoNothing.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DoNothing.desc
 
 *A wrapper for getting database field `db_desc`.*

#### DoNothing.interval
 
 *A wrapper for getting database field `db_interval`.*

#### DoNothing.is_active
 
 *A wrapper for getting database field `db_is_active`.*

#### DoNothing.key
 


#### DoNothing.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DoNothing.name
 


#### DoNothing.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DoNothing.obj
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### DoNothing.object
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### DoNothing.persistent
 
 *A wrapper for getting database field `db_persistent`.*

#### DoNothing.pk
 


#### DoNothing.repeats
 
 *A wrapper for getting database field `db_repeats`.*

#### DoNothing.start_delay
 
 *A wrapper for getting database field `db_start_delay`.*

#### DoNothing.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### DoNothing.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L248)]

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





### DoNothing.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L333)]

```python
create(cls, key, **kwargs)
```


 *Provides a passthrough interface to the utils.create_script() function.*

#### Args:
 - **key** (str):  Name of the new object.

#### Returns:
 - **object** (Object):  A newly created object of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.



-------------------

## ExtendedLoopingCall
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L32)]


 *LoopingCall that can start at a delay different*
 *than `self.interval`.*


#### ExtendedLoopingCall.deferred
 
 *DEPRECATED. L{Deferred} fired when loop stops or fails.*

 *Use the L{Deferred} returned by L{LoopingCall.start}.*


### ExtendedLoopingCall.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/twisted/internet/task.py#L68)]

```python
__init__(self, f, *a, **kw)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## ScriptBase
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L147)]


 *Base class for scripts. Don't inherit from this, inherit from the*
 *class `DefaultScript` below instead.*


#### ScriptBase.account
 
 *A wrapper for getting database field `db_account`.*

#### ScriptBase.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### ScriptBase.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### ScriptBase.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### ScriptBase.dbref
 
 *Returns the object's dbref on the form #NN.*

#### ScriptBase.desc
 
 *A wrapper for getting database field `db_desc`.*

#### ScriptBase.interval
 
 *A wrapper for getting database field `db_interval`.*

#### ScriptBase.is_active
 
 *A wrapper for getting database field `db_is_active`.*

#### ScriptBase.key
 


#### ScriptBase.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### ScriptBase.name
 


#### ScriptBase.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### ScriptBase.obj
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### ScriptBase.object
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### ScriptBase.persistent
 
 *A wrapper for getting database field `db_persistent`.*

#### ScriptBase.pk
 


#### ScriptBase.repeats
 
 *A wrapper for getting database field `db_repeats`.*

#### ScriptBase.start_delay
 
 *A wrapper for getting database field `db_start_delay`.*

#### ScriptBase.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### ScriptBase.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L248)]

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







-------------------

## Store
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L710)]


 *Simple storage script*


#### Store.account
 
 *A wrapper for getting database field `db_account`.*

#### Store.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### Store.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Store.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### Store.dbref
 
 *Returns the object's dbref on the form #NN.*

#### Store.desc
 
 *A wrapper for getting database field `db_desc`.*

#### Store.interval
 
 *A wrapper for getting database field `db_interval`.*

#### Store.is_active
 
 *A wrapper for getting database field `db_is_active`.*

#### Store.key
 


#### Store.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### Store.name
 


#### Store.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### Store.obj
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### Store.object
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### Store.persistent
 
 *A wrapper for getting database field `db_persistent`.*

#### Store.pk
 


#### Store.repeats
 
 *A wrapper for getting database field `db_repeats`.*

#### Store.start_delay
 
 *A wrapper for getting database field `db_start_delay`.*

#### Store.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### Store.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L248)]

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





### Store.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L333)]

```python
create(cls, key, **kwargs)
```


 *Provides a passthrough interface to the utils.create_script() function.*

#### Args:
 - **key** (str):  Name of the new object.

#### Returns:
 - **object** (Object):  A newly created object of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.





