
**Source:** [evennia/contrib/tutorial_world/objects.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L0) | **[^up](evennia.contrib.tutorial_world)**

-------------------

TutorialWorld - basic objects - Griatch 2011

This module holds all "dead" object definitions for
the tutorial world. Object-commands and -cmdsets
are also defined here, together with the object.

Objects:

TutorialObject

TutorialReadable
TutorialClimbable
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

- object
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
      - _**[CrumblingWall](evennia.contrib.tutorial_world.objects#crumblingwall)**_
      - _**[LightSource](evennia.contrib.tutorial_world.objects#lightsource)**_
      - _**[Obelisk](evennia.contrib.tutorial_world.objects#obelisk)**_
      - _**[TutorialClimbable](evennia.contrib.tutorial_world.objects#tutorialclimbable)**_
      - _**[TutorialReadable](evennia.contrib.tutorial_world.objects#tutorialreadable)**_
      - _**[Weapon](evennia.contrib.tutorial_world.objects#weapon)**_
      - _**[WeaponRack](evennia.contrib.tutorial_world.objects#weaponrack)**_
    - [DefaultExit](evennia.objects.objects#defaultexit)
      - _**[CrumblingWall](evennia.contrib.tutorial_world.objects#crumblingwall)**_

-------------------

*No functions found.*

-------------------

## CmdAttack
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L808)]


 *Attack the enemy. Commands:*

  stab <enemy>
  slash <enemy>
  parry

 *stab - (thrust) makes a lot of damage but is harder to hit with.*
 *slash - is easier to land, but does not make as much damage.*
 *parry - forgoes your attack but will make you harder to hit on next*
  enemy attack.



### CmdAttack.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdClimb
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L148)]


 *Climb an object*

 *Usage:*
  climb <object>

 *This allows you to climb.*



### CmdClimb.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdGetWeapon
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1095)]


 *Usage:*
  get weapon

 *This will try to obtain a weapon from the container.*



### CmdGetWeapon.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdLight
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L278)]


 *Creates light where there was none. Something to burn.*



### CmdLight.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdPressButton
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L572)]


 *Presses a button.*



### CmdPressButton.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdRead
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L71)]


 *Usage:*
  read [obj]

 *Read some text of a readable object.*



### CmdRead.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdSetClimbable
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L182)]


 *Climbing cmdset*



### CmdSetClimbable.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L174)]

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







-------------------

## CmdSetCrumblingWall
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L613)]


 *Group the commands for crumblingWall*



### CmdSetCrumblingWall.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L174)]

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







-------------------

## CmdSetLight
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L304)]


 *CmdSet for the lightsource commands*



### CmdSetLight.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L174)]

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







-------------------

## CmdSetReadable
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L104)]


 *A CmdSet for readables.*



### CmdSetReadable.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L174)]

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







-------------------

## CmdSetWeapon
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L924)]


 *Holds the attack command.*



### CmdSetWeapon.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L174)]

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







-------------------

## CmdSetWeaponRack
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1116)]


 *The cmdset for the rack.*



### CmdSetWeaponRack.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L174)]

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







-------------------

## CmdShiftRoot
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L425)]


 *Shifts roots around.*

 *Usage:*
  shift blue root left/right
  shift red root left/right
  shift yellow root up/down
  shift green root up/down



### CmdShiftRoot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CrumblingWall
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L625)]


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







-------------------

## LightSource
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L316)]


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







-------------------

## Obelisk
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L214)]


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







-------------------

## TutorialClimbable
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L190)]


 *A climbable object. All that is special about it is that it has*
 *the "climb" command available on it.*


#### TutorialClimbable.account
 
 *A wrapper for getting database field `db_account`.*

#### TutorialClimbable.cmdset_storage
 
 *getter*

#### TutorialClimbable.contents
 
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

#### TutorialClimbable.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### TutorialClimbable.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### TutorialClimbable.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### TutorialClimbable.dbref
 
 *Returns the object's dbref on the form #NN.*

#### TutorialClimbable.destination
 
 *A wrapper for getting database field `db_destination`.*

#### TutorialClimbable.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### TutorialClimbable.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### TutorialClimbable.home
 
 *A wrapper for getting database field `db_home`.*

#### TutorialClimbable.is_connected
 


#### TutorialClimbable.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### TutorialClimbable.key
 


#### TutorialClimbable.location
 
 *Get location*

#### TutorialClimbable.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### TutorialClimbable.name
 


#### TutorialClimbable.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### TutorialClimbable.pk
 


#### TutorialClimbable.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### TutorialClimbable.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### TutorialClimbable.`__init__`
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







-------------------

## TutorialObject
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L45)]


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







-------------------

## TutorialReadable
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L116)]


 *This simple object defines some attributes and*


#### TutorialReadable.account
 
 *A wrapper for getting database field `db_account`.*

#### TutorialReadable.cmdset_storage
 
 *getter*

#### TutorialReadable.contents
 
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

#### TutorialReadable.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### TutorialReadable.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### TutorialReadable.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### TutorialReadable.dbref
 
 *Returns the object's dbref on the form #NN.*

#### TutorialReadable.destination
 
 *A wrapper for getting database field `db_destination`.*

#### TutorialReadable.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### TutorialReadable.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### TutorialReadable.home
 
 *A wrapper for getting database field `db_home`.*

#### TutorialReadable.is_connected
 


#### TutorialReadable.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### TutorialReadable.key
 


#### TutorialReadable.location
 
 *Get location*

#### TutorialReadable.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### TutorialReadable.name
 


#### TutorialReadable.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### TutorialReadable.pk
 


#### TutorialReadable.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### TutorialReadable.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### TutorialReadable.`__init__`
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







-------------------

## Weapon
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L932)]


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







-------------------

## WeaponRack
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1128)]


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









