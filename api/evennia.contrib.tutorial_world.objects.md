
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L183)]


 > A climbable object. All that is special about it is that it has
 > the "climb" command available on it.


#### Climbable.cmdset_storage
 
 > getter

#### Climbable.contents
 
 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### Climbable.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### Climbable.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Climbable.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### Climbable.dbref
 
 > Returns the object's dbref on the form #NN.

#### Climbable.destination
 
 > A wrapper for getting database field `db_destination`.

#### Climbable.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### Climbable.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### Climbable.home
 
 > A wrapper for getting database field `db_home`.

#### Climbable.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### Climbable.key
 
 > A wrapper for getting database field `db_key`.

#### Climbable.location
 
 > Get location

#### Climbable.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### Climbable.name
 


#### Climbable.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### Climbable.pk
 


#### Climbable.player
 
 > A wrapper for getting database field `db_player`.

#### Climbable.sessions
 
 > Retrieve sessions connected to this object.

#### Climbable.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### Climbable.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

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





### Climbable.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L189)]

```python
at_object_creation(self)
```


 > Called at initial creation only

### Climbable.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L56)]

```python
reset(self)
```


 > Resets the object, whatever that may mean.



-------------------

## CmdAttack
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L741)]


 > Attack the enemy. Commands:

  stab <enemy>
  slash <enemy>
  parry

 > stab - (thrust) makes a lot of damage but is harder to hit with.
 > slash - is easier to land, but does not make as much damage.
 > parry - forgoes your attack but will make you harder to hit on next
  enemy attack.



### CmdAttack.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdAttack.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L765)]

```python
func(self)
```


 > Implements the stab



-------------------

## CmdClimb
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L143)]


 > Climb an object

 > Usage:
  climb <object>

 > This allows you to climb.



### CmdClimb.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdClimb.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L156)]

```python
func(self)
```


 > Implements function



-------------------

## CmdGetWeapon
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L989)]


 > Usage:
  get weapon

 > This will try to obtain a weapon from the container.



### CmdGetWeapon.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdGetWeapon.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1001)]

```python
func(self)
```


 > Get a weapon from the container. It will
 > itself handle all messages.



-------------------

## CmdLight
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L266)]


 > Creates light where there was none. Something to burn.



### CmdLight.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdLight.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L276)]

```python
func(self)
```


 > Implements the light command. Since this command is designed
 > to sit on a "lightable" object, we operate only on self.obj.



-------------------

## CmdPressButton
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L532)]


 > Presses a button.



### CmdPressButton.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdPressButton.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L545)]

```python
func(self)
```


 > Implements the command



-------------------

## CmdRead
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L71)]


 > Usage:
  read [obj]

 > Read some text of a readable object.



### CmdRead.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdRead.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L83)]

```python
func(self)
```


 > Implements the read command. This simply looks for an
 > Attribute "readable_text" on the object and displays that.



-------------------

## CmdSetClimbable
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L176)]


 > Climbing cmdset



### CmdSetClimbable.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

#### Args:
 - **cmdsetobj** (Session, Player, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Player
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CmdSetClimbable.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L178)]

```python
at_cmdset_creation(self)
```


 > populate set



-------------------

## CmdSetCrumblingWall
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L565)]


 > Group the commands for crumblingWall



### CmdSetCrumblingWall.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

#### Args:
 - **cmdsetobj** (Session, Player, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Player
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CmdSetCrumblingWall.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L570)]

```python
at_cmdset_creation(self)
```


 > called when object is first created.



-------------------

## CmdSetLight
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L289)]


 > CmdSet for the lightsource commands



### CmdSetLight.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

#### Args:
 - **cmdsetobj** (Session, Player, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Player
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CmdSetLight.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L295)]

```python
at_cmdset_creation(self)
```


 > called at cmdset creation



-------------------

## CmdSetReadable
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L104)]


 > A CmdSet for readables.



### CmdSetReadable.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

#### Args:
 - **cmdsetobj** (Session, Player, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Player
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CmdSetReadable.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L108)]

```python
at_cmdset_creation(self)
```


 > Called when the cmdset is created.



-------------------

## CmdSetWeapon
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L839)]


 > Holds the attack command.



### CmdSetWeapon.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

#### Args:
 - **cmdsetobj** (Session, Player, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Player
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CmdSetWeapon.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L841)]

```python
at_cmdset_creation(self)
```


 > called at first object creation.



-------------------

## CmdSetWeaponRack
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1008)]


 > The cmdset for the rack.



### CmdSetWeaponRack.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

#### Args:
 - **cmdsetobj** (Session, Player, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Player
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CmdSetWeaponRack.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1014)]

```python
at_cmdset_creation(self)
```


 > Called at first creation of cmdset



-------------------

## CmdShiftRoot
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L402)]


 > Shifts roots around.

 > Usage:
  shift blue root left/right
  shift red root left/right
  shift yellow root up/down
  shift green root up/down



### CmdShiftRoot.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L153)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdShiftRoot.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L427)]

```python
func(self)
```


 > Implement the command.
  blue/red - vertical roots
  yellow/green - horizontal roots

### CmdShiftRoot.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L421)]

```python
parse(self)
```


 > Custom parser; split input by spaces for simplicity.



-------------------

## CrumblingWall
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L576)]


 > This is a custom Exit.

 > The CrumblingWall can be examined in various ways, but only if a
 > lit light source is in the room. The traversal itself is blocked
 > by a traverse: lock on the exit that only allows passage if a
 > certain attribute is set on the trying player.

 > Important attribute
destination - this property must be set to make this a valid exit
  whenever the button is pushed (this hides it as an exit
  until it actually is)


#### CrumblingWall.cmdset_storage
 
 > getter

#### CrumblingWall.contents
 
 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### CrumblingWall.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### CrumblingWall.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### CrumblingWall.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### CrumblingWall.dbref
 
 > Returns the object's dbref on the form #NN.

#### CrumblingWall.destination
 
 > A wrapper for getting database field `db_destination`.

#### CrumblingWall.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### CrumblingWall.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### CrumblingWall.home
 
 > A wrapper for getting database field `db_home`.

#### CrumblingWall.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### CrumblingWall.key
 
 > A wrapper for getting database field `db_key`.

#### CrumblingWall.location
 
 > Get location

#### CrumblingWall.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### CrumblingWall.name
 


#### CrumblingWall.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### CrumblingWall.pk
 


#### CrumblingWall.player
 
 > A wrapper for getting database field `db_player`.

#### CrumblingWall.sessions
 
 > Retrieve sessions connected to this object.

#### CrumblingWall.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### CrumblingWall.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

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





### CrumblingWall.at_after_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L691)]

```python
at_after_traverse(self, traverser, source_location)
```


 > This is called after we traversed this exit. Cleans up and resets
 > the puzzle.

### CrumblingWall.at_failed_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L700)]

```python
at_failed_traverse(self, traverser)
```


 > This is called if the player fails to pass the Exit.

### CrumblingWall.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L590)]

```python
at_init(self)
```


 > Called when object is recalled from cache.

### CrumblingWall.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L596)]

```python
at_object_creation(self)
```


 > called when the object is first created.

### CrumblingWall.open_wall
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L626)]

```python
open_wall(self)
```


 > This method is called by the push button command once the puzzle
 > is solved. It opens the wall and sets a timer for it to reset
 > itself.

### CrumblingWall.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L704)]

```python
reset(self)
```


 > Called by tutorial world runner, or whenever someone successfully
 > traversed the Exit.

### CrumblingWall.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L661)]

```python
return_appearance(self, caller)
```


 > This is called when someone looks at the wall. We need to echo the
 > current root positions.



-------------------

## LightSource
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L300)]


 > This implements a light source object.

 > When burned out, the object will be deleted.


#### LightSource.cmdset_storage
 
 > getter

#### LightSource.contents
 
 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### LightSource.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### LightSource.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### LightSource.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### LightSource.dbref
 
 > Returns the object's dbref on the form #NN.

#### LightSource.destination
 
 > A wrapper for getting database field `db_destination`.

#### LightSource.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### LightSource.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### LightSource.home
 
 > A wrapper for getting database field `db_home`.

#### LightSource.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### LightSource.key
 
 > A wrapper for getting database field `db_key`.

#### LightSource.location
 
 > Get location

#### LightSource.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### LightSource.name
 


#### LightSource.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### LightSource.pk
 


#### LightSource.player
 
 > A wrapper for getting database field `db_player`.

#### LightSource.sessions
 
 > Retrieve sessions connected to this object.

#### LightSource.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### LightSource.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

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





### LightSource.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L306)]

```python
at_init(self)
```


 > If this is called with the Attribute is_giving_light already
 > set, we know that the timer got killed by a server
 > reload/reboot before it had time to finish. So we kill it here
 > instead. This is the price we pay for the simplicity of the
 > non-persistent delay() method.

### LightSource.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L317)]

```python
at_object_creation(self)
```


 > Called when object is first created.

### LightSource.light
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L350)]

```python
light(self)
```


 > Light this object - this is called by Light command.

### LightSource.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L56)]

```python
reset(self)
```


 > Resets the object, whatever that may mean.



-------------------

## Obelisk
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L207)]


 > This object changes its description randomly, and which is shown
 > determines which order "clue id" is stored on the Character for
 > future puzzles.

 > Important Attribute:
 - **puzzle_descs** (list):  list of descriptions. One of these is
  picked randomly when this object is looked at and its index
  in the list is used as a key for to solve the puzzle.


#### Obelisk.cmdset_storage
 
 > getter

#### Obelisk.contents
 
 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### Obelisk.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### Obelisk.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Obelisk.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### Obelisk.dbref
 
 > Returns the object's dbref on the form #NN.

#### Obelisk.destination
 
 > A wrapper for getting database field `db_destination`.

#### Obelisk.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### Obelisk.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### Obelisk.home
 
 > A wrapper for getting database field `db_home`.

#### Obelisk.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### Obelisk.key
 
 > A wrapper for getting database field `db_key`.

#### Obelisk.location
 
 > Get location

#### Obelisk.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### Obelisk.name
 


#### Obelisk.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### Obelisk.pk
 


#### Obelisk.player
 
 > A wrapper for getting database field `db_player`.

#### Obelisk.sessions
 
 > Retrieve sessions connected to this object.

#### Obelisk.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### Obelisk.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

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





### Obelisk.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L220)]

```python
at_object_creation(self)
```


 > Called when object is created.

### Obelisk.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L56)]

```python
reset(self)
```


 > Resets the object, whatever that may mean.

### Obelisk.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L228)]

```python
return_appearance(self, caller)
```


 > This hook is called by the look command to get the description
 > of the object. We overload it with our own version.



-------------------

## Readable
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L115)]


 > This simple object defines some attributes and


#### Readable.cmdset_storage
 
 > getter

#### Readable.contents
 
 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### Readable.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### Readable.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Readable.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### Readable.dbref
 
 > Returns the object's dbref on the form #NN.

#### Readable.destination
 
 > A wrapper for getting database field `db_destination`.

#### Readable.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### Readable.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### Readable.home
 
 > A wrapper for getting database field `db_home`.

#### Readable.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### Readable.key
 
 > A wrapper for getting database field `db_key`.

#### Readable.location
 
 > Get location

#### Readable.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### Readable.name
 


#### Readable.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### Readable.pk
 


#### Readable.player
 
 > A wrapper for getting database field `db_player`.

#### Readable.sessions
 
 > Retrieve sessions connected to this object.

#### Readable.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### Readable.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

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





### Readable.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L119)]

```python
at_object_creation(self)
```


 > Called when object is created. We make sure to set the needed
 > Attribute and add the readable cmdset.

### Readable.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L56)]

```python
reset(self)
```


 > Resets the object, whatever that may mean.



-------------------

## TutorialObject
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L46)]


 > This is the baseclass for all objects in the tutorial.


#### TutorialObject.cmdset_storage
 
 > getter

#### TutorialObject.contents
 
 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### TutorialObject.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### TutorialObject.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### TutorialObject.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### TutorialObject.dbref
 
 > Returns the object's dbref on the form #NN.

#### TutorialObject.destination
 
 > A wrapper for getting database field `db_destination`.

#### TutorialObject.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### TutorialObject.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### TutorialObject.home
 
 > A wrapper for getting database field `db_home`.

#### TutorialObject.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### TutorialObject.key
 
 > A wrapper for getting database field `db_key`.

#### TutorialObject.location
 
 > Get location

#### TutorialObject.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### TutorialObject.name
 


#### TutorialObject.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### TutorialObject.pk
 


#### TutorialObject.player
 
 > A wrapper for getting database field `db_player`.

#### TutorialObject.sessions
 
 > Retrieve sessions connected to this object.

#### TutorialObject.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### TutorialObject.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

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





### TutorialObject.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L51)]

```python
at_object_creation(self)
```


 > Called when the object is first created.

### TutorialObject.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L56)]

```python
reset(self)
```


 > Resets the object, whatever that may mean.



-------------------

## Weapon
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L846)]


 > This defines a bladed weapon.

 > Important attributes (set at creation):
  hit - chance to hit (0-1)
  parry - chance to parry (0-1)
  damage - base damage given (modified by hit success and
  type of attack) (0-10)


#### Weapon.cmdset_storage
 
 > getter

#### Weapon.contents
 
 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### Weapon.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### Weapon.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Weapon.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### Weapon.dbref
 
 > Returns the object's dbref on the form #NN.

#### Weapon.destination
 
 > A wrapper for getting database field `db_destination`.

#### Weapon.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### Weapon.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### Weapon.home
 
 > A wrapper for getting database field `db_home`.

#### Weapon.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### Weapon.key
 
 > A wrapper for getting database field `db_key`.

#### Weapon.location
 
 > Get location

#### Weapon.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### Weapon.name
 


#### Weapon.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### Weapon.pk
 


#### Weapon.player
 
 > A wrapper for getting database field `db_player`.

#### Weapon.sessions
 
 > Retrieve sessions connected to this object.

#### Weapon.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### Weapon.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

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





### Weapon.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L857)]

```python
at_object_creation(self)
```


 > Called at first creation of the object

### Weapon.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L866)]

```python
reset(self)
```


 > When reset, the weapon is simply deleted, unless it has a place
 > to return to.



-------------------

## WeaponRack
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1019)]


 > This object represents a weapon store. When people use the
 > "get weapon" command on this rack, it will produce one
 > random weapon from among those registered to exist
 > on it. This will also set a property on the character
 > to make sure they can't get more than one at a time.

 > Attributes to set on this object:
 - **available_weapons**:  list of prototype-keys from
  WEAPON_PROTOTYPES, the weapons available in this rack.
no_more_weapons_msg - error message to return to players
  who already got one weapon from the rack and tries to
  grab another one.


#### WeaponRack.cmdset_storage
 
 > getter

#### WeaponRack.contents
 
 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

##### Args:
 - **exclude** (Object):  Object to exclude from returned
  contents list

##### Returns:
 - **contents** (list):  List of contents of this Object.

##### Notes:
Also available as the `contents` property.

#### WeaponRack.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### WeaponRack.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### WeaponRack.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### WeaponRack.dbref
 
 > Returns the object's dbref on the form #NN.

#### WeaponRack.destination
 
 > A wrapper for getting database field `db_destination`.

#### WeaponRack.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### WeaponRack.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### WeaponRack.home
 
 > A wrapper for getting database field `db_home`.

#### WeaponRack.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### WeaponRack.key
 
 > A wrapper for getting database field `db_key`.

#### WeaponRack.location
 
 > Get location

#### WeaponRack.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### WeaponRack.name
 


#### WeaponRack.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### WeaponRack.pk
 


#### WeaponRack.player
 
 > A wrapper for getting database field `db_player`.

#### WeaponRack.sessions
 
 > Retrieve sessions connected to this object.

#### WeaponRack.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### WeaponRack.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L198)]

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





### WeaponRack.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1035)]

```python
at_object_creation(self)
```


 > called at creation

### WeaponRack.produce_weapon
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L1048)]

```python
produce_weapon(self, caller)
```


 > This will produce a new weapon from the rack,
 > assuming the caller hasn't already gotten one. When
 > doing so, the caller will get Tagged with the id
 > of this rack, to make sure they cannot keep
 > pulling weapons from it indefinitely.

### WeaponRack.reset
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/objects.py#L56)]

```python
reset(self)
```


 > Resets the object, whatever that may mean.





