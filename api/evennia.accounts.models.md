
**Source:** [evennia/accounts/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/accounts/models.py#L0) | **[^up](evennia.accounts)**

-------------------

Account

The account class is an extension of the default Django user class,
and is customized for the needs of Evennia.

We use the Account to store a more mud-friendly style of permission
system as well as to allow the admin more flexibility by storing
attributes on the Account.  Within the game we should normally use the
Account manager's methods to create users so that permissions are set
correctly.

To make the Account model more flexible for your own game, it can also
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

- object (_builtin_)
  - newobject
- AbstractBaseUser
  - AbstractUser
    - _**[AccountDB](evennia.accounts.models#accountdb)**_
- PermissionsMixin
  - AbstractUser
    - _**[AccountDB](evennia.accounts.models#accountdb)**_
- UserManager
  - [AccountDBManager](evennia.accounts.manager#accountdbmanager)
- [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
  - [AccountDBManager](evennia.accounts.manager#accountdbmanager)
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [TypedObject](evennia.typeclasses.models#typedobject)
    - _**[AccountDB](evennia.accounts.models#accountdb)**_

-------------------

*No functions found.*

-------------------

## AccountDB
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/models.py#L49)]


 *This is a special model using Django's 'profile' functionality*
 *and extends the default Django User model. It is defined as such*
 *by use of the variable AUTH_PROFILE_MODULE in the settings.*
 *One accesses the fields/methods. We try use this model as much*
 *as possible rather than User, since we can customize this to*
 *our liking.*

 *The TypedObject supplies the following (inherited) properties:*

  - key - main name
  - typeclass_path - the path to the decorating typeclass
  - typeclass - auto-linked typeclass
  - date_created - time stamp of object creation
  - permissions - perm strings
  - dbref - #id of object
  - db - persistent attribute storage
  - ndb - non-persistent attribute storage

 *The AccountDB adds the following properties:*

  - is_connected - If any Session is currently connected to this Account
  - name - alias for user.username
  - sessions - sessions connected to this account
  - is_superuser - bool if this account is a superuser
  - is_bot - bool if this account is a bot and not a real account


#### AccountDB.cmdset_storage
 
 *Getter. Allows for value = self.name. Returns a list of cmdset_storage.*

#### AccountDB.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### AccountDB.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### AccountDB.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### AccountDB.dbref
 
 *Returns the object's dbref on the form #NN.*

#### AccountDB.is_anonymous
 
 *Always return False. This is a way of comparing User objects to*
 *anonymous users.*

#### AccountDB.is_authenticated
 
 *Always return True. This is a way to tell if the user has been*
 *authenticated in templates.*

#### AccountDB.is_bot
 
 *A wrapper for getting database field `db_is_bot`.*

#### AccountDB.is_connected
 
 *A wrapper for getting database field `db_is_connected`.*

#### AccountDB.key
 


#### AccountDB.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### AccountDB.name
 


#### AccountDB.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### AccountDB.pk
 


#### AccountDB.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*

#### AccountDB.uid
 
 *Getter. Retrieves the user id*


### AccountDB.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L227)]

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









