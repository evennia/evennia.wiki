
**Source:** [evennia/contrib/tutorial_world/mob.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L0) | **[^up](evennia.contrib.tutorial_world)**

-------------------

This module implements a simple mobile object with
a very rudimentary AI as well as an aggressive enemy
object based on that mobile class.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[MobCmdSet](evennia.contrib.tutorial_world.mob#mobcmdset)**_
  - [Command](evennia.commands.command#command)
    - _**[CmdMobOnOff](evennia.contrib.tutorial_world.mob#cmdmobonoff)**_
- [TutorialObject](evennia.contrib.tutorial_world.objects#tutorialobject)
  - _**[Mob](evennia.contrib.tutorial_world.mob#mob)**_

-------------------

*No functions found.*

-------------------

## CmdMobOnOff
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L16)]


 > Activates/deactivates Mob

 > Usage:
  mobon <mob>
  moboff <mob>

 > This turns the mob from active (alive) mode
 > to inactive (dead) mode. It is used during
 > building to  activate the mob once it's
 > prepared.



### CmdMobOnOff.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdMobOnOff.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L33)]

```python
func(self)
```


 > Uses the mob's set_alive/set_dead methods
 > to turn on/off the mob."



-------------------

## Mob
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L57)]


 > This is a state-machine AI mobile. It has several states which are
 > controlled from setting various Attributes. All default to True:

 - **patrolling**:  if set, the mob will move randomly
  from room to room, but preferring to not return
  the way it came. If unset, the mob will remain
  stationary (idling) until attacked.
 - **aggressive**:  if set, will attack Characters in
  the same room using whatever Weapon it
  carries (see tutorial_world.objects.Weapon).
  if unset, the mob will never engage in combat
  no matter what.
 - **hunting**:  if set, the mob will pursue enemies trying
  to flee from it, so it can enter combat. If unset,
  it will return to patrolling/idling if fled from.
 - **immortal**:  If set, the mob cannot take any damage.
 - **irregular_echoes**:  list of strings the mob generates at irregular intervals.
 - **desc_alive**:  the physical description while alive
 - **desc_dead**:  the physical descripion while dead
 - **send_defeated_to**:  unique key/alias for location to send defeated enemies to
 - **defeat_msg**:  message to echo to defeated opponent
 - **defeat_msg_room**:  message to echo to room. Accepts %s as the name of the defeated.
 - **hit_msg**:  message to echo when this mob is hit. Accepts %s for the mob's key.
 - **weapon_ineffective_msg**:  message to echo for useless attacks
 - **death_msg**:  message to echo to room when this mob dies.
 - **patrolling_pace**:  how many seconds per tick, when patrolling
 - **aggressive_pace**:    -"-         attacking
 - **hunting_pace**:       -"-         hunting
 - **death_pace**:         -"-         returning to life when dead

field 'home' - the home location should set to someplace inside
  the patrolling area. The mob will use this if it should
  happen to roam into a room with no exits.


#### Mob.cmdset_storage
 
 > getter

#### Mob.contents
 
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

#### Mob.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### Mob.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Mob.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### Mob.dbref
 
 > Returns the object's dbref on the form #NN.

#### Mob.destination
 
 > A wrapper for getting database field `db_destination`.

#### Mob.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### Mob.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### Mob.home
 
 > A wrapper for getting database field `db_home`.

#### Mob.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### Mob.key
 
 > A wrapper for getting database field `db_key`.

#### Mob.location
 
 > Get location

#### Mob.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### Mob.name
 


#### Mob.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### Mob.pk
 


#### Mob.player
 
 > A wrapper for getting database field `db_player`.

#### Mob.sessions
 
 > Retrieve sessions connected to this object.

#### Mob.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### Mob.`__init__`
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





### Mob.at_hit
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L381)]

```python
at_hit(self, weapon, attacker, damage)
```


 > Someone landed a hit on us. Check our status
 > and start attacking if not already doing so.

### Mob.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L94)]

```python
at_init(self)
```


 > When initialized from cache (after a server reboot), set up
 > the AI state.

### Mob.at_new_arrival
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L405)]

```python
at_new_arrival(self, new_character)
```


 > This is triggered whenever a new character enters the room.
 > This is called by the TutorialRoom the mob stands in and
 > allows it to be aware of changes immediately without needing
 > to poll for them all the time. For example, the mob can react
 > right away, also when patrolling on a very slow ticker.

### Mob.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L105)]

```python
at_object_creation(self)
```


 > Called the first time the object is created.
 > We set up the base properties and flags here.

### Mob.do_attack
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L345)]

```python
do_attack(self, *args, **kwargs)
```


 > Called regularly when in attacking mode. In attacking mode
 > the mob will bring its weapons to bear on any targets
 > in the room.

### Mob.do_hunting
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L313)]

```python
do_hunting(self, *args, **kwargs)
```


 > Called regularly when in hunting mode. In hunting mode the mob
 > scans adjacent rooms for enemies and moves towards them to
 > attack if possible.

### Mob.do_patrol
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L285)]

```python
do_patrol(self, *args, **kwargs)
```


 > Called repeatedly during patrolling mode.  In this mode, the
 > mob scans its surroundings and randomly chooses a viable exit.
 > One should lock exits with the traverse:has_player() lock in
 > order to block the mob from moving outside its area while
 > allowing player-controlled characters to move normally.

### Mob.set_alive
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L208)]

```python
set_alive(self, *args, **kwargs)
```


 > Set the mob to "alive" mode. This effectively
 > resurrects it from the dead state.

### Mob.set_dead
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L223)]

```python
set_dead(self)
```


 > Set the mob to "dead" mode. This turns it off
 > and makes sure it can take no more damage.
 > It also starts a ticker for when it will return.

### Mob.start_attacking
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L273)]

```python
start_attacking(self)
```


 > Start the attacking state

### Mob.start_hunting
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L261)]

```python
start_hunting(self)
```


 > Start the hunting state

### Mob.start_idle
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L238)]

```python
start_idle(self)
```


 > Starts just standing around. This will kill
 > the ticker and do nothing more.

### Mob.start_patrolling
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L245)]

```python
start_patrolling(self)
```


 > Start the patrolling state by
 > registering us with the ticker-handler
 > at a leasurely pace.



-------------------

## MobCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L50)]


 > Holds the admin command controlling the mob



### MobCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L160)]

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





### MobCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/mob.py#L54)]

```python
at_cmdset_creation(self)
```








