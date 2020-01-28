
**Source:** [evennia/objects/objects.py#L0](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L0) | **[^up](evennia.objects)**

-------------------

This module defines the basic `DefaultObject` and its children
`DefaultCharacter`, `DefaultAccount`, `DefaultRoom` and `DefaultExit`.
These are the (default) starting points for all in-game visible
entities.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict
  - defaultdict
- object
  - [CmdSetHandler](evennia.commands.cmdsethandler#cmdsethandler)
  - _**[ObjectSessionHandler](evennia.objects.objects#objectsessionhandler)**_
  - [ScriptHandler](evennia.scripts.scripthandler#scripthandler)
  - [lazy_property](evennia.utils.utils#lazy_property)
- [Command](evennia.commands.command#command)
  - _**[ExitCommand](evennia.objects.objects#exitcommand)**_
- [ObjectDBManager](evennia.objects.manager#objectdbmanager)
  - [ObjectManager](evennia.objects.manager#objectmanager)
- [AttributeHandler](evennia.typeclasses.attributes#attributehandler)
  - [NickHandler](evennia.typeclasses.attributes#nickhandler)
- [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
  - [ObjectManager](evennia.objects.manager#objectmanager)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ObjectDB](evennia.objects.models#objectdb)
    - _**[DefaultObject](evennia.objects.objects#defaultobject)**_
      - _**[DefaultCharacter](evennia.objects.objects#defaultcharacter)**_
      - _**[DefaultExit](evennia.objects.objects#defaultexit)**_
      - _**[DefaultRoom](evennia.objects.objects#defaultroom)**_
- [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
  - [TypeclassBase](evennia.typeclasses.models#typeclassbase)

-------------------

*No functions found.*

-------------------

## DefaultCharacter
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2023)]


 *This implements an Object puppeted by a Session - that is,*
 *a character avatar controlled by an account.*


#### DefaultCharacter.account
 
 *A wrapper for getting database field `db_account`.*

#### DefaultCharacter.cmdset_storage
 
 *getter*

#### DefaultCharacter.connection_time
 
 *Returns the maximum connection time of all connected sessions*
 *in seconds. Returns nothing if there are no sessions.*

#### DefaultCharacter.contents
 
 *Returns the contents of this object, i.e. all*
 *objects that has this object set as its location.*
 *This should be publically available.*

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### DefaultCharacter.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DefaultCharacter.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultCharacter.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DefaultCharacter.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DefaultCharacter.destination
 
 *A wrapper for getting database field `db_destination`.*

#### DefaultCharacter.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### DefaultCharacter.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### DefaultCharacter.home
 
 *A wrapper for getting database field `db_home`.*

#### DefaultCharacter.idle_time
 
 *Returns the idle time of the least idle session in seconds. If*
 *no sessions are connected it returns nothing.*

#### DefaultCharacter.is_connected
 


#### DefaultCharacter.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### DefaultCharacter.key
 


#### DefaultCharacter.location
 
 *Get location*

#### DefaultCharacter.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DefaultCharacter.name
 


#### DefaultCharacter.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DefaultCharacter.pk
 


#### DefaultCharacter.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### DefaultCharacter.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### DefaultCharacter.`__init__`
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




#### DefaultCharacter.cmdset
 *Handler*
#### DefaultCharacter.nicks
 *Handler*
#### DefaultCharacter.scripts
 *Handler*
#### DefaultCharacter.sessions
 *Handler*

### DefaultCharacter.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2034)]

```python
create(cls, key, account, **kwargs)
```


 *Creates a basic Character with default parameters, unless otherwise*
 *specified or extended.*

 *Provides a friendlier interface to the utils.create_character() function.*

#### Args:
 - **key** (str):  Name of the new Character.
 - **account** (obj):  Account to associate this Character with. Required as
  an argument, but one can fake it out by supplying None-- it will
  change the default lockset and skip creator attribution.

#### Kwargs:
 - **description** (str):  Brief description for this object.
 - **ip** (str):  IP address of creator (for object auditing).
All other kwargs will be passed into the create_object call.

#### Returns:
 - **character** (Object):  A newly created Character of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.



-------------------

## DefaultExit
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2384)]


 *This is the base exit object - it connects a location to another.*
 *This is done by the exit assigning a "command" on itself with the*
 *same name as the exit object (to do this we need to remember to*
 *re-create the command when the object is cached since it must be*
 *created dynamically depending on what the exit is called). This*
 *command (which has a high priority) will thus allow us to traverse*
 *exits simply by giving the exit-object's name on its own.*


#### DefaultExit.account
 
 *A wrapper for getting database field `db_account`.*

#### DefaultExit.cmdset_storage
 
 *getter*

#### DefaultExit.contents
 
 *Returns the contents of this object, i.e. all*
 *objects that has this object set as its location.*
 *This should be publically available.*

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### DefaultExit.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DefaultExit.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultExit.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DefaultExit.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DefaultExit.destination
 
 *A wrapper for getting database field `db_destination`.*

#### DefaultExit.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### DefaultExit.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### DefaultExit.home
 
 *A wrapper for getting database field `db_home`.*

#### DefaultExit.is_connected
 


#### DefaultExit.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### DefaultExit.key
 


#### DefaultExit.location
 
 *Get location*

#### DefaultExit.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DefaultExit.name
 


#### DefaultExit.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DefaultExit.pk
 


#### DefaultExit.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### DefaultExit.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### DefaultExit.`__init__`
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




#### DefaultExit.cmdset
 *Handler*
#### DefaultExit.nicks
 *Handler*
#### DefaultExit.scripts
 *Handler*
#### DefaultExit.sessions
 *Handler*

### DefaultExit.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2447)]

```python
create(cls, key, account, source, dest, **kwargs)
```


 *Creates a basic Exit with default parameters, unless otherwise*
 *specified or extended.*

 *Provides a friendlier interface to the utils.create_object() function.*

#### Args:
 - **key** (str):  Name of the new Exit, as it should appear from the
  source room.
 - **account** (obj):  Account to associate this Exit with.
 - **source** (Room):  The room to create this exit in.
 - **dest** (Room):  The room to which this exit should go.

#### Kwargs:
 - **description** (str):  Brief description for this object.
 - **ip** (str):  IP address of creator (for object auditing).

#### Returns:
 - **exit** (Object):  A newly created Room of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.



-------------------

## DefaultObject
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L193)]


 *This is the root typeclass object, representing all entities that*
 *have an actual presence in-game. DefaultObjects generally have a*
 *location. They can also be manipulated and looked at. Game*
 *entities you define should inherit from DefaultObject at some distance.*

 *It is recommended to create children of this class using the*
 *`evennia.create_object()` function rather than to initialize the class*
 *directly - this will both set things up and efficiently save the object*
 *without `obj.save()` having to be called explicitly.*


#### DefaultObject.account
 
 *A wrapper for getting database field `db_account`.*

#### DefaultObject.cmdset_storage
 
 *getter*

#### DefaultObject.contents
 
 *Returns the contents of this object, i.e. all*
 *objects that has this object set as its location.*
 *This should be publically available.*

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### DefaultObject.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DefaultObject.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultObject.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DefaultObject.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DefaultObject.destination
 
 *A wrapper for getting database field `db_destination`.*

#### DefaultObject.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### DefaultObject.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### DefaultObject.home
 
 *A wrapper for getting database field `db_home`.*

#### DefaultObject.is_connected
 


#### DefaultObject.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### DefaultObject.key
 


#### DefaultObject.location
 
 *Get location*

#### DefaultObject.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DefaultObject.name
 


#### DefaultObject.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DefaultObject.pk
 


#### DefaultObject.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### DefaultObject.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### DefaultObject.`__init__`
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




#### DefaultObject.cmdset
 *Handler*
#### DefaultObject.nicks
 *Handler*
#### DefaultObject.scripts
 *Handler*
#### DefaultObject.sessions
 *Handler*

### DefaultObject.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L924)]

```python
create(cls, key, account=None, **kwargs)
```


 *Creates a basic object with default parameters, unless otherwise*
 *specified or extended.*

 *Provides a friendlier interface to the utils.create_object() function.*

#### Args:
 - **key** (str):  Name of the new object.
 - **account** (Account):  Account to attribute this object to.

#### Kwargs:
 - **description** (str):  Brief description for this object.
 - **ip** (str):  IP address of creator (for object auditing).

#### Returns:
 - **object** (Object):  A newly created object of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.



-------------------

## DefaultRoom
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2240)]


 *This is the base room object. It's just like any Object except its*
 *location is always `None`.*


#### DefaultRoom.account
 
 *A wrapper for getting database field `db_account`.*

#### DefaultRoom.cmdset_storage
 
 *getter*

#### DefaultRoom.contents
 
 *Returns the contents of this object, i.e. all*
 *objects that has this object set as its location.*
 *This should be publically available.*

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### DefaultRoom.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DefaultRoom.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultRoom.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DefaultRoom.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DefaultRoom.destination
 
 *A wrapper for getting database field `db_destination`.*

#### DefaultRoom.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### DefaultRoom.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### DefaultRoom.home
 
 *A wrapper for getting database field `db_home`.*

#### DefaultRoom.is_connected
 


#### DefaultRoom.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### DefaultRoom.key
 


#### DefaultRoom.location
 
 *Get location*

#### DefaultRoom.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DefaultRoom.name
 


#### DefaultRoom.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DefaultRoom.pk
 


#### DefaultRoom.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### DefaultRoom.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### DefaultRoom.`__init__`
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




#### DefaultRoom.cmdset
 *Handler*
#### DefaultRoom.nicks
 *Handler*
#### DefaultRoom.scripts
 *Handler*
#### DefaultRoom.sessions
 *Handler*

### DefaultRoom.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2254)]

```python
create(cls, key, account, **kwargs)
```


 *Creates a basic Room with default parameters, unless otherwise*
 *specified or extended.*

 *Provides a friendlier interface to the utils.create_object() function.*

#### Args:
 - **key** (str):  Name of the new Room.
 - **account** (obj):  Account to associate this Room with.

#### Kwargs:
 - **description** (str):  Brief description for this object.
 - **ip** (str):  IP address of creator (for object auditing).

#### Returns:
 - **room** (Object):  A newly created Room of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.



-------------------

## ExitCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L2336)]


 *This is a command that simply cause the caller to traverse*
 *the object it is attached to.*



### ExitCommand.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## ObjectSessionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L47)]


 *Handles the get/setting of the sessid*
 *comma-separated integer field*



### ObjectSessionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L53)]

```python
__init__(self, obj)
```


 *Initializes the handler.*

#### Args:
 - **obj** (Object):  The object on which the handler is defined.









