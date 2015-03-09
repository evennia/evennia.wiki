
**Source:** [evennia/scripts/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/models.py#L0) | **[^up](evennia.scripts)**

-------------------

Scripts are entities that perform some sort of action, either only
once or repeatedly. They can be directly linked to a particular
Evennia Object or be stand-alonw (in the latter case it is considered
a 'global' script). Scripts can indicate both actions related to the
game world as well as pure behind-the-scenes events and
effects. Everything that has a time component in the game (i.e. is not
hard-coded at startup or directly created/controlled by players) is
handled by Scripts.

Scripts have to check for themselves that they should be applied at a
particular moment of time; this is handled by the is_valid() hook.
Scripts can also implement at_start and at_end hooks for preparing and
cleaning whatever effect they have had on the game object.

Common examples of uses of Scripts:
- load the default cmdset to the player object's cmdhandler
  when logging in.
- switch to a different state, such as entering a text editor,
  start combat or enter a dark room.
- Weather patterns in-game
- merge a new cmdset with the default one for changing which
  commands are available at a particular time
- give the player/object a time-limited bonus/effect

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
  - [ScriptDBManager](evennia.scripts.manager#scriptdbmanager)
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [TypedObject](evennia.typeclasses.models#typedobject)
    - _**[ScriptDB](evennia.scripts.models#scriptdb)**_
- Exception
  - ObjectDoesNotExist

-------------------

*No functions found.*

-------------------

## ScriptDB
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/models.py#L45)]


 > The Script database representation.

 > The TypedObject supplies the following (inherited) properties:
  key - main name
  name - alias for key
  typeclass_path - the path to the decorating typeclass
  typeclass - auto-linked typeclass
  date_created - time stamp of object creation
  permissions - perm strings
  dbref - #id of object
  db - persistent attribute storage
  ndb - non-persistent attribute storage

 > The ScriptDB adds the following properties:
  desc - optional description of script
  obj - the object the script is linked to, if any
  player - the player the script is linked to (exclusive with obj)
  interval - how often script should run
  start_delay - if the script should start repeating right away
  repeats - how many times the script should repeat
  persistent - if script should survive a server reboot
  is_active - bool if script is currently running


#### date_created
 
 > A wrapper for getting database field `db_date_created`.

#### db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### dbref
 
 > Returns the object's dbref on the form #NN.

#### desc
 
 > A wrapper for getting database field `db_desc`.

#### interval
 
 > A wrapper for getting database field `db_interval`.

#### is_active
 
 > A wrapper for getting database field `db_is_active`.

#### key
 
 > A wrapper for getting database field `db_key`.

#### lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### name
 


#### ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### obj
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### object
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### persistent
 
 > A wrapper for getting database field `db_persistent`.

#### pk
 


#### player
 
 > A wrapper for getting database field `db_player`.

#### repeats
 
 > A wrapper for getting database field `db_repeats`.

#### start_delay
 
 > A wrapper for getting database field `db_start_delay`.

#### typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### ScriptDB.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.









