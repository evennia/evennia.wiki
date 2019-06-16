
**Source:** [evennia/contrib/tutorial_world/objects.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L0) | **[^up](evennia.contrib.tutorial_world)**

-------------------

TutorialWorld - basic objects - Griatch 2011

This module holds all "dead" object definitions for
the tutorial world. Object-commands and -cmdsets
are also defined here, together with the object.

Objects:

TutorialObject

Readable
Climbable
Obelisk
LightSource
CrumblingWall
Weapon
WeaponRack

-------------------

**Module global variables**

- **WEAPON_PROTOTYPES**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[CmdSetClimbable](evennia.contrib.tutorial_world.objects#cmdsetclimbable)**_
    - _**[CmdSetCrumblingWall](evennia.contrib.tutorial_world.objects#cmdsetcrumblingwall)**_
    - _**[CmdSetLight](evennia.contrib.tutorial_world.objects#cmdsetlight)**_
    - _**[CmdSetReadable](evennia.contrib.tutorial_world.objects#cmdsetreadable)**_
    - _**[CmdSetWeapon](evennia.contrib.tutorial_world.objects#cmdsetweapon)**_
    - _**[CmdSetWeaponRack](evennia.contrib.tutorial_world.objects#cmdsetweaponrack)**_
  - [Command](evennia.commands.command#command)
    - _**[CmdAttack](evennia.contrib.tutorial_world.objects#cmdattack)**_
    - _**[CmdClimb](evennia.contrib.tutorial_world.objects#cmdclimb)**_
    - _**[CmdGetWeapon](evennia.contrib.tutorial_world.objects#cmdgetweapon)**_
    - _**[CmdLight](evennia.contrib.tutorial_world.objects#cmdlight)**_
    - _**[CmdPressButton](evennia.contrib.tutorial_world.objects#cmdpressbutton)**_
    - _**[CmdRead](evennia.contrib.tutorial_world.objects#cmdread)**_
    - _**[CmdShiftRoot](evennia.contrib.tutorial_world.objects#cmdshiftroot)**_
- [ObjectDB](evennia.objects.models#objectdb)
  - [DefaultObject](evennia.objects.objects#defaultobject)
    - _**[TutorialObject](evennia.contrib.tutorial_world.objects#tutorialobject)**_
      - _**[Climbable](evennia.contrib.tutorial_world.objects#climbable)**_
      - _**[CrumblingWall](evennia.contrib.tutorial_world.objects#crumblingwall)**_
      - _**[LightSource](evennia.contrib.tutorial_world.objects#lightsource)**_
      - _**[Obelisk](evennia.contrib.tutorial_world.objects#obelisk)**_
      - _**[Readable](evennia.contrib.tutorial_world.objects#readable)**_
      - _**[Weapon](evennia.contrib.tutorial_world.objects#weapon)**_
      - _**[WeaponRack](evennia.contrib.tutorial_world.objects#weaponrack)**_
    - [DefaultExit](evennia.objects.objects#defaultexit)
      - _**[CrumblingWall](evennia.contrib.tutorial_world.objects#crumblingwall)**_

-------------------

*No functions found.*

-------------------

## Climbable
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L186)]


 *A climbable object. All that is special about it is that it has*
 *the "climb" command available on it.*


#### Climbable.account
 
 *A wrapper for getting database field `db_account`.*

#### Climbable.cmdset_storage
 
 *getter*

#### Climbable.contents
 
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

#### Climbable.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### Climbable.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Climbable.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### Climbable.dbref
 
 *Returns the object's dbref on the form #NN.*

#### Climbable.destination
 
 *A wrapper for getting database field `db_destination`.*

#### Climbable.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### Climbable.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### Climbable.home
 
 *A wrapper for getting database field `db_home`.*

#### Climbable.is_connected
 


#### Climbable.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### Climbable.key
 


#### Climbable.location
 
 *Get location*

#### Climbable.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### Climbable.name
 


#### Climbable.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### Climbable.pk
 


#### Climbable.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### Climbable.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### Climbable.`__init__`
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





### Climbable.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L192)]

```python
at_object_creation(self)
```


 *Called at initial creation only*

### Climbable.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L56)]

```python
reset(self)
```


 *Resets the object, whatever that may mean.*



-------------------

## CmdAttack
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L748)]


 *Attack the enemy. Commands:*

  stab <enemy>
  slash <enemy>
  parry

 *stab - (thrust) makes a lot of damage but is harder to hit with.*
 *slash - is easier to land, but does not make as much damage.*
 *parry - forgoes your attack but will make you harder to hit on next*
  enemy attack.



### CmdAttack.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*





### CmdAttack.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L771)]

```python
func(self)
```


 *Implements the stab*



-------------------

## CmdClimb
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L145)]


 *Climb an object*

 *Usage:*
  climb <object>

 *This allows you to climb.*



### CmdClimb.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*





### CmdClimb.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L158)]

```python
func(self)
```


 *Implements function*



-------------------

## CmdGetWeapon
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L999)]


 *Usage:*
  get weapon

 *This will try to obtain a weapon from the container.*



### CmdGetWeapon.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*





### CmdGetWeapon.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1011)]

```python
func(self)
```


 *Get a weapon from the container. It will*
 *itself handle all messages.*



-------------------

## CmdLight
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L268)]


 *Creates light where there was none. Something to burn.*



### CmdLight.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*





### CmdLight.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L278)]

```python
func(self)
```


 *Implements the light command. Since this command is designed*
 *to sit on a "lightable" object, we operate only on self.obj.*



-------------------

## CmdPressButton
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L537)]


 *Presses a button.*



### CmdPressButton.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*





### CmdPressButton.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L550)]

```python
func(self)
```


 *Implements the command*



-------------------

## CmdRead
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L71)]


 *Usage:*
  read [obj]

 *Read some text of a readable object.*



### CmdRead.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*





### CmdRead.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L83)]

```python
func(self)
```


 *Implements the read command. This simply looks for an*
 *Attribute "readable_text" on the object and displays that.*



-------------------

## CmdSetClimbable
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L178)]


 *Climbing cmdset*



### CmdSetClimbable.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 *Creates a new CmdSet instance.*

#### Args:
 - **cmdsetobj** (Session, Account, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Account
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CmdSetClimbable.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L181)]

```python
at_cmdset_creation(self)
```


 *populate set*



-------------------

## CmdSetCrumblingWall
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L570)]


 *Group the commands for crumblingWall*



### CmdSetCrumblingWall.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 *Creates a new CmdSet instance.*

#### Args:
 - **cmdsetobj** (Session, Account, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Account
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CmdSetCrumblingWall.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L575)]

```python
at_cmdset_creation(self)
```


 *called when object is first created.*



-------------------

## CmdSetLight
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L291)]


 *CmdSet for the lightsource commands*



### CmdSetLight.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 *Creates a new CmdSet instance.*

#### Args:
 - **cmdsetobj** (Session, Account, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Account
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CmdSetLight.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L297)]

```python
at_cmdset_creation(self)
```


 *called at cmdset creation*



-------------------

## CmdSetReadable
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L104)]


 *A CmdSet for readables.*



### CmdSetReadable.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 *Creates a new CmdSet instance.*

#### Args:
 - **cmdsetobj** (Session, Account, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Account
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CmdSetReadable.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L109)]

```python
at_cmdset_creation(self)
```


 *Called when the cmdset is created.*



-------------------

## CmdSetWeapon
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L843)]


 *Holds the attack command.*



### CmdSetWeapon.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 *Creates a new CmdSet instance.*

#### Args:
 - **cmdsetobj** (Session, Account, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Account
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CmdSetWeapon.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L846)]

```python
at_cmdset_creation(self)
```


 *called at first object creation.*



-------------------

## CmdSetWeaponRack
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1019)]


 *The cmdset for the rack.*



### CmdSetWeaponRack.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 *Creates a new CmdSet instance.*

#### Args:
 - **cmdsetobj** (Session, Account, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Account
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CmdSetWeaponRack.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1025)]

```python
at_cmdset_creation(self)
```


 *Called at first creation of cmdset*



-------------------

## CmdShiftRoot
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L407)]


 *Shifts roots around.*

 *Usage:*
  shift blue root left/right
  shift red root left/right
  shift yellow root up/down
  shift green root up/down



### CmdShiftRoot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*





### CmdShiftRoot.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L432)]

```python
func(self)
```


 *Implement the command.*
  blue/red - vertical roots
  yellow/green - horizontal roots

### CmdShiftRoot.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L426)]

```python
parse(self)
```


 *Custom parser; split input by spaces for simplicity.*



-------------------

## CrumblingWall
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L581)]


 *This is a custom Exit.*

 *The CrumblingWall can be examined in various ways, but only if a*
 *lit light source is in the room. The traversal itself is blocked*
 *by a traverse: lock on the exit that only allows passage if a*
 *certain attribute is set on the trying account.*

 *Important attribute*
destination - this property must be set to make this a valid exit
  whenever the button is pushed (this hides it as an exit
  until it actually is)


#### CrumblingWall.account
 
 *A wrapper for getting database field `db_account`.*

#### CrumblingWall.cmdset_storage
 
 *getter*

#### CrumblingWall.contents
 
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

#### CrumblingWall.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### CrumblingWall.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### CrumblingWall.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### CrumblingWall.dbref
 
 *Returns the object's dbref on the form #NN.*

#### CrumblingWall.destination
 
 *A wrapper for getting database field `db_destination`.*

#### CrumblingWall.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### CrumblingWall.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### CrumblingWall.home
 
 *A wrapper for getting database field `db_home`.*

#### CrumblingWall.is_connected
 


#### CrumblingWall.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### CrumblingWall.key
 


#### CrumblingWall.location
 
 *Get location*

#### CrumblingWall.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### CrumblingWall.name
 


#### CrumblingWall.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### CrumblingWall.pk
 


#### CrumblingWall.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### CrumblingWall.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### CrumblingWall.`__init__`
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





### CrumblingWall.at_after_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L698)]

```python
at_after_traverse(self, traverser, source_location)
```


 *This is called after we traversed this exit. Cleans up and resets*
 *the puzzle.*

### CrumblingWall.at_failed_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L707)]

```python
at_failed_traverse(self, traverser)
```


 *This is called if the account fails to pass the Exit.*

### CrumblingWall.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L596)]

```python
at_init(self)
```


 *Called when object is recalled from cache.*

### CrumblingWall.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L602)]

```python
at_object_creation(self)
```


 *called when the object is first created.*

### CrumblingWall.open_wall
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L632)]

```python
open_wall(self)
```


 *This method is called by the push button command once the puzzle*
 *is solved. It opens the wall and sets a timer for it to reset*
 *itself.*

### CrumblingWall.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L711)]

```python
reset(self)
```


 *Called by tutorial world runner, or whenever someone successfully*
 *traversed the Exit.*

### CrumblingWall.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L668)]

```python
return_appearance(self, caller)
```


 *This is called when someone looks at the wall. We need to echo the*
 *current root positions.*



-------------------

## LightSource
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L302)]


 *This implements a light source object.*

 *When burned out, the object will be deleted.*


#### LightSource.account
 
 *A wrapper for getting database field `db_account`.*

#### LightSource.cmdset_storage
 
 *getter*

#### LightSource.contents
 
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

#### LightSource.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### LightSource.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### LightSource.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### LightSource.dbref
 
 *Returns the object's dbref on the form #NN.*

#### LightSource.destination
 
 *A wrapper for getting database field `db_destination`.*

#### LightSource.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### LightSource.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### LightSource.home
 
 *A wrapper for getting database field `db_home`.*

#### LightSource.is_connected
 


#### LightSource.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### LightSource.key
 


#### LightSource.location
 
 *Get location*

#### LightSource.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### LightSource.name
 


#### LightSource.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### LightSource.pk
 


#### LightSource.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### LightSource.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### LightSource.`__init__`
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





### LightSource.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L309)]

```python
at_init(self)
```


 *If this is called with the Attribute is_giving_light already*
 *set, we know that the timer got killed by a server*
 *reload/reboot before it had time to finish. So we kill it here*
 *instead. This is the price we pay for the simplicity of the*
 *non-persistent delay() method.*

### LightSource.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L320)]

```python
at_object_creation(self)
```


 *Called when object is first created.*

### LightSource.light
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L353)]

```python
light(self)
```


 *Light this object - this is called by Light command.*

### LightSource.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L56)]

```python
reset(self)
```


 *Resets the object, whatever that may mean.*



-------------------

## Obelisk
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L209)]


 *This object changes its description randomly, and which is shown*
 *determines which order "clue id" is stored on the Character for*
 *future puzzles.*

 *Important Attribute:*
 - **puzzle_descs** (list):  list of descriptions. One of these is
  picked randomly when this object is looked at and its index
  in the list is used as a key for to solve the puzzle.


#### Obelisk.account
 
 *A wrapper for getting database field `db_account`.*

#### Obelisk.cmdset_storage
 
 *getter*

#### Obelisk.contents
 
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

#### Obelisk.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### Obelisk.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Obelisk.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### Obelisk.dbref
 
 *Returns the object's dbref on the form #NN.*

#### Obelisk.destination
 
 *A wrapper for getting database field `db_destination`.*

#### Obelisk.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### Obelisk.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### Obelisk.home
 
 *A wrapper for getting database field `db_home`.*

#### Obelisk.is_connected
 


#### Obelisk.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### Obelisk.key
 


#### Obelisk.location
 
 *Get location*

#### Obelisk.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### Obelisk.name
 


#### Obelisk.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### Obelisk.pk
 


#### Obelisk.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### Obelisk.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### Obelisk.`__init__`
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





### Obelisk.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L222)]

```python
at_object_creation(self)
```


 *Called when object is created.*

### Obelisk.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L56)]

```python
reset(self)
```


 *Resets the object, whatever that may mean.*

### Obelisk.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L230)]

```python
return_appearance(self, caller)
```


 *This hook is called by the look command to get the description*
 *of the object. We overload it with our own version.*



-------------------

## Readable
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L116)]


 *This simple object defines some attributes and*


#### Readable.account
 
 *A wrapper for getting database field `db_account`.*

#### Readable.cmdset_storage
 
 *getter*

#### Readable.contents
 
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

#### Readable.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### Readable.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Readable.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### Readable.dbref
 
 *Returns the object's dbref on the form #NN.*

#### Readable.destination
 
 *A wrapper for getting database field `db_destination`.*

#### Readable.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### Readable.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### Readable.home
 
 *A wrapper for getting database field `db_home`.*

#### Readable.is_connected
 


#### Readable.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### Readable.key
 


#### Readable.location
 
 *Get location*

#### Readable.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### Readable.name
 


#### Readable.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### Readable.pk
 


#### Readable.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### Readable.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### Readable.`__init__`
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





### Readable.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L121)]

```python
at_object_creation(self)
```


 *Called when object is created. We make sure to set the needed*
 *Attribute and add the readable cmdset.*

### Readable.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L56)]

```python
reset(self)
```


 *Resets the object, whatever that may mean.*



-------------------

## TutorialObject
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L46)]


 *This is the baseclass for all objects in the tutorial.*


#### TutorialObject.account
 
 *A wrapper for getting database field `db_account`.*

#### TutorialObject.cmdset_storage
 
 *getter*

#### TutorialObject.contents
 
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

#### TutorialObject.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### TutorialObject.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### TutorialObject.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### TutorialObject.dbref
 
 *Returns the object's dbref on the form #NN.*

#### TutorialObject.destination
 
 *A wrapper for getting database field `db_destination`.*

#### TutorialObject.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### TutorialObject.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### TutorialObject.home
 
 *A wrapper for getting database field `db_home`.*

#### TutorialObject.is_connected
 


#### TutorialObject.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### TutorialObject.key
 


#### TutorialObject.location
 
 *Get location*

#### TutorialObject.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### TutorialObject.name
 


#### TutorialObject.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### TutorialObject.pk
 


#### TutorialObject.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### TutorialObject.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### TutorialObject.`__init__`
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





### TutorialObject.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L51)]

```python
at_object_creation(self)
```


 *Called when the object is first created.*

### TutorialObject.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L56)]

```python
reset(self)
```


 *Resets the object, whatever that may mean.*



-------------------

## Weapon
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L851)]


 *This defines a bladed weapon.*

 *Important attributes (set at creation):*
  hit - chance to hit (0-1)
  parry - chance to parry (0-1)
  damage - base damage given (modified by hit success and
  type of attack) (0-10)


#### Weapon.account
 
 *A wrapper for getting database field `db_account`.*

#### Weapon.cmdset_storage
 
 *getter*

#### Weapon.contents
 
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

#### Weapon.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### Weapon.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Weapon.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### Weapon.dbref
 
 *Returns the object's dbref on the form #NN.*

#### Weapon.destination
 
 *A wrapper for getting database field `db_destination`.*

#### Weapon.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### Weapon.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### Weapon.home
 
 *A wrapper for getting database field `db_home`.*

#### Weapon.is_connected
 


#### Weapon.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### Weapon.key
 


#### Weapon.location
 
 *Get location*

#### Weapon.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### Weapon.name
 


#### Weapon.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### Weapon.pk
 


#### Weapon.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### Weapon.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### Weapon.`__init__`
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





### Weapon.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L863)]

```python
at_object_creation(self)
```


 *Called at first creation of the object*

### Weapon.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L872)]

```python
reset(self)
```


 *When reset, the weapon is simply deleted, unless it has a place*
 *to return to.*



-------------------

## WeaponRack
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1030)]


 *This object represents a weapon store. When people use the*
 *"get weapon" command on this rack, it will produce one*
 *random weapon from among those registered to exist*
 *on it. This will also set a property on the character*
 *to make sure they can't get more than one at a time.*

 *Attributes to set on this object:*
 - **available_weapons**:  list of prototype-keys from
  WEAPON_PROTOTYPES, the weapons available in this rack.
no_more_weapons_msg - error message to return to accounts
  who already got one weapon from the rack and tries to
  grab another one.


#### WeaponRack.account
 
 *A wrapper for getting database field `db_account`.*

#### WeaponRack.cmdset_storage
 
 *getter*

#### WeaponRack.contents
 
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

#### WeaponRack.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### WeaponRack.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### WeaponRack.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### WeaponRack.dbref
 
 *Returns the object's dbref on the form #NN.*

#### WeaponRack.destination
 
 *A wrapper for getting database field `db_destination`.*

#### WeaponRack.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### WeaponRack.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### WeaponRack.home
 
 *A wrapper for getting database field `db_home`.*

#### WeaponRack.is_connected
 


#### WeaponRack.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### WeaponRack.key
 


#### WeaponRack.location
 
 *Get location*

#### WeaponRack.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### WeaponRack.name
 


#### WeaponRack.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### WeaponRack.pk
 


#### WeaponRack.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### WeaponRack.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### WeaponRack.`__init__`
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





### WeaponRack.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1047)]

```python
at_object_creation(self)
```


 *called at creation*

### WeaponRack.produce_weapon
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1060)]

```python
produce_weapon(self, caller)
```


 *This will produce a new weapon from the rack,*
 *assuming the caller hasn't already gotten one. When*
 *doing so, the caller will get Tagged with the id*
 *of this rack, to make sure they cannot keep*
 *pulling weapons from it indefinitely.*

### WeaponRack.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L56)]

```python
reset(self)
```


 *Resets the object, whatever that may mean.*





