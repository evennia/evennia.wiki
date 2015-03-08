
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

### ScriptDB.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.




 - **date_created**
 - **db**
 - **db_attributes**
 - **db_obj**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **desc**
 - **interval**
 - **is_active**
 - **key**
 - **lock_storage**
 - **name**
 - **ndb**
 - **obj**
 - **object**
 - **persistent**
 - **pk**
 - **player**
 - **repeats**
 - **start_delay**
 - **typeclass_path**







