
**Source:** [evennia/contrib/talking_npc.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/talking_npc.py#L0) | **[^up](evennia.contrib)**

-------------------

Evennia Talkative NPC

Contribution - Griatch 2011

This is a simple NPC object capable of holding a simple menu-driven
conversation. Create it by creating an object of typeclass
contrib.talking_npc.TalkingNPC, For example using @create:

 @create John : contrib.talking_npc.TalkingNPC

Walk up to it and give the talk command to strike up a conversation.
If there are many talkative npcs in the same room you will get to
choose which one's talk command to call (Evennia handles this
automatically).

Note that this is only a prototype class, showcasing the uses of the
menusystem module. It is NOT a full mob implementation.

-------------------

**Module global variables**

- **CONV**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[TalkingCmdSet](evennia.contrib.talking_npc#talkingcmdset)**_
- [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
  - _**[CmdTalk](evennia.contrib.talking_npc#cmdtalk)**_
- [ObjectDB](evennia.objects.models#objectdb)
  - [DefaultObject](evennia.objects.objects#defaultobject)
    - _**[TalkingNPC](evennia.contrib.talking_npc#talkingnpc)**_

-------------------

*No functions found.*

-------------------

## CmdTalk
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/talking_npc.py#L31)]


 > talks to an npc

 > Usage:
  talk

 > This command is only available if a talkative non-player-character (NPC)
 > is actually present. It will strike up a conversation with that NPC
 > and give you options on what to talk about.



### CmdTalk.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdTalk.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/talking_npc.py#L46)]

```python
func(self)
```


 > Implements the command.



-------------------

## TalkingCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/talking_npc.py#L69)]


 > Stores the talk command.



### TalkingCmdSet.`__init__`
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





### TalkingCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/talking_npc.py#L73)]

```python
at_cmdset_creation(self)
```


 > populates the cmdset



-------------------

## TalkingNPC
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/talking_npc.py#L110)]


 > This implements a simple Object using the talk command and using the
 > conversation defined above. .


#### TalkingNPC.cmdset_storage
 
 > getter

#### TalkingNPC.contents
 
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

#### TalkingNPC.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### TalkingNPC.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### TalkingNPC.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### TalkingNPC.dbref
 
 > Returns the object's dbref on the form #NN.

#### TalkingNPC.destination
 
 > A wrapper for getting database field `db_destination`.

#### TalkingNPC.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### TalkingNPC.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### TalkingNPC.home
 
 > A wrapper for getting database field `db_home`.

#### TalkingNPC.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### TalkingNPC.key
 
 > A wrapper for getting database field `db_key`.

#### TalkingNPC.location
 
 > Get location

#### TalkingNPC.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### TalkingNPC.name
 


#### TalkingNPC.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### TalkingNPC.pk
 


#### TalkingNPC.player
 
 > A wrapper for getting database field `db_player`.

#### TalkingNPC.sessions
 
 > Retrieve sessions connected to this object.

#### TalkingNPC.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### TalkingNPC.`__init__`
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





### TalkingNPC.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/talking_npc.py#L116)]

```python
at_object_creation(self)
```


 > This is called when object is first created.





