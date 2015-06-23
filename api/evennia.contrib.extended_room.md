
**Source:** [evennia/contrib/extended_room.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L0) | **[^up](evennia.contrib)**

-------------------

Extended Room

Evennia Contribution - Griatch 2012

This is an extended Room typeclass for Evennia. It is supported
by an extended `Look` command and an extended `@desc` command, also
in this module.


Features:

1) Time-changing description slots

This allows to change the full description text the room shows
depending on larger time variations. Four seasons (spring, summer,
autumn and winter) are used by default. The season is calculated
on-demand (no Script or timer needed) and updates the full text block.

There is also a general description which is used as fallback if
one or more of the seasonal descriptions are not set when their
time comes.

An updated `@desc` command allows for setting seasonal descriptions.

The room uses the `evennia.utils.gametime.GameTime` global script. This is
started by default, but if you have deactivated it, you need to
supply your own time keeping mechanism.


2) In-description changing tags

Within each seasonal (or general) description text, you can also embed
time-of-day dependent sections. Text inside such a tag will only show
during that particular time of day. The tags looks like `<timeslot> ...
</timeslot>`. By default there are four timeslots per day - morning,
afternoon, evening and night.


3) Details

The Extended Room can be "detailed" with special keywords. This makes
use of a special `Look` command. Details are "virtual" targets to look
at, without there having to be a database object created for it. The
Details are simply stored in a dictionary on the room and if the look
command cannot find an object match for a `look <target>` command it
will also look through the available details at the current location
if applicable. An extended `@desc` command is used to set details.


4) Extra commands

  CmdExtendedLook - look command supporting room details
  CmdExtendedDesc - @desc command allowing to add seasonal descs and details,
                    as well as listing them
  CmdGameTime     - A simple `time` command, displaying the current
                    time and season.


Installation/testing:

1) Add `CmdExtendedLook`, `CmdExtendedDesc` and `CmdGameTime` to the default `cmdset`
   (see Wiki for how to do this).
2) `@dig` a room of type `contrib.extended_room.ExtendedRoom` (or make it the
   default room type)
3) Use `@desc` and `@detail` to customize the room, then play around!

-------------------

**Module global variables**

- **DAY_BOUNDARIES**
- **REGEXMAP**
- **HOURS_PER_DAY**
- **MONTHS_PER_YEAR**
- **RE_NIGHT**
- **RE_MORNING**
- **RE_AFTERNOON**
- **SEASONAL_BOUNDARIES**
- **RE_EVENING**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- [CmdDesc](evennia.commands.default.building#cmddesc)
  - _**[CmdExtendedDesc](evennia.contrib.extended_room#cmdextendeddesc)**_
- [CmdLook](evennia.commands.default.general#cmdlook)
  - _**[CmdExtendedLook](evennia.contrib.extended_room#cmdextendedlook)**_
- [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
  - _**[CmdGameTime](evennia.contrib.extended_room#cmdgametime)**_
- [DefaultObject](evennia.objects.objects#defaultobject)
  - [DefaultRoom](evennia.objects.objects#defaultroom)
    - _**[ExtendedRoom](evennia.contrib.extended_room#extendedroom)**_

-------------------

*No functions found.*

-------------------

## CmdExtendedDesc
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L327)]


 > `@desc` - describe an object or room.

 > Usage:
  @desc[/switch] [<obj> =] <description>
  @detail[/del] [<key> = <description>]


 > Switches for `@desc`:
  spring  - set description for <season> in current room.
  summer
  autumn
  winter

 > Switch for `@detail`:
  del   - delete a named detail.

 > Sets the "desc" attribute on an object. If an object is not given,
 > describe the current room.

 > The alias `@detail` allows to assign a "detail" (a non-object
 > target for the `look` command) to the current room (only).

 > You can also embed special time markers in your room description, like this:

  ```
  <night>In the darkness, the forest looks foreboding.</night>.
  ```

 > Text marked this way will only display when the server is truly at the given
 > timeslot. The available times are night, morning, afternoon and evening.

 > Note that `@detail`, seasons and time-of-day slots only work on rooms in this
 > version of the `@desc` command.



### CmdExtendedDesc.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdExtendedDesc.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L371)]

```python
func(self)
```


 > Define extended command

### CmdExtendedDesc.reset_times
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L366)]

```python
reset_times(self, obj)
```


 > By deleteting the caches we force a re-load.



-------------------

## CmdExtendedLook
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L270)]


 > look

 > Usage:
  look
  look <obj>
  look <room detail>
  look *<player>

 > Observes your location, details at your location or objects in your vicinity.



### CmdExtendedLook.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdExtendedLook.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L282)]

```python
func(self)
```


 > Handle the looking - add fallback to details.



-------------------

## CmdGameTime
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L463)]


 > Check the game time

 > Usage:
  time

 > Shows the current in-game time and season.



### CmdGameTime.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdGameTime.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L476)]

```python
func(self)
```


 > Reads time info from current room



-------------------

## ExtendedRoom
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L103)]


 > This room implements a more advanced `look` functionality depending on
 > time. It also allows for "details", together with a slightly modified
 > look command.


#### ExtendedRoom.cmdset_storage
 
 > getter

#### ExtendedRoom.contents
 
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

#### ExtendedRoom.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### ExtendedRoom.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### ExtendedRoom.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### ExtendedRoom.dbref
 
 > Returns the object's dbref on the form #NN.

#### ExtendedRoom.destination
 
 > A wrapper for getting database field `db_destination`.

#### ExtendedRoom.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### ExtendedRoom.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### ExtendedRoom.home
 
 > A wrapper for getting database field `db_home`.

#### ExtendedRoom.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### ExtendedRoom.key
 
 > A wrapper for getting database field `db_key`.

#### ExtendedRoom.location
 
 > Get location

#### ExtendedRoom.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### ExtendedRoom.name
 


#### ExtendedRoom.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### ExtendedRoom.pk
 


#### ExtendedRoom.player
 
 > A wrapper for getting database field `db_player`.

#### ExtendedRoom.sessions
 
 > Retrieve sessions connected to this object.

#### ExtendedRoom.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### ExtendedRoom.`__init__`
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





### ExtendedRoom.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L109)]

```python
at_object_creation(self)
```


 > Called when room is first created only.

### ExtendedRoom.get_time_and_season
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L127)]

```python
get_time_and_season(self)
```


 > Calculate the current time and season ids.

### ExtendedRoom.replace_timeslots
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L159)]

```python
replace_timeslots(self, raw_desc, curr_time)
```


 > Filter so that only time markers `<timeslot>...</timeslot>` of
 > the correct timeslot remains in the description.

#### Args:
 - **raw_desc** (str):  The unmodified description.
 - **curr_time** (str):  A timeslot identifier.

#### Returns:
 - **description** (str):  A possibly moified description.

### ExtendedRoom.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L212)]

```python
return_appearance(self, looker)
```


 > This is called when e.g. the look command wants to retrieve
 > the description of this object.

#### Args:
 - **looker** (Object):  The object looking at us.

#### Returns:
 - **description** (str):  Our description.

### ExtendedRoom.return_detail
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/extended_room.py#L180)]

```python
return_detail(self, key)
```


 > This will attempt to match a "detail" to look for in the room.

#### Args:
 - **key** (str):  A detail identifier.

#### Returns:
 - **detail** (str or None):  A detail mathing the given key.

#### Notes:
A detail is a way to offer more things to look at in a room
without having to add new objects. For this to work, we
require a custom `look` command that allows for `look
<detail>` - the look command should defer to this method on
the current location (if it exists) before giving up on
finding the target.

Details are not season-sensitive, but are parsed for timeslot
markers.





