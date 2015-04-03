
**Source:** [evennia/players/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/players/models.py#L0) | **[^up](evennia.players)**

-------------------

Player

The player class is an extension of the default Django user class,
and is customized for the needs of Evennia.

We use the Player to store a more mud-friendly style of permission
system as well as to allow the admin more flexibility by storing
attributes on the Player.  Within the game we should normally use the
Player manager's methods to create users so that permissions are set
correctly.

To make the Player model more flexible for your own game, it can also
persistently store attributes of its own. This is ideal for extra
account info and OOC account configuration variables etc.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- AbstractBaseUser
  - AbstractUser
    - _**[PlayerDB](evennia.players.models#playerdb)**_
- PermissionsMixin
  - AbstractUser
    - _**[PlayerDB](evennia.players.models#playerdb)**_
- UserManager
  - [PlayerDBManager](evennia.players.manager#playerdbmanager)
- [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
  - [PlayerDBManager](evennia.players.manager#playerdbmanager)
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [TypedObject](evennia.typeclasses.models#typedobject)
    - _**[PlayerDB](evennia.players.models#playerdb)**_

-------------------

*No functions found.*

-------------------

## PlayerDB
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/models.py#L48)]


 > This is a special model using Django's 'profile' functionality
 > and extends the default Django User model. It is defined as such
 > by use of the variable AUTH_PROFILE_MODULE in the settings.
 > One accesses the fields/methods. We try use this model as much
 > as possible rather than User, since we can customize this to
 > our liking.

 > The TypedObject supplies the following (inherited) properties:
  key - main name
  typeclass_path - the path to the decorating typeclass
  typeclass - auto-linked typeclass
  date_created - time stamp of object creation
  permissions - perm strings
  dbref - #id of object
  db - persistent attribute storage
  ndb - non-persistent attribute storage

 > The PlayerDB adds the following properties:
  user - Connected User object. django field, needs to be save():d.
  name - alias for user.username
  sessions - sessions connected to this player
  is_superuser - bool if this player is a superuser
  is_bot - bool if this player is a bot and not a real player


#### PlayerDB.characters
 


#### PlayerDB.cmdset_storage
 
 > Getter. Allows for value = self.name. Returns a list of cmdset_storage.

#### PlayerDB.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### PlayerDB.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### PlayerDB.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### PlayerDB.dbref
 
 > Returns the object's dbref on the form #NN.

#### PlayerDB.is_bot
 
 > A wrapper for getting database field `db_is_bot`.

#### PlayerDB.is_connected
 
 > A wrapper for getting database field `db_is_connected`.

#### PlayerDB.key
 


#### PlayerDB.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### PlayerDB.name
 


#### PlayerDB.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### PlayerDB.pk
 


#### PlayerDB.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.

#### PlayerDB.uid
 
 > Getter. Retrieves the user id


### PlayerDB.`__init__`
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





### PlayerDB.cmdset_storage_del
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/models.py#L136)]

```python
cmdset_storage_del(self)
```


 > Deleter. Allows for del self.name

### PlayerDB.cmdset_storage_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/models.py#L118)]

```python
cmdset_storage_get(self)
```


 > Getter. Allows for value = self.name. Returns a list of cmdset_storage.

### PlayerDB.cmdset_storage_set
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/models.py#L127)]

```python
cmdset_storage_set(self, value)
```


 > Setter. Allows for self.name = value. Stores as a comma-separated
 > string.





