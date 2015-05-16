
**Source:** [evennia/contrib/gendersub.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/gendersub.py#L0) | **[^up](evennia.contrib)**

-------------------

Gendersub

Griatch 2015

This is a simple gender-aware Character class for allowing users to
insert custom markers in their text to indicate gender-aware
messaging. It relies on a modified msg() and is meant as an
inspiration and starting point to how to do stuff like this.

When in use, all messages being sent to the character will make use
of the character's gender, for example the echo

```
char.msg("%s falls on {p face with a thud." % char.key)
```

will result in "Tom falls on his|her|its face with a thud" depending
on the gender of the object being messaged. Default gender is
"neutral".

To use, have DefaultCharacter inherit from this, or change
setting.DEFAULT_CHARACTER to point to this class.

The `@gender` command needs to be added to the default cmdset
before it becomes available.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [Command](evennia.commands.command#command)
    - _**[SetGender](evennia.contrib.gendersub#setgender)**_
- [DefaultObject](evennia.objects.objects#defaultobject)
  - [DefaultCharacter](evennia.objects.objects#defaultcharacter)
    - _**[GenderCharacter](evennia.contrib.gendersub#gendercharacter)**_

-------------------

*No functions found.*

-------------------

## GenderCharacter
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/gendersub.py#L79)]


 > This is a Character class aware of gender.


#### GenderCharacter.cmdset_storage
 
 > getter

#### GenderCharacter.contents
 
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

#### GenderCharacter.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### GenderCharacter.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### GenderCharacter.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### GenderCharacter.dbref
 
 > Returns the object's dbref on the form #NN.

#### GenderCharacter.destination
 
 > A wrapper for getting database field `db_destination`.

#### GenderCharacter.exits
 
 > Returns all exits from this object, i.e. all objects at this
 > location having the property destination != `None`.

#### GenderCharacter.has_player
 
 > Convenience property for checking if an active player is
 > currently connected to this object.

#### GenderCharacter.home
 
 > A wrapper for getting database field `db_home`.

#### GenderCharacter.is_superuser
 
 > Check if user has a player, and if so, if it is a superuser.

#### GenderCharacter.key
 
 > A wrapper for getting database field `db_key`.

#### GenderCharacter.location
 
 > Get location

#### GenderCharacter.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### GenderCharacter.name
 


#### GenderCharacter.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### GenderCharacter.pk
 


#### GenderCharacter.player
 
 > A wrapper for getting database field `db_player`.

#### GenderCharacter.sessions
 
 > Retrieve sessions connected to this object.

#### GenderCharacter.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### GenderCharacter.`__init__`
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





### GenderCharacter.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/gendersub.py#L85)]

```python
at_object_creation(self)
```


 > Called once when the object is created.

### GenderCharacter.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/gendersub.py#L113)]

```python
msg(self, text, from_obj=None, sessid=0, **kwargs)
```


 > Emits something to a session attached to the object.
 > Overloads the default msg() implementation to include
 > gender-aware markers in output.

#### Args:
 - **text** (str, optional):  The message to send
 - **from_obj** (obj, optional):  object that is sending. If
  given, at_msg_send will be called
 - **sessid** (int or list, optional):  sessid or list of
  sessids to relay to, if any. If set, will
  force send regardless of MULTISESSION_MODE.
#### Notes:
`at_msg_receive` will be called on this Object.
All extra kwargs will be passed on to the protocol.



-------------------

## SetGender
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/gendersub.py#L52)]


 > Sets gender on yourself

 > Usage:
  @gender male|female|neutral



### SetGender.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### SetGender.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/gendersub.py#L64)]

```python
func(self)
```


 > Implements the command.





