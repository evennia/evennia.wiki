
**Source:** [evennia/contrib/slow_exit.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/slow_exit.py#L0) | **[^up](evennia.contrib)**

-------------------

Slow Exit typeclass

Contribution - Griatch 2014


This is an example of an Exit-type that delays its traversal.This
simulates slow movement, common in many different types of games. The
contrib also contains two commands, CmdSetSpeed and CmdStop for changing
the movement speed and abort an ongoing traversal, respectively.

To try out an exit of this type, you could connect two existing rooms
using something like this:

@open north:contrib.slow_exit.SlowExit = <destination>


Installation:

To make all new exits of this type, add the following line to your
settings:

BASE_EXIT_TYPECLASS = "contrib.slow_exit.SlowExit"

To get the ability to change your speed and abort your movement,
simply import and add CmdSetSpeed and CmdStop from this module to your
default cmdset (see tutorials on how to do this if you are unsure).

Notes:

This implementation is efficient but not persistent; so incomplete
movement will be lost in a server reload. This is acceptable for most
game types - to simulate longer travel times (more than the couple of
seconds assumed here), a more persistent variant using Scripts or the
TickerHandler might be better.

-------------------

**Module global variables**

- **SPEED_DESCS**
- **MOVE_DELAY**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [Command](evennia.commands.command#command)
    - _**[CmdSetSpeed](evennia.contrib.slow_exit#cmdsetspeed)**_
    - _**[CmdStop](evennia.contrib.slow_exit#cmdstop)**_
- [DefaultObject](evennia.objects.objects#defaultobject)
  - [DefaultExit](evennia.objects.objects#defaultexit)
    - _**[SlowExit](evennia.contrib.slow_exit#slowexit)**_

-------------------

*No functions found.*

-------------------

## CmdSetSpeed
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/slow_exit.py#L91)]


 > set your movement speed

 > Usage:
  setspeed stroll|walk|run|sprint

 > This will set your movement speed, determining how long time
 > it takes to traverse exits. If no speed is set, 'walk' speed
 > is assumed.



### CmdSetSpeed.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdSetSpeed.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/slow_exit.py#L104)]

```python
func(self)
```


 > Simply sets an Attribute used by the SlowExit above.



-------------------

## CmdStop
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/slow_exit.py#L122)]


 > stop moving

 > Usage:
  stop

 > Stops the current movement, if any.



### CmdStop.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdStop.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/slow_exit.py#L133)]

```python
func(self)
```


 > This is a very simple command, using the
 > stored deferred from the exit traversal above.



-------------------

## SlowExit
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/slow_exit.py#L46)]


 > This overloads the way moving happens.


#### SlowExit.cmdset_storage
 
 > getter

#### SlowExit.contents
 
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

#### SlowExit.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### SlowExit.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### SlowExit.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### SlowExit.dbref
 
 > Returns the object's dbref on the form #NN.

#### SlowExit.destination
 
 > A wrapper for getting database field `db_destination`.

#### SlowExit.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### SlowExit.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### SlowExit.home
 
 > A wrapper for getting database field `db_home`.

#### SlowExit.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### SlowExit.key
 
 > A wrapper for getting database field `db_key`.

#### SlowExit.location
 
 > Get location

#### SlowExit.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### SlowExit.name
 


#### SlowExit.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### SlowExit.pk
 


#### SlowExit.player
 
 > A wrapper for getting database field `db_player`.

#### SlowExit.sessions
 
 > Retrieve sessions connected to this object.

#### SlowExit.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### SlowExit.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L199)]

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





### SlowExit.at_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/slow_exit.py#L50)]

```python
at_traverse(self, traversing_object, target_location)
```


 > Implements the actual traversal, using utils.delay to delay the move_to.





