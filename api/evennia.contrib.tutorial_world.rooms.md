
**Source:** [evennia/contrib/tutorial_world/rooms.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L0) | **[^up](evennia.contrib.tutorial_world)**

-------------------

Room Typeclasses for the TutorialWorld.

This defines special types of Rooms available in the tutorial. To keep
everything in one place we define them together with the custom
commands needed to control them. Those commands could also have been
in a separate module (e.g. if they could have been re-used elsewhere.)

-------------------

**Module global variables**

- **WEATHER_STRINGS**
- **SUPERUSER_WARNING**
- **BRIDGE_POS_MESSAGES**
- **BRIDGE_MOODS**
- **FALL_MESSAGE**
- **BRIDGE_WEATHER**
- **DARK_MESSAGES**
- **ALREADY_LIGHTSOURCE**
- **FOUND_LIGHTSOURCE**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[BridgeCmdSet](evennia.contrib.tutorial_world.rooms#bridgecmdset)**_
    - _**[DarkCmdSet](evennia.contrib.tutorial_world.rooms#darkcmdset)**_
    - _**[TutorialRoomCmdSet](evennia.contrib.tutorial_world.rooms#tutorialroomcmdset)**_
  - [Command](evennia.commands.command#command)
    - _**[CmdBridgeHelp](evennia.contrib.tutorial_world.rooms#cmdbridgehelp)**_
    - _**[CmdDarkHelp](evennia.contrib.tutorial_world.rooms#cmddarkhelp)**_
    - _**[CmdDarkNoMatch](evennia.contrib.tutorial_world.rooms#cmddarknomatch)**_
    - _**[CmdEast](evennia.contrib.tutorial_world.rooms#cmdeast)**_
    - _**[CmdLookBridge](evennia.contrib.tutorial_world.rooms#cmdlookbridge)**_
    - _**[CmdLookDark](evennia.contrib.tutorial_world.rooms#cmdlookdark)**_
    - _**[CmdTutorial](evennia.contrib.tutorial_world.rooms#cmdtutorial)**_
    - _**[CmdWest](evennia.contrib.tutorial_world.rooms#cmdwest)**_
- [CmdLook](evennia.commands.default.general#cmdlook)
  - _**[CmdTutorialLook](evennia.contrib.tutorial_world.rooms#cmdtutoriallook)**_
- [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
  - _**[CmdTutorialSetDetail](evennia.contrib.tutorial_world.rooms#cmdtutorialsetdetail)**_
- [TutorialObject](evennia.contrib.tutorial_world.objects#tutorialobject)
  - [LightSource](evennia.contrib.tutorial_world.objects#lightsource)
- [DefaultObject](evennia.objects.objects#defaultobject)
  - [DefaultRoom](evennia.objects.objects#defaultroom)
    - _**[TutorialRoom](evennia.contrib.tutorial_world.rooms#tutorialroom)**_
      - _**[DarkRoom](evennia.contrib.tutorial_world.rooms#darkroom)**_
      - _**[IntroRoom](evennia.contrib.tutorial_world.rooms#introroom)**_
      - _**[OutroRoom](evennia.contrib.tutorial_world.rooms#outroroom)**_
      - _**[TeleportRoom](evennia.contrib.tutorial_world.rooms#teleportroom)**_
      - _**[WeatherRoom](evennia.contrib.tutorial_world.rooms#weatherroom)**_
        - _**[BridgeRoom](evennia.contrib.tutorial_world.rooms#bridgeroom)**_

-------------------

*No functions found.*

-------------------

## BridgeCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L616)]


 *This groups the bridge commands. We will store it on the room.*



### BridgeCmdSet.`__init__`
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

## BridgeRoom
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L645)]


 *The bridge room implements an unsafe bridge. It also enters the player into*
 *a state where they get new commands so as to try to cross the bridge.*

We want this to result in the account getting a special set of
commands related to crossing the bridge. The result is that it
will take several steps to cross it, despite it being represented
by only a single room.

We divide the bridge into steps:

  self.db.west_exit     -   -  |  -   -     self.db.east_exit
  0   1  2  3   4

The position is handled by a variable stored on the character
when entering and giving special move commands will
increase/decrease the counter until the bridge is crossed.

We also has self.db.fall_exit, which points to a gathering
location to end up if we happen to fall off the bridge (used by
the CmdLookBridge command).


#### BridgeRoom.account
 
 *A wrapper for getting database field `db_account`.*

#### BridgeRoom.cmdset_storage
 
 *getter*

#### BridgeRoom.contents
 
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

#### BridgeRoom.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### BridgeRoom.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### BridgeRoom.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### BridgeRoom.dbref
 
 *Returns the object's dbref on the form #NN.*

#### BridgeRoom.destination
 
 *A wrapper for getting database field `db_destination`.*

#### BridgeRoom.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### BridgeRoom.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### BridgeRoom.home
 
 *A wrapper for getting database field `db_home`.*

#### BridgeRoom.is_connected
 


#### BridgeRoom.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### BridgeRoom.key
 


#### BridgeRoom.location
 
 *Get location*

#### BridgeRoom.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### BridgeRoom.name
 


#### BridgeRoom.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### BridgeRoom.pk
 


#### BridgeRoom.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### BridgeRoom.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### BridgeRoom.`__init__`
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

## CmdBridgeHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L596)]


 *Overwritten help command while on the bridge.*



### CmdBridgeHelp.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdDarkHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L818)]


 *Help command for the dark state.*



### CmdDarkHelp.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdDarkNoMatch
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L838)]


 *This is a system command. Commands with special keys are used to*
 *override special sitations in the game. The CMD_NOMATCH is used*
 *when the given command is not found in the current command set (it*
 *replaces Evennia's default behavior or offering command*
 *suggestions)*



### CmdDarkNoMatch.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdEast
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L419)]


 *Go eastwards across the bridge.*

 *Tutorial info:*
  This command relies on the caller having two Attributes
 - **** (assigned by the room when entering): 
  - east_exit: a unique name or dbref to the room to go to
  when exiting east.
  - west_exit: a unique name or dbref to the room to go to
  when exiting west.
The room must also have the following Attributes
  - tutorial_bridge_posistion: the current position on
  on the bridge, 0 - 4.



### CmdEast.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdLookBridge
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L546)]


 *looks around at the bridge.*

 *Tutorial info:*
  This command assumes that the room has an Attribute
  "fall_exit", a unique name or dbref to the place they end upp
  if they fall off the bridge.



### CmdLookBridge.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdLookDark
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L772)]


 *Look around in darkness*

 *Usage:*
  look

 *Look around in the darkness, trying*
 *to find something.*



### CmdLookDark.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdTutorial
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L41)]


 *Get help during the tutorial*

 *Usage:*
  tutorial [obj]

 *This command allows you to get behind-the-scenes info*
 *about an object or the current location.*



### CmdTutorial.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdTutorialLook
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L125)]


 *looks at the room and on details*

 *Usage:*
  look <obj>
  look <room detail>
  look *<account>

 *Observes your location, details at your location or objects*
 *in your vicinity.*

 *Tutorial: This is a child of the default Look command, that also*
 *allows us to look at "details" in the room.  These details are*
 *things to examine and offers some extra description without*
 *actually having to be actual database objects. It uses the*
 *return_detail() hook on TutorialRooms for this.*



### CmdTutorialLook.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdTutorialSetDetail
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L82)]


 *sets a detail on a room*

 *Usage:*
  @detail <key> = <description>
  @detail <key>;<alias>;... = description

#### Example:
  @detail walls = The walls are covered in ...
  @detail castle;ruin;tower = The distant ruin ...

 *This sets a "detail" on the object this command is defined on*
 *(TutorialRoom for this tutorial). This detail can be accessed with*
 *the TutorialRoomLook command sitting on TutorialRoom objects (details*
 *are set as a simple dictionary on the room). This is a Builder command.*

 *We custom parse the key for the ;-separator in order to create*
 *multiple aliases to the detail all at once.*



### CmdTutorialSetDetail.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdWest
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L466)]


 *Go westwards across the bridge.*

 *Tutorial info:*
  This command relies on the caller having two Attributes
 - **** (assigned by the room when entering): 
  - east_exit: a unique name or dbref to the room to go to
  when exiting east.
  - west_exit: a unique name or dbref to the room to go to
  when exiting west.
The room must also have the following property:
  - tutorial_bridge_posistion: the current position on
  on the bridge, 0 - 4.



### CmdWest.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## DarkCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L858)]


 *Groups the commands of the dark room together.  We also import the*
 *default say command here so that players can still talk in the*
 *darkness.*

 *We give the cmdset the mergetype "Replace" to make sure it*
 *completely replaces whichever command set it is merged onto*
 *(usually the default cmdset)*



### DarkCmdSet.`__init__`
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

## DarkRoom
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L884)]


 *A dark room. This tries to start the DarkState script on all*
 *objects entering. The script is responsible for making sure it is*
 *valid (that is, that there is no light source shining in the room).*

 *The is_lit Attribute is used to define if the room is currently lit*
 *or not, so as to properly echo state changes.*

 *Since this room (in the tutorial) is meant as a sort of catch-all,*
 *we also make sure to heal characters ending up here, since they*
 *may have been beaten up by the ghostly apparition at this point.*


#### DarkRoom.account
 
 *A wrapper for getting database field `db_account`.*

#### DarkRoom.cmdset_storage
 
 *getter*

#### DarkRoom.contents
 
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

#### DarkRoom.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DarkRoom.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DarkRoom.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DarkRoom.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DarkRoom.destination
 
 *A wrapper for getting database field `db_destination`.*

#### DarkRoom.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### DarkRoom.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### DarkRoom.home
 
 *A wrapper for getting database field `db_home`.*

#### DarkRoom.is_connected
 


#### DarkRoom.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### DarkRoom.key
 


#### DarkRoom.location
 
 *Get location*

#### DarkRoom.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DarkRoom.name
 


#### DarkRoom.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DarkRoom.pk
 


#### DarkRoom.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### DarkRoom.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### DarkRoom.`__init__`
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

## IntroRoom
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L366)]


 *Intro room*

 *properties to customize:*
char_health - integer > 0 (default 20)


#### IntroRoom.account
 
 *A wrapper for getting database field `db_account`.*

#### IntroRoom.cmdset_storage
 
 *getter*

#### IntroRoom.contents
 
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

#### IntroRoom.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### IntroRoom.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### IntroRoom.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### IntroRoom.dbref
 
 *Returns the object's dbref on the form #NN.*

#### IntroRoom.destination
 
 *A wrapper for getting database field `db_destination`.*

#### IntroRoom.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### IntroRoom.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### IntroRoom.home
 
 *A wrapper for getting database field `db_home`.*

#### IntroRoom.is_connected
 


#### IntroRoom.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### IntroRoom.key
 


#### IntroRoom.location
 
 *Get location*

#### IntroRoom.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### IntroRoom.name
 


#### IntroRoom.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### IntroRoom.pk
 


#### IntroRoom.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### IntroRoom.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### IntroRoom.`__init__`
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

## OutroRoom
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L1075)]


 *Outro room.*

 *Called when exiting the tutorial, cleans the*
 *character of tutorial-related attributes.*


#### OutroRoom.account
 
 *A wrapper for getting database field `db_account`.*

#### OutroRoom.cmdset_storage
 
 *getter*

#### OutroRoom.contents
 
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

#### OutroRoom.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### OutroRoom.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### OutroRoom.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### OutroRoom.dbref
 
 *Returns the object's dbref on the form #NN.*

#### OutroRoom.destination
 
 *A wrapper for getting database field `db_destination`.*

#### OutroRoom.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### OutroRoom.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### OutroRoom.home
 
 *A wrapper for getting database field `db_home`.*

#### OutroRoom.is_connected
 


#### OutroRoom.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### OutroRoom.key
 


#### OutroRoom.location
 
 *Get location*

#### OutroRoom.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### OutroRoom.name
 


#### OutroRoom.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### OutroRoom.pk
 


#### OutroRoom.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### OutroRoom.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### OutroRoom.`__init__`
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

## TeleportRoom
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L1005)]


 *Teleporter - puzzle room.*

 *Important attributes (set at creation):*
  puzzle_key    - which attr to look for on character
  puzzle_value  - what char.db.puzzle_key must be set to
  success_teleport_to -  where to teleport in case if success
  success_teleport_msg - message to echo while teleporting to success
  failure_teleport_to - where to teleport to in case of failure
  failure_teleport_msg - message to echo while teleporting to failure


#### TeleportRoom.account
 
 *A wrapper for getting database field `db_account`.*

#### TeleportRoom.cmdset_storage
 
 *getter*

#### TeleportRoom.contents
 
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

#### TeleportRoom.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### TeleportRoom.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### TeleportRoom.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### TeleportRoom.dbref
 
 *Returns the object's dbref on the form #NN.*

#### TeleportRoom.destination
 
 *A wrapper for getting database field `db_destination`.*

#### TeleportRoom.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### TeleportRoom.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### TeleportRoom.home
 
 *A wrapper for getting database field `db_home`.*

#### TeleportRoom.is_connected
 


#### TeleportRoom.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### TeleportRoom.key
 


#### TeleportRoom.location
 
 *Get location*

#### TeleportRoom.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### TeleportRoom.name
 


#### TeleportRoom.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### TeleportRoom.pk
 


#### TeleportRoom.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### TeleportRoom.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### TeleportRoom.`__init__`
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

## TutorialRoom
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L221)]


 *This is the base room type for all rooms in the tutorial world.*
 *It defines a cmdset on itself for reading tutorial info about the location.*


#### TutorialRoom.account
 
 *A wrapper for getting database field `db_account`.*

#### TutorialRoom.cmdset_storage
 
 *getter*

#### TutorialRoom.contents
 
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

#### TutorialRoom.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### TutorialRoom.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### TutorialRoom.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### TutorialRoom.dbref
 
 *Returns the object's dbref on the form #NN.*

#### TutorialRoom.destination
 
 *A wrapper for getting database field `db_destination`.*

#### TutorialRoom.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### TutorialRoom.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### TutorialRoom.home
 
 *A wrapper for getting database field `db_home`.*

#### TutorialRoom.is_connected
 


#### TutorialRoom.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### TutorialRoom.key
 


#### TutorialRoom.location
 
 *Get location*

#### TutorialRoom.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### TutorialRoom.name
 


#### TutorialRoom.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### TutorialRoom.pk
 


#### TutorialRoom.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### TutorialRoom.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### TutorialRoom.`__init__`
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

## TutorialRoomCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L204)]


 *Implements the simple tutorial cmdset. This will overload the look*
 *command in the default CharacterCmdSet since it has a higher*
 *priority (ChracterCmdSet has prio 0)*



### TutorialRoomCmdSet.`__init__`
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

## WeatherRoom
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/tutorial_world/rooms.py#L306)]


 *This should probably better be called a rainy room...*

 *This sets up an outdoor room typeclass. At irregular intervals,*
 *the effects of weather will show in the room. Outdoor rooms should*
 *inherit from this.*


#### WeatherRoom.account
 
 *A wrapper for getting database field `db_account`.*

#### WeatherRoom.cmdset_storage
 
 *getter*

#### WeatherRoom.contents
 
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

#### WeatherRoom.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### WeatherRoom.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### WeatherRoom.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### WeatherRoom.dbref
 
 *Returns the object's dbref on the form #NN.*

#### WeatherRoom.destination
 
 *A wrapper for getting database field `db_destination`.*

#### WeatherRoom.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### WeatherRoom.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### WeatherRoom.home
 
 *A wrapper for getting database field `db_home`.*

#### WeatherRoom.is_connected
 


#### WeatherRoom.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### WeatherRoom.key
 


#### WeatherRoom.location
 
 *Get location*

#### WeatherRoom.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### WeatherRoom.name
 


#### WeatherRoom.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### WeatherRoom.pk
 


#### WeatherRoom.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### WeatherRoom.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### WeatherRoom.`__init__`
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









