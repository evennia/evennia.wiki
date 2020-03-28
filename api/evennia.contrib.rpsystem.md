
**Source:** [evennia/contrib/rpsystem.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L0) | **[^up](evennia.contrib)**

-------------------

Roleplaying base system for Evennia

Contribution - Griatch, 2015

This module contains the ContribRPObject, ContribRPRoom and
ContribRPCharacter typeclasses.  If you inherit your
objects/rooms/character from these (or make them the defaults) from
these you will get the following features:

    - Objects/Rooms will get the ability to have poses and will report
    the poses of items inside them (the latter most useful for Rooms).
    - Characters will get poses and also sdescs (short descriptions)
    that will be used instead of their keys. They will gain commands
    for managing recognition (custom sdesc-replacement), masking
    themselves as well as an advanced free-form emote command.

To use, simply import the typclasses you want from this module and use
them to create your objects, or set them to default.

In more detail, This RP base system introduces the following features
to a game, common to many RP-centric games:

    - emote system using director stance emoting (names/sdescs).
        This uses a customizable replacement noun (/me, @ etc) to
        represent you in the emote. You can use /sdesc, /nick, /key or
        /alias to reference objects in the room. You can use any
        number of sdesc sub-parts to differentiate a local sdesc, or
        use /1-sdesc etc to differentiate them. The emote also
        identifies nested says.
    - sdesc obscuration of real character names for use in emotes
        and in any referencing such as object.search().  This relies
        on an SdescHandler `sdesc` being set on the Character and
        makes use of a custom Character.get_display_name hook. If
        sdesc is not set, the character's `key` is used instead. This
        is particularly used in the emoting system.
    - recog system to assign your own nicknames to characters, can then
        be used for referencing. The user may recog a user and assign
        any personal nick to them. This will be shown in descriptions
        and used to reference them. This is making use of the nick
        functionality of Evennia.
    - masks to hide your identity (using a simple lock).
    - pose system to set room-persistent poses, visible in room
        descriptions and when looking at the person/object.  This is a
        simple Attribute that modifies how the characters is viewed when
        in a room as sdesc + pose.
    - in-emote says, including seamless integration with language
        obscuration routine (such as contrib/rplanguage.py)

Examples:

> look
Tavern
The tavern is full of nice people

*A tall man* is standing by the bar.

Above is an example of a player with an sdesc "a tall man". It is also
an example of a static *pose*: The "standing by the bar" has been set
by the player of the tall man, so that people looking at him can tell
at a glance what is going on.

> emote /me looks at /tall and says "Hello!"

I see:
    Griatch looks at Tall man and says "Hello".
Tall man (assuming his name is Tom) sees:
    The godlike figure looks at Tom and says "Hello".

Verbose Installation Instructions:

    1. In typeclasses/character.py:
       Import the `ContribRPCharacter` class:
           `from evennia.contrib.rpsystem import ContribRPCharacter`
       Inherit ContribRPCharacter:
           Change "class Character(DefaultCharacter):" to
           `class Character(ContribRPCharacter):`
       If you have any overriden calls in `at_object_creation(self)`:
           Add `super().at_object_creation()` as the top line.
    2. In `typeclasses/rooms.py`:
           Import the `ContribRPRoom` class:
           `from evennia.contrib.rpsystem import ContribRPRoom`
       Inherit `ContribRPRoom`:
           Change `class Room(DefaultRoom):` to
           `class Room(ContribRPRoom):`
    3. In `typeclasses/objects.py`
           Import the `ContribRPObject` class:
           `from evennia.contrib.rpsystem import ContribRPObject`
       Inherit `ContribRPObject`:
           Change `class Object(DefaultObject):` to
           `class Object(ContribRPObject):`
    4. Reload the server (@reload or from console: "evennia reload")
    5. Force typeclass updates as required. Example for your character:
           @type/reset/force me = typeclasses.characters.Character

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [ordered_permutation_regex](evennia.contrib.rpsystem#ordered_permutation_regex)
- [parse_language](evennia.contrib.rpsystem#parse_language)
- [parse_sdescs_and_recogs](evennia.contrib.rpsystem#parse_sdescs_and_recogs)
- [regex_tuple_from_key_alias](evennia.contrib.rpsystem#regex_tuple_from_key_alias)
- [send_emote](evennia.contrib.rpsystem#send_emote)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Exception
  - _**[EmoteError](evennia.contrib.rpsystem#emoteerror)**_
  - _**[LanguageError](evennia.contrib.rpsystem#languageerror)**_
  - _**[RecogError](evennia.contrib.rpsystem#recogerror)**_
  - _**[SdescError](evennia.contrib.rpsystem#sdescerror)**_
- object
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[RPSystemCmdSet](evennia.contrib.rpsystem#rpsystemcmdset)**_
  - [Command](evennia.commands.command#command)
    - _**[RPCommand](evennia.contrib.rpsystem#rpcommand)**_
      - _**[CmdEmote](evennia.contrib.rpsystem#cmdemote)**_
      - _**[CmdMask](evennia.contrib.rpsystem#cmdmask)**_
      - _**[CmdPose](evennia.contrib.rpsystem#cmdpose)**_
      - _**[CmdRecog](evennia.contrib.rpsystem#cmdrecog)**_
      - _**[CmdSay](evennia.contrib.rpsystem#cmdsay)**_
      - _**[CmdSdesc](evennia.contrib.rpsystem#cmdsdesc)**_
  - _**[RecogHandler](evennia.contrib.rpsystem#recoghandler)**_
  - _**[SdescHandler](evennia.contrib.rpsystem#sdeschandler)**_
  - [lazy_property](evennia.utils.utils#lazy_property)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ObjectDB](evennia.objects.models#objectdb)
    - [DefaultObject](evennia.objects.objects#defaultobject)
      - _**[ContribRPObject](evennia.contrib.rpsystem#contribrpobject)**_
        - _**[ContribRPCharacter](evennia.contrib.rpsystem#contribrpcharacter)**_
        - _**[ContribRPRoom](evennia.contrib.rpsystem#contribrproom)**_
      - [DefaultCharacter](evennia.objects.objects#defaultcharacter)
        - _**[ContribRPCharacter](evennia.contrib.rpsystem#contribrpcharacter)**_

-------------------

### ordered_permutation_regex
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L191)]

```python
ordered_permutation_regex(sentence)
```


 *Builds a regex that matches 'ordered permutations' of a sentence's*
 *words.*

#### Args:
 - **sentence** (str):  The sentence to build a match pattern to

#### Returns:
 - **regex** (re object):  Compiled regex object represented the
  possible ordered permutations of the sentence, from longest to
  shortest.
#### Example:
  The sdesc_regex for an sdesc of " very tall man" will
  result in the following allowed permutations,
  regex-matched in inverse order of length (case-insensitive):
  "the very tall man", "the very tall", "very tall man",
  "very tall", "the very", "tall man", "the", "very", "tall",
  and "man".
  We also add regex to make sure it also accepts num-specifiers,
  like /2-tall.


### parse_language
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L267)]

```python
parse_language(speaker, emote)
```


 *Parse the emote for language. This is*
 *used with a plugin for handling languages.*

#### Args:
 - **speaker** (Object):  The object speaking.
 - **emote** (str):  An emote possibly containing
  language references.

#### Returns:
 - **** (emote, mapping) (tuple):  A tuple where the
  `emote` is the emote string with all says
  (including quotes) replaced with reference
  markers on the form {##n} where n is a running
  number. The `mapping` is a dictionary between
  the markers and a tuple (langname, saytext), where
  langname can be None.
#### Raises:
 - **LanguageError**:  If an invalid language was specified.

#### Notes:
Note that no errors are raised if the wrong language identifier
is given.
This data, together with the identity of the speaker, is
intended to be used by the "listener" later, since with this
information the language skill of the speaker can be offset to
the language skill of the listener to determine how much
information is actually conveyed.


### parse_sdescs_and_recogs
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L325)]

```python
parse_sdescs_and_recogs(sender, candidates, string, search_mode=False)
```


 *Read a raw emote and parse it into an intermediary*
 *format for distributing to all observers.*

#### Args:
 - **sender** (Object):  The object sending the emote. This object's
  recog data will be considered in the parsing.
 - **candidates** (iterable):  A list of objects valid for referencing
  in the emote.
 *string (str): The string (like an emote) we want to analyze for keywords.*
 *search_mode (bool, optional): If `True`, the "emote" is a query string*
we want to analyze. If so, the return value is changed.

#### Returns:
 - **** (emote, mapping) (tuple):  If `search_mode` is `False`
  (default), a tuple where the emote is the emote string, with
  all references replaced with internal-representation {#dbref}
  markers and mapping is a dictionary `{"#dbref":obj, ...}`.
 - **result** (list):  If `search_mode` is `True` we are
  performing a search query on `string`, looking for a specific
  object. A list with zero, one or more matches.

#### Raises:
 - **EmoteException**:  For various ref-matching errors.

#### Notes:
The parser analyzes and should understand the following
_PREFIX-tagged structures in the emote:
- self-reference (/me)
- recogs (any part of it) stored on emoter, matching obj in `candidates`.
- sdesc (any part of it) from any obj in `candidates`.
- N-sdesc, N-recog separating multi-matches (1-tall, 2-tall)
- says, "..." are


### regex_tuple_from_key_alias
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L243)]

```python
regex_tuple_from_key_alias(obj)
```


 *This will build a regex tuple for any object, not just from those*
 *with sdesc/recog handlers. It's used as a legacy mechanism for*
 *being able to mix this contrib with objects not using sdescs, but*
 *note that creating the ordered permutation regex dynamically for*
 *every object will add computational overhead.*

#### Args:
 - **obj** (Object):  This object's key and eventual aliases will
  be used to build the tuple.

#### Returns:
 - **regex_tuple** (tuple):  A tuple
  (ordered_permutation_regex, obj, key/alias)


### send_emote
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L483)]

```python
send_emote(sender, receivers, emote, anonymous_add="first")
```


 *Main access function for distribute an emote.*

#### Args:
 - **sender** (Object):  The one sending the emote.
 - **receivers** (iterable):  Receivers of the emote. These
  will also form the basis for which sdescs are
  'valid' to use in the emote.
 - **emote** (str):  The raw emote string as input by emoter.
 - **anonymous_add** (str or None, optional):  If `sender` is not
  self-referencing in the emote, this will auto-add
  `sender`'s data to the emote. Possible values are
  - None: No auto-add at anonymous emote
  - 'last': Add sender to the end of emote as [sender]
  - 'first': Prepend sender to start of emote.



-------------------

## CmdEmote
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L847)]


 *Emote an action, allowing dynamic replacement of*
 *text in the emote.*

 *Usage:*
  emote text

#### Example:
  emote /me looks around.
  emote With a flurry /me attacks /tall man with his sword.
  emote "Hello", /me says.

 *Describes an event in the world. This allows the use of /ref*
 *markers to replace with the short descriptions or recognized*
 *strings of objects in the same room. These will be translated to*
 *emotes to match each person seeing it. Use "..." for saying*
 *things and langcode"..." without spaces to say something in*
 *a different language.*



### CmdEmote.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdMask
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L1160)]


 *Wear a mask*

 *Usage:*
  mask <new sdesc>
  unmask

 *This will put on a mask to hide your identity. When wearing*
 *a mask, your sdesc will be replaced by the sdesc you pick and*
 *people's recognitions of you will be disabled.*



### CmdMask.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdPose
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L950)]


 *Set a static pose*

 *Usage:*
  pose <pose>
  pose default <pose>
  pose reset
  pose obj = <pose>
  pose default obj = <pose>
  pose reset obj =

#### Examples:
  pose leans against the tree
  pose is talking to the barkeep.
  pose box = is sitting on the floor.

 *Set a static pose. This is the end of a full sentence that starts*
 *with your sdesc. If no full stop is given, it will be added*
 *automatically. The default pose is the pose you get when using*
 *pose reset. Note that you can use sdescs/recogs to reference*
 *people in your pose, but these always appear as that person's*
 *sdesc in the emote, regardless of who is seeing it.*



### CmdPose.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdRecog
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L1051)]


 *Recognize another person in the same room.*

 *Usage:*
  recog
  recog sdesc as alias
  forget alias

#### Example:
  recog tall man as Griatch
  forget griatch

 *This will assign a personal alias for a person, or forget said alias.*
 *Using the command without arguments will list all current recogs.*



### CmdRecog.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdSay
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L886)]


 *speak as your character*

 *Usage:*
  say <message>

 *Talk to those in your current location.*



### CmdSay.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdSdesc
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L916)]


 *Assign yourself a short description (sdesc).*

 *Usage:*
  sdesc <short description>

 *Assigns a short description to yourself.*



### CmdSdesc.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## ContribRPCharacter
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L1489)]


 *This is a character class that has poses, sdesc and recog.*


#### ContribRPCharacter.account
 
 *A wrapper for getting database field `db_account`.*

#### ContribRPCharacter.cmdset_storage
 
 *getter*

#### ContribRPCharacter.connection_time
 
 *Returns the maximum connection time of all connected sessions*
 *in seconds. Returns nothing if there are no sessions.*

#### ContribRPCharacter.contents
 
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

#### ContribRPCharacter.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### ContribRPCharacter.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### ContribRPCharacter.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### ContribRPCharacter.dbref
 
 *Returns the object's dbref on the form #NN.*

#### ContribRPCharacter.destination
 
 *A wrapper for getting database field `db_destination`.*

#### ContribRPCharacter.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### ContribRPCharacter.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### ContribRPCharacter.home
 
 *A wrapper for getting database field `db_home`.*

#### ContribRPCharacter.idle_time
 
 *Returns the idle time of the least idle session in seconds. If*
 *no sessions are connected it returns nothing.*

#### ContribRPCharacter.is_connected
 


#### ContribRPCharacter.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### ContribRPCharacter.key
 


#### ContribRPCharacter.location
 
 *Get location*

#### ContribRPCharacter.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### ContribRPCharacter.name
 


#### ContribRPCharacter.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### ContribRPCharacter.pk
 


#### ContribRPCharacter.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### ContribRPCharacter.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### ContribRPCharacter.`__init__`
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




#### ContribRPCharacter.recog
 *Handler*
#### ContribRPCharacter.sdesc
 *Handler*



-------------------

## ContribRPObject
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L1227)]


 *This class is meant as a mix-in or parent for objects in an*
 *rp-heavy game. It implements the base functionality for poses.*


#### ContribRPObject.account
 
 *A wrapper for getting database field `db_account`.*

#### ContribRPObject.cmdset_storage
 
 *getter*

#### ContribRPObject.contents
 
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

#### ContribRPObject.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### ContribRPObject.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### ContribRPObject.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### ContribRPObject.dbref
 
 *Returns the object's dbref on the form #NN.*

#### ContribRPObject.destination
 
 *A wrapper for getting database field `db_destination`.*

#### ContribRPObject.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### ContribRPObject.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### ContribRPObject.home
 
 *A wrapper for getting database field `db_home`.*

#### ContribRPObject.is_connected
 


#### ContribRPObject.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### ContribRPObject.key
 


#### ContribRPObject.location
 
 *Get location*

#### ContribRPObject.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### ContribRPObject.name
 


#### ContribRPObject.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### ContribRPObject.pk
 


#### ContribRPObject.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### ContribRPObject.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### ContribRPObject.`__init__`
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

## ContribRPRoom
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L1481)]


 *Dummy inheritance for rooms.*


#### ContribRPRoom.account
 
 *A wrapper for getting database field `db_account`.*

#### ContribRPRoom.cmdset_storage
 
 *getter*

#### ContribRPRoom.contents
 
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

#### ContribRPRoom.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### ContribRPRoom.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### ContribRPRoom.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### ContribRPRoom.dbref
 
 *Returns the object's dbref on the form #NN.*

#### ContribRPRoom.destination
 
 *A wrapper for getting database field `db_destination`.*

#### ContribRPRoom.exits
 
 *Returns all exits from this object, i.e. all objects at this*
 *location having the property destination != `None`.*

#### ContribRPRoom.has_account
 
 *Convenience property for checking if an active account is*
 *currently connected to this object.*

#### ContribRPRoom.home
 
 *A wrapper for getting database field `db_home`.*

#### ContribRPRoom.is_connected
 


#### ContribRPRoom.is_superuser
 
 *Check if user has an account, and if so, if it is a superuser.*

#### ContribRPRoom.key
 


#### ContribRPRoom.location
 
 *Get location*

#### ContribRPRoom.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### ContribRPRoom.name
 


#### ContribRPRoom.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### ContribRPRoom.pk
 


#### ContribRPRoom.sessid
 
 *A wrapper for getting database field `db_sessid`.*

#### ContribRPRoom.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### ContribRPRoom.`__init__`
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

## EmoteError
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L167)]


 *Common base class for all non-exit exceptions.*









-------------------

## LanguageError
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L179)]


 *Common base class for all non-exit exceptions.*









-------------------

## RPCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L839)]


 *simple parent*



### RPCommand.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## RPSystemCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L1208)]


 *Mix-in for adding rp-commands to default cmdset.*



### RPSystemCmdSet.`__init__`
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

## RecogError
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L175)]


 *Common base class for all non-exit exceptions.*









-------------------

## RecogHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L680)]


 *This handler manages the recognition mapping*
 *of an Object.*

 *The handler stores data in Attributes as dictionaries of*
 *the following names:*

  _recog_ref2recog
  _recog_obj2recog
  _recog_obj2regex



### RecogHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L694)]

```python
__init__(self, obj)
```


 *Initialize the handler*

#### Args:
 - **obj** (Object):  The entity on which this handler is stored.







-------------------

## SdescError
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L171)]


 *Common base class for all non-exit exceptions.*









-------------------

## SdescHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L577)]


 *This Handler wraps all operations with sdescs. We*
 *need to use this since we do a lot preparations on*
 *sdescs when updating them, in order for them to be*
 *efficient to search for and query.*

 *The handler stores data in the following Attributes*

  _sdesc   - a string
  _regex  - an empty dictionary



### SdescHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/rpsystem.py#L591)]

```python
__init__(self, obj)
```


 *Initialize the handler*

#### Args:
 - **obj** (Object):  The entity on which this handler is stored.









