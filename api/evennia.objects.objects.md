
**Source:** [evennia/objects/objects.py#L0](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L0) | **[^up](evennia.objects)**

-------------------

This is the basis of the typeclass system.

The idea is have the object as a normal class with the
database-connection tied to itself through a property.

The instances of all the different object types are all tied to their
own database object stored in the 'dbobj' property.  All attribute
get/set operations are channeled transparently to the database object
as desired. You should normally never have to worry about the database
abstraction, just do everything on the TypeClass object.

That an object is controlled by a player/user is just defined by its
'user' property being set.  This means a user may switch which object
they control by simply linking to a new object's user property.

-------------------

**Module global variables**

- **MULTISESSION_MODE**

-------------------

**Module functions**



-------------------

 **Module classes**

- object (_builtin_)
  - [CmdSetHandler](evennia.commands.cmdsethandler#cmdsethandler)
  - _**[SessidHandler](evennia.objects.objects#sessidhandler)**_
  - [ScriptHandler](evennia.scripts.scripthandler#scripthandler)
  - [lazy_property](evennia.utils.utils#lazy_property)
- [ObjectDBManager](evennia.objects.manager#objectdbmanager)
  - [ObjectManager](evennia.objects.manager#objectmanager)
- [AttributeHandler](evennia.typeclasses.attributes#attributehandler)
  - [NickHandler](evennia.typeclasses.attributes#nickhandler)
- [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
  - [ObjectManager](evennia.objects.manager#objectmanager)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ObjectDB](evennia.objects.models#objectdb)
    - _**[DefaultObject](evennia.objects.objects#defaultobject)**_
      - _**[DefaultCharacter](evennia.objects.objects#defaultcharacter)**_
      - _**[DefaultExit](evennia.objects.objects#defaultexit)**_
      - _**[DefaultRoom](evennia.objects.objects#defaultroom)**_
- [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
  - [TypeclassBase](evennia.typeclasses.models#typeclassbase)

_(classes found in this module are **bold**)_

-------------------



-------------------

## DefaultCharacter
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1271)]


 > This is just like the Object except it implements its own
 > version of the at_object_creation to set up the script
 > that adds the default cmdset to the object.

('DefaultCharacter', '### DefaultCharacter.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]\n\n```python\n`__init__`(self, *args, **kwargs)\n```\n\n\n > This is the main function of the typeclass system -\n > to dynamically re-apply a class based on the\n > db_typeclass_path rather than use the one in the model.\n\n')


 - **cmdset_storage**
 - **contents**
 - **date_created**
 - **db**
 - **db_attributes**
 - **db_destination**
 - **db_home**
 - **db_location**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **destination**
 - **destinations_set**
 - **exits**
 - **has_player**
 - **hide_from_objects_set**
 - **home**
 - **homes_set**
 - **is_superuser**
 - **key**
 - **location**
 - **locations_set**
 - **lock_storage**
 - **name**
 - **ndb**
 - **pk**
 - **player**
 - **receiver_object_set**
 - **scriptdb_set**
 - **sender_object_set**
 - **sessions**
 - **typeclass_path**


#### Handler: `DefaultCharacter.cmdset`
#### Handler: `DefaultCharacter.nicks`
#### Handler: `DefaultCharacter.scripts`
#### Handler: `DefaultCharacter.sessid`

### DefaultCharacter.announce_move_from
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1059)]

```python
announce_move_from(self, destination=None)
```


 > Called if the move is to be announced. This is
 > called while we are still standing in the old
 > location.

 > destination - the place we are going to.

### DefaultCharacter.announce_move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1076)]

```python
announce_move_to(self, source_location=None)
```


 > Called after the move if the move was not quiet. At this
 > point we are standing in the new location.

 > source_location - the place we came from

### DefaultCharacter.at_access
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1033)]

```python
at_access(self, result, accessing_obj, access_type=None, **kwargs)
```


 > This is called with the result of an access call, along with
 > any kwargs used for that call. The return of this method does
 > not affect the result of the lock check. It can be used e.g. to
 > customize error messages in a central location or other effects
 > based on the access result.

### DefaultCharacter.at_after_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1302)]

```python
at_after_move(self, source_location=None)
```


 > Default is to look around after a move.

### DefaultCharacter.at_after_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1145)]

```python
at_after_traverse(self, traversing_object, source_location=None)
```


 > Called just after an object successfully used this object to
 > traverse to another object (i.e. this object is a type of Exit)

 > The target location should normally be available as self.destination.

### DefaultCharacter.at_before_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1046)]

```python
at_before_move(self, destination=None)
```


 > Called just before starting to move
 > this object to destination.

 > destination - the object we are moving to

 > If this method returns False/None, the move
 > is cancelled before it is even started.

### DefaultCharacter.at_before_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1126)]

```python
at_before_traverse(self, traversing_object=None)
```


 > Called just before an object uses this object to
 > traverse to another object (i.e. this object is a type of Exit)

 > The target location should normally be available as self.destination.

### DefaultCharacter.at_cmdset_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L971)]

```python
at_cmdset_get(self, **kwargs)
```


 > Called just before cmdsets on this object are requested by the
 > command handler. If changes need to be done on the fly to the
 > cmdset before passing them on to the cmdhandler, this is the
 > place to do it. This is called also if the object currently
 > have no cmdsets. **kwargs are usually not set but could be
 > used e.g. to force rebuilding of a dynamically created cmdset
 > or similar.

### DefaultCharacter.at_desc
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1228)]

```python
at_desc(self, looker=None)
```


 > This is called whenever someone looks
 > at this object. Looker is the looking
 > object.

### DefaultCharacter.at_drop
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1246)]

```python
at_drop(self, dropper=None)
```


 > Called when this object has been dropped.

 > dropper - the object which just dropped this object.

### DefaultCharacter.at_failed_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1154)]

```python
at_failed_traverse(self, traversing_object=None)
```


 > This is called if an object fails to traverse this object for some
 > reason. It will not be called if the attribute err_traverse is defined,
 > that attribute will then be echoed back instead.

### DefaultCharacter.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L850)]

```python
at_first_save(self)
```


 > This is called by the typeclass system whenever an instance of
 > this class is saved for the first time. It is a generic hook
 > for calling the startup hooks for the various game entities.
 > When overloading you generally don't overload this but
 > overload the hooks called by this method.

### DefaultCharacter.at_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1236)]

```python
at_get(self, getter=None)
```


 > Called when this object has been picked up. Obs-
 > this method cannot stop the pickup - use permissions
 > for that!

 > getter - the object getting this object.

### DefaultCharacter.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L961)]

```python
at_init(self)
```


 > This is always called whenever this object is initiated --
 > that is, whenever it its typeclass is cached from memory. This
 > happens on-demand first time the object is used or activated
 > in some way after being created but also after each server
 > restart or reload.

### DefaultCharacter.at_msg_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1162)]

```python
at_msg_receive(self, text=None, **kwargs)
```


 > This hook is called whenever someone
 > sends a message to this object.

 > Note that from_obj may be None if the sender did
 > not include itself as an argument to the obj.msg()
 > call - so you have to check for this. .

 > Consider this a pre-processing method before
 > msg is passed on to the user sesssion. If this
 > method returns False, the msg will not be
 > passed on.
 > Input:
  msg = the message received
  from_obj = the one sending the message
 > Output:
  boolean True/False

### DefaultCharacter.at_msg_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1183)]

```python
at_msg_send(self, text=None, to_obj=None, **kwargs)
```


 > This is a hook that is called when /this/ object
 > sends a message to another object with obj.msg()
 > while also specifying that it is the one sending.

 > Note that this method is executed on the object
 > passed along with the msg() function (i.e. using
 > obj.msg(msg, from_obj=caller) will then launch caller.at_msg())
 > and if no object was passed, it will never be called.

### DefaultCharacter.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1293)]

```python
at_object_creation(self)
```


 > All this does (for now) is to add the default cmdset. Since
 > the script is permanently stored to this object (the permanent
 > keyword creates a script to do this), we should never need to
 > do this again for as long as this object exists.

### DefaultCharacter.at_object_delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L953)]

```python
at_object_delete(self)
```


 > Called just before the database object is
 > permanently delete()d from the database. If
 > this method returns False, deletion is aborted.

### DefaultCharacter.at_object_leave
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1108)]

```python
at_object_leave(self, moved_obj, target_location=None)
```


 > Called just before an object leaves from inside this object

 > moved_obj - the object leaving
 > target_location - where the object is going.

### DefaultCharacter.at_object_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1117)]

```python
at_object_receive(self, moved_obj, source_location=None)
```


 > Called after an object has been moved into this object.

 > moved_obj - the object moved into this one
 > source_location - where moved_object came from.

### DefaultCharacter.at_post_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1324)]

```python
at_post_puppet(self)
```


 > Called just after puppeting has completed.

### DefaultCharacter.at_post_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1333)]

```python
at_post_unpuppet(self, player, sessid=None)
```


 > We stove away the character when the player goes ooc/logs off,
 > otherwise the character object will remain in the room also after the
 > player logged off ("headless", so to say).

### DefaultCharacter.at_pre_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1306)]

```python
at_pre_puppet(self, player, sessid=None)
```


 > This recovers the character again after having been "stoved away"
 > at the unpuppet

### DefaultCharacter.at_pre_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1000)]

```python
at_pre_unpuppet(self)
```


 > Called just before beginning to un-connect a puppeting
 > from this Player.

### DefaultCharacter.at_say
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1254)]

```python
at_say(self, speaker, message=None)
```


 > Called on this object if an object inside this object speaks.
 > The string returned from this method is the final form
 > of the speech. Obs - you don't have to add things like
 > 'you say: ' or similar, that is handled by the say command.

 > speaker - the object speaking
 > message - the words spoken.

### DefaultCharacter.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1018)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DefaultCharacter.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1026)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DefaultCharacter.at_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1135)]

```python
at_traverse(self, traversing_object, target_location=None)
```


 > This hook is responsible for handling the actual traversal, normally
 > by calling traversing_object.move_to(target_location). It is normally
 > only implemented by Exit objects. If it returns False (usually because
 > move_to returned False), at_after_traverse below should not be called
 > and instead at_failed_traverse should be called.

### DefaultCharacter.basetype_posthook_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L935)]

```python
basetype_posthook_setup(self)
```


 > Called once, after basetype_setup and at_object_creation. This
 > should generally not be overloaded unless you are redefining
 > how a room/exit/object works. It allows for basetype-like
 > setup after the object is created. An example of this is
 > EXITs, who need to know keys, aliases, locks etc to set up
 > their exit-cmdsets.

### DefaultCharacter.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1278)]

```python
basetype_setup(self)
```


 > Setup character-specific security

 > You should normally not need to overload this, but if you do, make
 > sure to reproduce at least the two last commands in this method (unless
 > you want to fundamentally change how a Character object works).

### DefaultCharacter.clear_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L707)]

```python
clear_contents(self)
```


 > Moves all objects (players/things) to their home
 > location or to default home.

### DefaultCharacter.clear_exits
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L697)]

```python
clear_exits(self)
```


 > Destroys all of the exits and any exits pointing to this
 > object as a destination.

### DefaultCharacter.contents_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L289)]

```python
contents_get(self, exclude=None)
```


 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

 > exclude is one or more objects to not return

### DefaultCharacter.copy
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L752)]

```python
copy(self, new_key=None)
```


 > Makes an identical copy of this object. If you want to customize the
 > copy by changing some settings, use ObjectDB.object.copy_object()
 > directly.

 > new_key (string) - new key/name of copied object. If new_key is not
  specified, the copy will be named <old_key>_copy
  by default.
#### Returns: Object (copy of this one)

### DefaultCharacter.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L781)]

```python
delete(self)
```


 > Deletes this object.
 > Before deletion, this method makes sure to move all contained
 > objects to their respective home locations, as well as clean
 > up all exits to/from the object.

### DefaultCharacter.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L468)]

```python
execute_cmd(self, raw_string, sessid=None, **kwargs)
```


 > Do something as this object. This method is a copy of the execute_
 > cmd method on the session. This is never called normally, it's only
 > used when wanting specifically to let an object be the caller of a
 > command. It makes use of nicks of eventual connected players as well.

 > Argument:
 > raw_string (string) - raw command input
 > sessid (int) - optional session id to return results to
 > **kwargs - other keyword arguments will be added to the found command
  object instace as variables before it executes. This is
  unused by default Evennia but may be used to set flags and
  change operating paramaters for commands at run-time.

 > Returns Deferred - this is an asynchronous Twisted object that will
  not fire until the command has actually finished executing. To
  overload this one needs to attach callback functions to it, with
  addCallback(function). This function will be called with an
  eventual return value from the command execution.

  This return is not used at all by Evennia by default, but might
  be useful for coders intending to implement some sort of nested
  command structure.

### DefaultCharacter.move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L558)]

```python
move_to(self, destination, quiet=False, emit_to_obj=None, \
    use_destination=True, to_none=False, move_hooks=True)
```


 > Moves this object to a new location.

 > Moves this object to a new location. Note that if <destination> is an
 > exit object (i.e. it has "destination"!=None), the move_to will
 > happen to this destination and -not- into the exit object itself, unless
 > use_destination=False. Note that no lock checks are done by this
 > function, such things are assumed to have been handled before calling
 > move_to.

#### Args:
 - **destination** (Object):  Reference to the object to move to. This
  can also be an exit object, in which case the
  destination property is used as destination.
 - **quiet** (bool):  If true, turn off the calling of the emit hooks
  (announce_move_to/from etc)
 - **emit_to_obj** (Object):  object to receive error messages
 - **use_destination** (bool):  Default is for objects to use the "destination"
  property of destinations as the target to move to. Turning off this
  keyword allows objects to move "inside" exit objects.
 - **to_none** (bool):  Allow destination to be None. Note that no hooks are run when
  moving to a None location. If you want to run hooks, run them manually
  (and make sure they can manage None locations).
 - **move_hooks** (bool):  If False, turn off the calling of move-related hooks (at_before/after_move etc)
  with quiet=True, this is as quiet a move as can be done.

#### Returns:
 - **result** (bool):  True/False depending on if there were problems with the move.
  This method may also return various error messages to the
  emit_to_obj.

### DefaultCharacter.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L501)]

```python
msg(self, text=None, from_obj=None, sessid=0, **kwargs)
```


 > Emits something to a session attached to the object.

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

### DefaultCharacter.msg_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L544)]

```python
msg_contents(self, message, exclude=None, from_obj=None, **kwargs)
```


 > Emits something to all objects inside an object.

 > exclude is a list of objects not to send to. See self.msg() for
  more info.

### DefaultCharacter.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1198)]

```python
return_appearance(self, pobject=None)
```


 > This is a convenient hook for a 'look'
 > command to call.

### DefaultCharacter.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L313)]

```python
search(self, searchdata, global_search=False, use_nicks=True, \
    typeclass=None, location=None, attribute_name=None, quiet=False, \
    exact=False, candidates=None, nofound_string=None, \
    multimatch_string=None)
```


 > Returns the typeclass of an `Object` matching a search
 > string/condition

 > Perform a standard object search in the database, handling
 > multiple results and lack thereof gracefully. By default, only
 > objects in the current `location` of `self` or its inventory are searched for.

#### Args:
 - **searchdata** (str or obj):  Primary search criterion. Will be matched
  against `object.key` (with `object.aliases` second) unless
  the keyword attribute_name specifies otherwise.
  **Special strings:**
  - `#<num>`: search by unique dbref. This is always
  a global search.
  - `me,self`: self-reference to this object
  - `<num>-<string>` - can be used to differentiate
  between multiple same-named matches
 - **global_search** (bool):  Search all objects globally. This is overruled
  by `location` keyword.
 - **use_nicks** (bool):  Use nickname-replace (nicktype "object") on `searchdata`.
 - **typeclass** (str or Typeclass, or list of either):  Limit search only
  to `Objects` with this typeclass. May be a list of typeclasses
  for a broader search.
 - **location** (Object):  Specify a location to search, if different from the
  self's given `location` plus its contents. This can also
  be a list of locations.
 - **attribute_name** (str):  Define which property to search. If set, no
  key+alias search will be performed. This can be used
  to search database fields (db_ will be automatically
  appended), and if that fails, it will try to return
  objects having Attributes with this name and value
  equal to searchdata. A special use is to search for
  "key" here if you want to do a key-search without
  including aliases.
 - **quiet** (bool):  don't display default error messages - this tells the
  search method that the user wants to handle all errors
  themselves. It also changes the return value type, see
  below.
 - **exact** (bool):  if unset (default) - prefers to match to beginning of
  string rather than not matching at all. If set, requires
  exact mathing of entire string.
 - **candidates** (list of objects):  this is an optional custom list of objects
  to search (filter) between. It is ignored if `global_search`
  is given. If not set, this list will automatically be defined
  to include the location, the contents of location and the
  caller's contents (inventory).
 - **nofound_string** (str):   optional custom string for not-found error message.
 - **multimatch_string** (str):  optional custom string for multimatch error header.

#### Returns:
 - **match** (Object, None or list):  will return an Object/None if `quiet=False`,
  otherwise it will return a list of 0, 1 or more matches.

#### Notes:
To find Players, use eg. `evennia.player_search`. If
`quiet=False`, error messages will be handled by
`settings.SEARCH_AT_RESULT` and echoed automatically (on
error, return will be `None`). If `quiet=True`, the error
messaging is assumed to be handled by the caller.

### DefaultCharacter.search_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L433)]

```python
search_player(self, searchdata, quiet=False)
```


 > Simple shortcut wrapper to search for players, not characters.

 > searchdata - search criterion - the key or dbref of the player
  to search for. If this is "here" or "me", search
  for the player connected to this object.
 > quiet - return the results as a list rather than echo eventual
  standard error messages.

#### Returns:
  quiet=False (default):
  no match or multimatch:
  auto-echoes errors to self.msg, then returns None
  (results are handled by settings.SEARCH_AT_RESULT
  and settings.SEARCH_AT_MULTIMATCH_INPUT)
  match:
  a unique player match
  quiet=True:
  no match or multimatch:
  returns None or list of multi-matches
  match:
  a unique object match



-------------------

## DefaultExit
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1369)]


 > This is the base exit object - it connects a location to another.
 > This is done by the exit assigning a "command" on itself with the
 > same name as the exit object (to do this we need to remember to
 > re-create the command when the object is cached since it must be
 > created dynamically depending on what the exit is called). This
 > command (which has a high priority) will thus allow us to traverse
 > exits simply by giving the exit-object's name on its own.

('DefaultExit', '### DefaultExit.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]\n\n```python\n`__init__`(self, *args, **kwargs)\n```\n\n\n > This is the main function of the typeclass system -\n > to dynamically re-apply a class based on the\n > db_typeclass_path rather than use the one in the model.\n\n')


 - **cmdset_storage**
 - **contents**
 - **date_created**
 - **db**
 - **db_attributes**
 - **db_destination**
 - **db_home**
 - **db_location**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **destination**
 - **destinations_set**
 - **exits**
 - **has_player**
 - **hide_from_objects_set**
 - **home**
 - **homes_set**
 - **is_superuser**
 - **key**
 - **location**
 - **locations_set**
 - **lock_storage**
 - **name**
 - **ndb**
 - **pk**
 - **player**
 - **receiver_object_set**
 - **scriptdb_set**
 - **sender_object_set**
 - **sessions**
 - **typeclass_path**


#### Handler: `DefaultExit.cmdset`
#### Handler: `DefaultExit.nicks`
#### Handler: `DefaultExit.scripts`
#### Handler: `DefaultExit.sessid`

### DefaultExit.announce_move_from
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1059)]

```python
announce_move_from(self, destination=None)
```


 > Called if the move is to be announced. This is
 > called while we are still standing in the old
 > location.

 > destination - the place we are going to.

### DefaultExit.announce_move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1076)]

```python
announce_move_to(self, source_location=None)
```


 > Called after the move if the move was not quiet. At this
 > point we are standing in the new location.

 > source_location - the place we came from

### DefaultExit.at_access
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1033)]

```python
at_access(self, result, accessing_obj, access_type=None, **kwargs)
```


 > This is called with the result of an access call, along with
 > any kwargs used for that call. The return of this method does
 > not affect the result of the lock check. It can be used e.g. to
 > customize error messages in a central location or other effects
 > based on the access result.

### DefaultExit.at_after_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1099)]

```python
at_after_move(self, source_location=None)
```


 > Called after move has completed, regardless of quiet mode or not.
 > Allows changes to the object due to the location it is now in.

 > source_location - where we came from. This may be None.

### DefaultExit.at_after_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1492)]

```python
at_after_traverse(self, traversing_object, source_location=None)
```


 > Called after a successful traverse.

### DefaultExit.at_before_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1046)]

```python
at_before_move(self, destination=None)
```


 > Called just before starting to move
 > this object to destination.

 > destination - the object we are moving to

 > If this method returns False/None, the move
 > is cancelled before it is even started.

### DefaultExit.at_before_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1126)]

```python
at_before_traverse(self, traversing_object=None)
```


 > Called just before an object uses this object to
 > traverse to another object (i.e. this object is a type of Exit)

 > The target location should normally be available as self.destination.

### DefaultExit.at_cmdset_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1456)]

```python
at_cmdset_get(self, **kwargs)
```


 > Called when the cmdset is requested from this object, just before the
 > cmdset is actually extracted. If no Exit-cmdset is cached, create
 > it now.

#### kwargs:
  force_init=True - force a re-build of the cmdset (for example to update aliases)

### DefaultExit.at_desc
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1228)]

```python
at_desc(self, looker=None)
```


 > This is called whenever someone looks
 > at this object. Looker is the looking
 > object.

### DefaultExit.at_drop
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1246)]

```python
at_drop(self, dropper=None)
```


 > Called when this object has been dropped.

 > dropper - the object which just dropped this object.

### DefaultExit.at_failed_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1498)]

```python
at_failed_traverse(self, traversing_object=None)
```


 > This is called if an object fails to traverse this object for some
 > reason. It will not be called if the attribute "err_traverse" is
 > defined, that attribute will then be echoed back instead as a
 > convenient shortcut.

 > (See also hooks at_before_traverse and at_after_traverse).

### DefaultExit.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L850)]

```python
at_first_save(self)
```


 > This is called by the typeclass system whenever an instance of
 > this class is saved for the first time. It is a generic hook
 > for calling the startup hooks for the various game entities.
 > When overloading you generally don't overload this but
 > overload the hooks called by this method.

### DefaultExit.at_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1236)]

```python
at_get(self, getter=None)
```


 > Called when this object has been picked up. Obs-
 > this method cannot stop the pickup - use permissions
 > for that!

 > getter - the object getting this object.

### DefaultExit.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L961)]

```python
at_init(self)
```


 > This is always called whenever this object is initiated --
 > that is, whenever it its typeclass is cached from memory. This
 > happens on-demand first time the object is used or activated
 > in some way after being created but also after each server
 > restart or reload.

### DefaultExit.at_msg_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1162)]

```python
at_msg_receive(self, text=None, **kwargs)
```


 > This hook is called whenever someone
 > sends a message to this object.

 > Note that from_obj may be None if the sender did
 > not include itself as an argument to the obj.msg()
 > call - so you have to check for this. .

 > Consider this a pre-processing method before
 > msg is passed on to the user sesssion. If this
 > method returns False, the msg will not be
 > passed on.
 > Input:
  msg = the message received
  from_obj = the one sending the message
 > Output:
  boolean True/False

### DefaultExit.at_msg_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1183)]

```python
at_msg_send(self, text=None, to_obj=None, **kwargs)
```


 > This is a hook that is called when /this/ object
 > sends a message to another object with obj.msg()
 > while also specifying that it is the one sending.

 > Note that this method is executed on the object
 > passed along with the msg() function (i.e. using
 > obj.msg(msg, from_obj=caller) will then launch caller.at_msg())
 > and if no object was passed, it will never be called.

### DefaultExit.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1472)]

```python
at_object_creation(self)
```


 > Called once, when object is first created (after basetype_setup).

### DefaultExit.at_object_delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L953)]

```python
at_object_delete(self)
```


 > Called just before the database object is
 > permanently delete()d from the database. If
 > this method returns False, deletion is aborted.

### DefaultExit.at_object_leave
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1108)]

```python
at_object_leave(self, moved_obj, target_location=None)
```


 > Called just before an object leaves from inside this object

 > moved_obj - the object leaving
 > target_location - where the object is going.

### DefaultExit.at_object_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1117)]

```python
at_object_receive(self, moved_obj, source_location=None)
```


 > Called after an object has been moved into this object.

 > moved_obj - the object moved into this one
 > source_location - where moved_object came from.

### DefaultExit.at_post_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L993)]

```python
at_post_puppet(self)
```


 > Called just after puppeting has been completed and
 > all Player<->Object links have been established.

### DefaultExit.at_post_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1007)]

```python
at_post_unpuppet(self, player, sessid=None)
```


 > Called just after the Player successfully disconnected
 > from this object, severing all connections.

 > player - the player object that just disconnected from
  this object.
 > sessid - session id controlling the connection

### DefaultExit.at_pre_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L983)]

```python
at_pre_puppet(self, player, sessid=None)
```


 > Called just before a Player connects to this object
 > to puppet it.

 > player - connecting player object
 > sessid - session id controlling the connection

### DefaultExit.at_pre_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1000)]

```python
at_pre_unpuppet(self)
```


 > Called just before beginning to un-connect a puppeting
 > from this Player.

### DefaultExit.at_say
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1254)]

```python
at_say(self, speaker, message=None)
```


 > Called on this object if an object inside this object speaks.
 > The string returned from this method is the final form
 > of the speech. Obs - you don't have to add things like
 > 'you say: ' or similar, that is handled by the say command.

 > speaker - the object speaking
 > message - the words spoken.

### DefaultExit.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1018)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DefaultExit.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1026)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DefaultExit.at_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1476)]

```python
at_traverse(self, traversing_object, target_location=None)
```


 > This implements the actual traversal. The traverse lock has already been
 > checked (in the Exit command) at this point.

### DefaultExit.basetype_posthook_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L935)]

```python
basetype_posthook_setup(self)
```


 > Called once, after basetype_setup and at_object_creation. This
 > should generally not be overloaded unless you are redefining
 > how a room/exit/object works. It allows for basetype-like
 > setup after the object is created. An example of this is
 > EXITs, who need to know keys, aliases, locks etc to set up
 > their exit-cmdsets.

### DefaultExit.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1438)]

```python
basetype_setup(self)
```


 > Setup exit-security

 > You should normally not need to overload this - if you do make sure you
 > include all the functionality in this method.

### DefaultExit.clear_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L707)]

```python
clear_contents(self)
```


 > Moves all objects (players/things) to their home
 > location or to default home.

### DefaultExit.clear_exits
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L697)]

```python
clear_exits(self)
```


 > Destroys all of the exits and any exits pointing to this
 > object as a destination.

### DefaultExit.contents_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L289)]

```python
contents_get(self, exclude=None)
```


 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

 > exclude is one or more objects to not return

### DefaultExit.copy
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L752)]

```python
copy(self, new_key=None)
```


 > Makes an identical copy of this object. If you want to customize the
 > copy by changing some settings, use ObjectDB.object.copy_object()
 > directly.

 > new_key (string) - new key/name of copied object. If new_key is not
  specified, the copy will be named <old_key>_copy
  by default.
#### Returns: Object (copy of this one)

### DefaultExit.create_exit_cmdset
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1384)]

```python
create_exit_cmdset(self, exidbobj=None)
```


 > Helper function for creating an exit command set + command.

 > The command of this cmdset has the same name as the Exit object
 > and allows the exit to react when the player enter the exit's name,
 > triggering the movement between rooms.

 > Note that exitdbobj is an ObjectDB instance. This is necessary
 > for handling reloads and avoid tracebacks if this is called while
 > the typeclass system is rebooting.

### DefaultExit.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L781)]

```python
delete(self)
```


 > Deletes this object.
 > Before deletion, this method makes sure to move all contained
 > objects to their respective home locations, as well as clean
 > up all exits to/from the object.

### DefaultExit.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L468)]

```python
execute_cmd(self, raw_string, sessid=None, **kwargs)
```


 > Do something as this object. This method is a copy of the execute_
 > cmd method on the session. This is never called normally, it's only
 > used when wanting specifically to let an object be the caller of a
 > command. It makes use of nicks of eventual connected players as well.

 > Argument:
 > raw_string (string) - raw command input
 > sessid (int) - optional session id to return results to
 > **kwargs - other keyword arguments will be added to the found command
  object instace as variables before it executes. This is
  unused by default Evennia but may be used to set flags and
  change operating paramaters for commands at run-time.

 > Returns Deferred - this is an asynchronous Twisted object that will
  not fire until the command has actually finished executing. To
  overload this one needs to attach callback functions to it, with
  addCallback(function). This function will be called with an
  eventual return value from the command execution.

  This return is not used at all by Evennia by default, but might
  be useful for coders intending to implement some sort of nested
  command structure.

### DefaultExit.move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L558)]

```python
move_to(self, destination, quiet=False, emit_to_obj=None, \
    use_destination=True, to_none=False, move_hooks=True)
```


 > Moves this object to a new location.

 > Moves this object to a new location. Note that if <destination> is an
 > exit object (i.e. it has "destination"!=None), the move_to will
 > happen to this destination and -not- into the exit object itself, unless
 > use_destination=False. Note that no lock checks are done by this
 > function, such things are assumed to have been handled before calling
 > move_to.

#### Args:
 - **destination** (Object):  Reference to the object to move to. This
  can also be an exit object, in which case the
  destination property is used as destination.
 - **quiet** (bool):  If true, turn off the calling of the emit hooks
  (announce_move_to/from etc)
 - **emit_to_obj** (Object):  object to receive error messages
 - **use_destination** (bool):  Default is for objects to use the "destination"
  property of destinations as the target to move to. Turning off this
  keyword allows objects to move "inside" exit objects.
 - **to_none** (bool):  Allow destination to be None. Note that no hooks are run when
  moving to a None location. If you want to run hooks, run them manually
  (and make sure they can manage None locations).
 - **move_hooks** (bool):  If False, turn off the calling of move-related hooks (at_before/after_move etc)
  with quiet=True, this is as quiet a move as can be done.

#### Returns:
 - **result** (bool):  True/False depending on if there were problems with the move.
  This method may also return various error messages to the
  emit_to_obj.

### DefaultExit.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L501)]

```python
msg(self, text=None, from_obj=None, sessid=0, **kwargs)
```


 > Emits something to a session attached to the object.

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

### DefaultExit.msg_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L544)]

```python
msg_contents(self, message, exclude=None, from_obj=None, **kwargs)
```


 > Emits something to all objects inside an object.

 > exclude is a list of objects not to send to. See self.msg() for
  more info.

### DefaultExit.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1198)]

```python
return_appearance(self, pobject=None)
```


 > This is a convenient hook for a 'look'
 > command to call.

### DefaultExit.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L313)]

```python
search(self, searchdata, global_search=False, use_nicks=True, \
    typeclass=None, location=None, attribute_name=None, quiet=False, \
    exact=False, candidates=None, nofound_string=None, \
    multimatch_string=None)
```


 > Returns the typeclass of an `Object` matching a search
 > string/condition

 > Perform a standard object search in the database, handling
 > multiple results and lack thereof gracefully. By default, only
 > objects in the current `location` of `self` or its inventory are searched for.

#### Args:
 - **searchdata** (str or obj):  Primary search criterion. Will be matched
  against `object.key` (with `object.aliases` second) unless
  the keyword attribute_name specifies otherwise.
  **Special strings:**
  - `#<num>`: search by unique dbref. This is always
  a global search.
  - `me,self`: self-reference to this object
  - `<num>-<string>` - can be used to differentiate
  between multiple same-named matches
 - **global_search** (bool):  Search all objects globally. This is overruled
  by `location` keyword.
 - **use_nicks** (bool):  Use nickname-replace (nicktype "object") on `searchdata`.
 - **typeclass** (str or Typeclass, or list of either):  Limit search only
  to `Objects` with this typeclass. May be a list of typeclasses
  for a broader search.
 - **location** (Object):  Specify a location to search, if different from the
  self's given `location` plus its contents. This can also
  be a list of locations.
 - **attribute_name** (str):  Define which property to search. If set, no
  key+alias search will be performed. This can be used
  to search database fields (db_ will be automatically
  appended), and if that fails, it will try to return
  objects having Attributes with this name and value
  equal to searchdata. A special use is to search for
  "key" here if you want to do a key-search without
  including aliases.
 - **quiet** (bool):  don't display default error messages - this tells the
  search method that the user wants to handle all errors
  themselves. It also changes the return value type, see
  below.
 - **exact** (bool):  if unset (default) - prefers to match to beginning of
  string rather than not matching at all. If set, requires
  exact mathing of entire string.
 - **candidates** (list of objects):  this is an optional custom list of objects
  to search (filter) between. It is ignored if `global_search`
  is given. If not set, this list will automatically be defined
  to include the location, the contents of location and the
  caller's contents (inventory).
 - **nofound_string** (str):   optional custom string for not-found error message.
 - **multimatch_string** (str):  optional custom string for multimatch error header.

#### Returns:
 - **match** (Object, None or list):  will return an Object/None if `quiet=False`,
  otherwise it will return a list of 0, 1 or more matches.

#### Notes:
To find Players, use eg. `evennia.player_search`. If
`quiet=False`, error messages will be handled by
`settings.SEARCH_AT_RESULT` and echoed automatically (on
error, return will be `None`). If `quiet=True`, the error
messaging is assumed to be handled by the caller.

### DefaultExit.search_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L433)]

```python
search_player(self, searchdata, quiet=False)
```


 > Simple shortcut wrapper to search for players, not characters.

 > searchdata - search criterion - the key or dbref of the player
  to search for. If this is "here" or "me", search
  for the player connected to this object.
 > quiet - return the results as a list rather than echo eventual
  standard error messages.

#### Returns:
  quiet=False (default):
  no match or multimatch:
  auto-echoes errors to self.msg, then returns None
  (results are handled by settings.SEARCH_AT_RESULT
  and settings.SEARCH_AT_MULTIMATCH_INPUT)
  match:
  a unique player match
  quiet=True:
  no match or multimatch:
  returns None or list of multi-matches
  match:
  a unique object match



-------------------

## DefaultObject
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L96)]


 > This is the root typeclass object, representing all entities
 > that have an actual presence in-game. Objects generally have a
 > location. They can also be manipulated and looked at. Most
 > game entities you define should inherit from Object at some distance.
 > Evennia defines some important subclasses of Object by default, namely
 > Characters, Exits and Rooms (see the bottom of this module).

 > Note that all new Objects and their subclasses *must* always be
 > created using the evennia.create_object() function. This is so the
 > typeclass system can be correctly initiated behind the scenes.


 > Object Typeclass API:

 > * Available properties (only available on *initiated* typeclass objects)

key (string) - name of object
name (string) - same as key
aliases (list of strings) - aliases to the object. Will be saved to
  database as AliasDB entries but returned as strings.
dbref (int, read-only) - unique #id-number. Also "id" can be used.
date_created (string) - time stamp of object creation
permissions (list of strings) - list of permission strings

player (Player) - controlling player (if any, only set together with
  sessid below)
sessid (int, read-only) - session id (if any, only set together with
  player above)
location (Object) - current location. Is None if this is a room
home (Object) - safety start-location
sessions (list of Sessions, read-only) - returns all sessions
  connected to this object
has_player (bool, read-only)- will only return *connected* players
contents (list of Objects, read-only) - returns all objects inside
  this object (including exits)
exits (list of Objects, read-only) - returns all exits from this
  object, if any
destination (Object) - only set if this object is an exit.
is_superuser (bool, read-only) - True/False if this user is a superuser

 > * Handlers available

locks - lock-handler: use locks.add() to add new lock strings
db - attribute-handler: store/retrieve database attributes on this
  self.db.myattr=val, val=self.db.myattr
ndb - non-persistent attribute handler: same as db but does not
  create a database entry when storing data
scripts - script-handler. Add new scripts to object with scripts.add()
cmdset - cmdset-handler. Use cmdset.add() to add new cmdsets to object
nicks - nick-handler. New nicks with nicks.add().

 > * Helper methods (see evennia.objects.objects.py for full headers)

search(ostring, global_search=False, use_nicks=True,
  typeclass=None,
  attribute_name=None, use_nicks=True, location=None,
  quiet=False, exact=False)
execute_cmd(raw_string)
msg(text=None, from_obj=None, sessid=0, **kwargs)
msg_contents(message, exclude=None, from_obj=None, **kwargs)
move_to(destination, quiet=False, emit_to_obj=None,
  use_destination=True, to_none=False)
copy(new_key=None)
delete()
is_typeclass(typeclass, exact=False)
swap_typeclass(new_typeclass, clean_attributes=False, no_default=True)
access(accessing_obj, access_type='read', default=False)
check_permstring(permstring)

 > * Hook methods

basetype_setup()     - only called once, used for behind-the-scenes
  setup. Normally not modified.
basetype_posthook_setup() - customization in basetype, after the
  object has been created; Normally not modified.

at_object_creation() - only called once, when object is first created.
  Object customizations go here.
at_object_delete() - called just before deleting an object. If
  returning False, deletion is aborted. Note that
  all objects inside a deleted object are
  automatically moved to their <home>, they don't
  need to be removed here.

at_init()            called whenever typeclass is cached from
  memory, at least once every server restart/reload
at_cmdset_get(**kwargs) - this is called just before the command
  handler requests a cmdset from this object, usually
  without any kwargs
at_pre_puppet(player)- (player-controlled objects only) called just
  before puppeting
at_post_puppet()     - (player-controlled objects only) called just
  after completing connection player<->object
at_pre_unpuppet()    - (player-controlled objects only) called just
  before un-puppeting
at_post_unpuppet(player) (player-controlled objects only) called
  just after disconnecting player<->object link
at_server_reload()   - called before server is reloaded
at_server_shutdown() - called just before server is fully shut down

at_before_move(destination)    called just before moving
  object to the destination. If returns
  False, move is cancelled.
announce_move_from(destination)  - called in old location, just before
  move, if obj.move_to() has
  quiet=False
announce_move_to(source_location) - called in new location,
  just after move, if obj.move_to()
  has quiet=False
at_after_move(source_location)    - always called after a move
  has been successfully performed.
at_object_leave(obj, target_location)   - called when an object leaves
  this object in any fashion
at_object_receive(obj, source_location) - called when this object
  receives another object
at_access(result, **kwargs) - this is called with the result of an
  access call, along with any kwargs used
  for that call. The return of this
  method does not affect the result of the
  lock check.
at_before_traverse(traversing_object) - (exit-objects only) called
  just before an object
  traverses this object
at_after_traverse(traversing_object, source_location) - (exit-objects
  only) called just after a traversal has happened.
at_failed_traverse(traversing_object)      - (exit-objects only) called
  if traversal fails and property err_traverse is not defined.

at_msg_receive(self, msg, from_obj=None, data=None) - called when a
  message (via self.msg()) is sent to this obj.
  If returns false, aborts send.
at_msg_send(self, msg, to_obj=None, data=None) - called when this
  objects sends a message to someone via self.msg().

return_appearance(looker) - describes this object. Used by "look"
  command by default
at_desc(looker=None)      - called by 'look' whenever the appearance
  is requested.
at_get(getter)            - called after object has been picked up.
  Does not stop pickup.
at_drop(dropper)          - called when this object has been dropped.
at_say(speaker, message)  - by default, called if an object inside
  this object speaks



('DefaultObject', '### DefaultObject.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]\n\n```python\n`__init__`(self, *args, **kwargs)\n```\n\n\n > This is the main function of the typeclass system -\n > to dynamically re-apply a class based on the\n > db_typeclass_path rather than use the one in the model.\n\n')


 - **cmdset_storage**
 - **contents**
 - **date_created**
 - **db**
 - **db_attributes**
 - **db_destination**
 - **db_home**
 - **db_location**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **destination**
 - **destinations_set**
 - **exits**
 - **has_player**
 - **hide_from_objects_set**
 - **home**
 - **homes_set**
 - **is_superuser**
 - **key**
 - **location**
 - **locations_set**
 - **lock_storage**
 - **name**
 - **ndb**
 - **pk**
 - **player**
 - **receiver_object_set**
 - **scriptdb_set**
 - **sender_object_set**
 - **sessions**
 - **typeclass_path**


#### Handler: `DefaultObject.cmdset`
#### Handler: `DefaultObject.nicks`
#### Handler: `DefaultObject.scripts`
#### Handler: `DefaultObject.sessid`

### DefaultObject.announce_move_from
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1059)]

```python
announce_move_from(self, destination=None)
```


 > Called if the move is to be announced. This is
 > called while we are still standing in the old
 > location.

 > destination - the place we are going to.

### DefaultObject.announce_move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1076)]

```python
announce_move_to(self, source_location=None)
```


 > Called after the move if the move was not quiet. At this
 > point we are standing in the new location.

 > source_location - the place we came from

### DefaultObject.at_access
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1033)]

```python
at_access(self, result, accessing_obj, access_type=None, **kwargs)
```


 > This is called with the result of an access call, along with
 > any kwargs used for that call. The return of this method does
 > not affect the result of the lock check. It can be used e.g. to
 > customize error messages in a central location or other effects
 > based on the access result.

### DefaultObject.at_after_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1099)]

```python
at_after_move(self, source_location=None)
```


 > Called after move has completed, regardless of quiet mode or not.
 > Allows changes to the object due to the location it is now in.

 > source_location - where we came from. This may be None.

### DefaultObject.at_after_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1145)]

```python
at_after_traverse(self, traversing_object, source_location=None)
```


 > Called just after an object successfully used this object to
 > traverse to another object (i.e. this object is a type of Exit)

 > The target location should normally be available as self.destination.

### DefaultObject.at_before_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1046)]

```python
at_before_move(self, destination=None)
```


 > Called just before starting to move
 > this object to destination.

 > destination - the object we are moving to

 > If this method returns False/None, the move
 > is cancelled before it is even started.

### DefaultObject.at_before_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1126)]

```python
at_before_traverse(self, traversing_object=None)
```


 > Called just before an object uses this object to
 > traverse to another object (i.e. this object is a type of Exit)

 > The target location should normally be available as self.destination.

### DefaultObject.at_cmdset_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L971)]

```python
at_cmdset_get(self, **kwargs)
```


 > Called just before cmdsets on this object are requested by the
 > command handler. If changes need to be done on the fly to the
 > cmdset before passing them on to the cmdhandler, this is the
 > place to do it. This is called also if the object currently
 > have no cmdsets. **kwargs are usually not set but could be
 > used e.g. to force rebuilding of a dynamically created cmdset
 > or similar.

### DefaultObject.at_desc
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1228)]

```python
at_desc(self, looker=None)
```


 > This is called whenever someone looks
 > at this object. Looker is the looking
 > object.

### DefaultObject.at_drop
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1246)]

```python
at_drop(self, dropper=None)
```


 > Called when this object has been dropped.

 > dropper - the object which just dropped this object.

### DefaultObject.at_failed_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1154)]

```python
at_failed_traverse(self, traversing_object=None)
```


 > This is called if an object fails to traverse this object for some
 > reason. It will not be called if the attribute err_traverse is defined,
 > that attribute will then be echoed back instead.

### DefaultObject.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L850)]

```python
at_first_save(self)
```


 > This is called by the typeclass system whenever an instance of
 > this class is saved for the first time. It is a generic hook
 > for calling the startup hooks for the various game entities.
 > When overloading you generally don't overload this but
 > overload the hooks called by this method.

### DefaultObject.at_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1236)]

```python
at_get(self, getter=None)
```


 > Called when this object has been picked up. Obs-
 > this method cannot stop the pickup - use permissions
 > for that!

 > getter - the object getting this object.

### DefaultObject.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L961)]

```python
at_init(self)
```


 > This is always called whenever this object is initiated --
 > that is, whenever it its typeclass is cached from memory. This
 > happens on-demand first time the object is used or activated
 > in some way after being created but also after each server
 > restart or reload.

### DefaultObject.at_msg_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1162)]

```python
at_msg_receive(self, text=None, **kwargs)
```


 > This hook is called whenever someone
 > sends a message to this object.

 > Note that from_obj may be None if the sender did
 > not include itself as an argument to the obj.msg()
 > call - so you have to check for this. .

 > Consider this a pre-processing method before
 > msg is passed on to the user sesssion. If this
 > method returns False, the msg will not be
 > passed on.
 > Input:
  msg = the message received
  from_obj = the one sending the message
 > Output:
  boolean True/False

### DefaultObject.at_msg_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1183)]

```python
at_msg_send(self, text=None, to_obj=None, **kwargs)
```


 > This is a hook that is called when /this/ object
 > sends a message to another object with obj.msg()
 > while also specifying that it is the one sending.

 > Note that this method is executed on the object
 > passed along with the msg() function (i.e. using
 > obj.msg(msg, from_obj=caller) will then launch caller.at_msg())
 > and if no object was passed, it will never be called.

### DefaultObject.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L946)]

```python
at_object_creation(self)
```


 > Called once, when this object is first created. This is
 > the normal hook to overload for most object types.

### DefaultObject.at_object_delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L953)]

```python
at_object_delete(self)
```


 > Called just before the database object is
 > permanently delete()d from the database. If
 > this method returns False, deletion is aborted.

### DefaultObject.at_object_leave
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1108)]

```python
at_object_leave(self, moved_obj, target_location=None)
```


 > Called just before an object leaves from inside this object

 > moved_obj - the object leaving
 > target_location - where the object is going.

### DefaultObject.at_object_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1117)]

```python
at_object_receive(self, moved_obj, source_location=None)
```


 > Called after an object has been moved into this object.

 > moved_obj - the object moved into this one
 > source_location - where moved_object came from.

### DefaultObject.at_post_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L993)]

```python
at_post_puppet(self)
```


 > Called just after puppeting has been completed and
 > all Player<->Object links have been established.

### DefaultObject.at_post_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1007)]

```python
at_post_unpuppet(self, player, sessid=None)
```


 > Called just after the Player successfully disconnected
 > from this object, severing all connections.

 > player - the player object that just disconnected from
  this object.
 > sessid - session id controlling the connection

### DefaultObject.at_pre_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L983)]

```python
at_pre_puppet(self, player, sessid=None)
```


 > Called just before a Player connects to this object
 > to puppet it.

 > player - connecting player object
 > sessid - session id controlling the connection

### DefaultObject.at_pre_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1000)]

```python
at_pre_unpuppet(self)
```


 > Called just before beginning to un-connect a puppeting
 > from this Player.

### DefaultObject.at_say
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1254)]

```python
at_say(self, speaker, message=None)
```


 > Called on this object if an object inside this object speaks.
 > The string returned from this method is the final form
 > of the speech. Obs - you don't have to add things like
 > 'you say: ' or similar, that is handled by the say command.

 > speaker - the object speaking
 > message - the words spoken.

### DefaultObject.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1018)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DefaultObject.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1026)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DefaultObject.at_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1135)]

```python
at_traverse(self, traversing_object, target_location=None)
```


 > This hook is responsible for handling the actual traversal, normally
 > by calling traversing_object.move_to(target_location). It is normally
 > only implemented by Exit objects. If it returns False (usually because
 > move_to returned False), at_after_traverse below should not be called
 > and instead at_failed_traverse should be called.

### DefaultObject.basetype_posthook_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L935)]

```python
basetype_posthook_setup(self)
```


 > Called once, after basetype_setup and at_object_creation. This
 > should generally not be overloaded unless you are redefining
 > how a room/exit/object works. It allows for basetype-like
 > setup after the object is created. An example of this is
 > EXITs, who need to know keys, aliases, locks etc to set up
 > their exit-cmdsets.

### DefaultObject.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L911)]

```python
basetype_setup(self)
```


 > This sets up the default properties of an Object,
 > just before the more general at_object_creation.

 > You normally don't need to change this unless you change some
 > fundamental things like names of permission groups.

### DefaultObject.clear_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L707)]

```python
clear_contents(self)
```


 > Moves all objects (players/things) to their home
 > location or to default home.

### DefaultObject.clear_exits
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L697)]

```python
clear_exits(self)
```


 > Destroys all of the exits and any exits pointing to this
 > object as a destination.

### DefaultObject.contents_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L289)]

```python
contents_get(self, exclude=None)
```


 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

 > exclude is one or more objects to not return

### DefaultObject.copy
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L752)]

```python
copy(self, new_key=None)
```


 > Makes an identical copy of this object. If you want to customize the
 > copy by changing some settings, use ObjectDB.object.copy_object()
 > directly.

 > new_key (string) - new key/name of copied object. If new_key is not
  specified, the copy will be named <old_key>_copy
  by default.
#### Returns: Object (copy of this one)

### DefaultObject.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L781)]

```python
delete(self)
```


 > Deletes this object.
 > Before deletion, this method makes sure to move all contained
 > objects to their respective home locations, as well as clean
 > up all exits to/from the object.

### DefaultObject.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L468)]

```python
execute_cmd(self, raw_string, sessid=None, **kwargs)
```


 > Do something as this object. This method is a copy of the execute_
 > cmd method on the session. This is never called normally, it's only
 > used when wanting specifically to let an object be the caller of a
 > command. It makes use of nicks of eventual connected players as well.

 > Argument:
 > raw_string (string) - raw command input
 > sessid (int) - optional session id to return results to
 > **kwargs - other keyword arguments will be added to the found command
  object instace as variables before it executes. This is
  unused by default Evennia but may be used to set flags and
  change operating paramaters for commands at run-time.

 > Returns Deferred - this is an asynchronous Twisted object that will
  not fire until the command has actually finished executing. To
  overload this one needs to attach callback functions to it, with
  addCallback(function). This function will be called with an
  eventual return value from the command execution.

  This return is not used at all by Evennia by default, but might
  be useful for coders intending to implement some sort of nested
  command structure.

### DefaultObject.move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L558)]

```python
move_to(self, destination, quiet=False, emit_to_obj=None, \
    use_destination=True, to_none=False, move_hooks=True)
```


 > Moves this object to a new location.

 > Moves this object to a new location. Note that if <destination> is an
 > exit object (i.e. it has "destination"!=None), the move_to will
 > happen to this destination and -not- into the exit object itself, unless
 > use_destination=False. Note that no lock checks are done by this
 > function, such things are assumed to have been handled before calling
 > move_to.

#### Args:
 - **destination** (Object):  Reference to the object to move to. This
  can also be an exit object, in which case the
  destination property is used as destination.
 - **quiet** (bool):  If true, turn off the calling of the emit hooks
  (announce_move_to/from etc)
 - **emit_to_obj** (Object):  object to receive error messages
 - **use_destination** (bool):  Default is for objects to use the "destination"
  property of destinations as the target to move to. Turning off this
  keyword allows objects to move "inside" exit objects.
 - **to_none** (bool):  Allow destination to be None. Note that no hooks are run when
  moving to a None location. If you want to run hooks, run them manually
  (and make sure they can manage None locations).
 - **move_hooks** (bool):  If False, turn off the calling of move-related hooks (at_before/after_move etc)
  with quiet=True, this is as quiet a move as can be done.

#### Returns:
 - **result** (bool):  True/False depending on if there were problems with the move.
  This method may also return various error messages to the
  emit_to_obj.

### DefaultObject.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L501)]

```python
msg(self, text=None, from_obj=None, sessid=0, **kwargs)
```


 > Emits something to a session attached to the object.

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

### DefaultObject.msg_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L544)]

```python
msg_contents(self, message, exclude=None, from_obj=None, **kwargs)
```


 > Emits something to all objects inside an object.

 > exclude is a list of objects not to send to. See self.msg() for
  more info.

### DefaultObject.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1198)]

```python
return_appearance(self, pobject=None)
```


 > This is a convenient hook for a 'look'
 > command to call.

### DefaultObject.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L313)]

```python
search(self, searchdata, global_search=False, use_nicks=True, \
    typeclass=None, location=None, attribute_name=None, quiet=False, \
    exact=False, candidates=None, nofound_string=None, \
    multimatch_string=None)
```


 > Returns the typeclass of an `Object` matching a search
 > string/condition

 > Perform a standard object search in the database, handling
 > multiple results and lack thereof gracefully. By default, only
 > objects in the current `location` of `self` or its inventory are searched for.

#### Args:
 - **searchdata** (str or obj):  Primary search criterion. Will be matched
  against `object.key` (with `object.aliases` second) unless
  the keyword attribute_name specifies otherwise.
  **Special strings:**
  - `#<num>`: search by unique dbref. This is always
  a global search.
  - `me,self`: self-reference to this object
  - `<num>-<string>` - can be used to differentiate
  between multiple same-named matches
 - **global_search** (bool):  Search all objects globally. This is overruled
  by `location` keyword.
 - **use_nicks** (bool):  Use nickname-replace (nicktype "object") on `searchdata`.
 - **typeclass** (str or Typeclass, or list of either):  Limit search only
  to `Objects` with this typeclass. May be a list of typeclasses
  for a broader search.
 - **location** (Object):  Specify a location to search, if different from the
  self's given `location` plus its contents. This can also
  be a list of locations.
 - **attribute_name** (str):  Define which property to search. If set, no
  key+alias search will be performed. This can be used
  to search database fields (db_ will be automatically
  appended), and if that fails, it will try to return
  objects having Attributes with this name and value
  equal to searchdata. A special use is to search for
  "key" here if you want to do a key-search without
  including aliases.
 - **quiet** (bool):  don't display default error messages - this tells the
  search method that the user wants to handle all errors
  themselves. It also changes the return value type, see
  below.
 - **exact** (bool):  if unset (default) - prefers to match to beginning of
  string rather than not matching at all. If set, requires
  exact mathing of entire string.
 - **candidates** (list of objects):  this is an optional custom list of objects
  to search (filter) between. It is ignored if `global_search`
  is given. If not set, this list will automatically be defined
  to include the location, the contents of location and the
  caller's contents (inventory).
 - **nofound_string** (str):   optional custom string for not-found error message.
 - **multimatch_string** (str):  optional custom string for multimatch error header.

#### Returns:
 - **match** (Object, None or list):  will return an Object/None if `quiet=False`,
  otherwise it will return a list of 0, 1 or more matches.

#### Notes:
To find Players, use eg. `evennia.player_search`. If
`quiet=False`, error messages will be handled by
`settings.SEARCH_AT_RESULT` and echoed automatically (on
error, return will be `None`). If `quiet=True`, the error
messaging is assumed to be handled by the caller.

### DefaultObject.search_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L433)]

```python
search_player(self, searchdata, quiet=False)
```


 > Simple shortcut wrapper to search for players, not characters.

 > searchdata - search criterion - the key or dbref of the player
  to search for. If this is "here" or "me", search
  for the player connected to this object.
 > quiet - return the results as a list rather than echo eventual
  standard error messages.

#### Returns:
  quiet=False (default):
  no match or multimatch:
  auto-echoes errors to self.msg, then returns None
  (results are handled by settings.SEARCH_AT_RESULT
  and settings.SEARCH_AT_MULTIMATCH_INPUT)
  match:
  a unique player match
  quiet=True:
  no match or multimatch:
  returns None or list of multi-matches
  match:
  a unique object match



-------------------

## DefaultRoom
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1348)]


 > This is the base room object. It's just like any Object except its
 > location is None.

('DefaultRoom', '### DefaultRoom.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]\n\n```python\n`__init__`(self, *args, **kwargs)\n```\n\n\n > This is the main function of the typeclass system -\n > to dynamically re-apply a class based on the\n > db_typeclass_path rather than use the one in the model.\n\n')


 - **cmdset_storage**
 - **contents**
 - **date_created**
 - **db**
 - **db_attributes**
 - **db_destination**
 - **db_home**
 - **db_location**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **destination**
 - **destinations_set**
 - **exits**
 - **has_player**
 - **hide_from_objects_set**
 - **home**
 - **homes_set**
 - **is_superuser**
 - **key**
 - **location**
 - **locations_set**
 - **lock_storage**
 - **name**
 - **ndb**
 - **pk**
 - **player**
 - **receiver_object_set**
 - **scriptdb_set**
 - **sender_object_set**
 - **sessions**
 - **typeclass_path**


#### Handler: `DefaultRoom.cmdset`
#### Handler: `DefaultRoom.nicks`
#### Handler: `DefaultRoom.scripts`
#### Handler: `DefaultRoom.sessid`

### DefaultRoom.announce_move_from
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1059)]

```python
announce_move_from(self, destination=None)
```


 > Called if the move is to be announced. This is
 > called while we are still standing in the old
 > location.

 > destination - the place we are going to.

### DefaultRoom.announce_move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1076)]

```python
announce_move_to(self, source_location=None)
```


 > Called after the move if the move was not quiet. At this
 > point we are standing in the new location.

 > source_location - the place we came from

### DefaultRoom.at_access
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1033)]

```python
at_access(self, result, accessing_obj, access_type=None, **kwargs)
```


 > This is called with the result of an access call, along with
 > any kwargs used for that call. The return of this method does
 > not affect the result of the lock check. It can be used e.g. to
 > customize error messages in a central location or other effects
 > based on the access result.

### DefaultRoom.at_after_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1099)]

```python
at_after_move(self, source_location=None)
```


 > Called after move has completed, regardless of quiet mode or not.
 > Allows changes to the object due to the location it is now in.

 > source_location - where we came from. This may be None.

### DefaultRoom.at_after_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1145)]

```python
at_after_traverse(self, traversing_object, source_location=None)
```


 > Called just after an object successfully used this object to
 > traverse to another object (i.e. this object is a type of Exit)

 > The target location should normally be available as self.destination.

### DefaultRoom.at_before_move
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1046)]

```python
at_before_move(self, destination=None)
```


 > Called just before starting to move
 > this object to destination.

 > destination - the object we are moving to

 > If this method returns False/None, the move
 > is cancelled before it is even started.

### DefaultRoom.at_before_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1126)]

```python
at_before_traverse(self, traversing_object=None)
```


 > Called just before an object uses this object to
 > traverse to another object (i.e. this object is a type of Exit)

 > The target location should normally be available as self.destination.

### DefaultRoom.at_cmdset_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L971)]

```python
at_cmdset_get(self, **kwargs)
```


 > Called just before cmdsets on this object are requested by the
 > command handler. If changes need to be done on the fly to the
 > cmdset before passing them on to the cmdhandler, this is the
 > place to do it. This is called also if the object currently
 > have no cmdsets. **kwargs are usually not set but could be
 > used e.g. to force rebuilding of a dynamically created cmdset
 > or similar.

### DefaultRoom.at_desc
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1228)]

```python
at_desc(self, looker=None)
```


 > This is called whenever someone looks
 > at this object. Looker is the looking
 > object.

### DefaultRoom.at_drop
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1246)]

```python
at_drop(self, dropper=None)
```


 > Called when this object has been dropped.

 > dropper - the object which just dropped this object.

### DefaultRoom.at_failed_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1154)]

```python
at_failed_traverse(self, traversing_object=None)
```


 > This is called if an object fails to traverse this object for some
 > reason. It will not be called if the attribute err_traverse is defined,
 > that attribute will then be echoed back instead.

### DefaultRoom.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L850)]

```python
at_first_save(self)
```


 > This is called by the typeclass system whenever an instance of
 > this class is saved for the first time. It is a generic hook
 > for calling the startup hooks for the various game entities.
 > When overloading you generally don't overload this but
 > overload the hooks called by this method.

### DefaultRoom.at_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1236)]

```python
at_get(self, getter=None)
```


 > Called when this object has been picked up. Obs-
 > this method cannot stop the pickup - use permissions
 > for that!

 > getter - the object getting this object.

### DefaultRoom.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L961)]

```python
at_init(self)
```


 > This is always called whenever this object is initiated --
 > that is, whenever it its typeclass is cached from memory. This
 > happens on-demand first time the object is used or activated
 > in some way after being created but also after each server
 > restart or reload.

### DefaultRoom.at_msg_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1162)]

```python
at_msg_receive(self, text=None, **kwargs)
```


 > This hook is called whenever someone
 > sends a message to this object.

 > Note that from_obj may be None if the sender did
 > not include itself as an argument to the obj.msg()
 > call - so you have to check for this. .

 > Consider this a pre-processing method before
 > msg is passed on to the user sesssion. If this
 > method returns False, the msg will not be
 > passed on.
 > Input:
  msg = the message received
  from_obj = the one sending the message
 > Output:
  boolean True/False

### DefaultRoom.at_msg_send
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1183)]

```python
at_msg_send(self, text=None, to_obj=None, **kwargs)
```


 > This is a hook that is called when /this/ object
 > sends a message to another object with obj.msg()
 > while also specifying that it is the one sending.

 > Note that this method is executed on the object
 > passed along with the msg() function (i.e. using
 > obj.msg(msg, from_obj=caller) will then launch caller.at_msg())
 > and if no object was passed, it will never be called.

### DefaultRoom.at_object_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L946)]

```python
at_object_creation(self)
```


 > Called once, when this object is first created. This is
 > the normal hook to overload for most object types.

### DefaultRoom.at_object_delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L953)]

```python
at_object_delete(self)
```


 > Called just before the database object is
 > permanently delete()d from the database. If
 > this method returns False, deletion is aborted.

### DefaultRoom.at_object_leave
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1108)]

```python
at_object_leave(self, moved_obj, target_location=None)
```


 > Called just before an object leaves from inside this object

 > moved_obj - the object leaving
 > target_location - where the object is going.

### DefaultRoom.at_object_receive
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1117)]

```python
at_object_receive(self, moved_obj, source_location=None)
```


 > Called after an object has been moved into this object.

 > moved_obj - the object moved into this one
 > source_location - where moved_object came from.

### DefaultRoom.at_post_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L993)]

```python
at_post_puppet(self)
```


 > Called just after puppeting has been completed and
 > all Player<->Object links have been established.

### DefaultRoom.at_post_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1007)]

```python
at_post_unpuppet(self, player, sessid=None)
```


 > Called just after the Player successfully disconnected
 > from this object, severing all connections.

 > player - the player object that just disconnected from
  this object.
 > sessid - session id controlling the connection

### DefaultRoom.at_pre_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L983)]

```python
at_pre_puppet(self, player, sessid=None)
```


 > Called just before a Player connects to this object
 > to puppet it.

 > player - connecting player object
 > sessid - session id controlling the connection

### DefaultRoom.at_pre_unpuppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1000)]

```python
at_pre_unpuppet(self)
```


 > Called just before beginning to un-connect a puppeting
 > from this Player.

### DefaultRoom.at_say
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1254)]

```python
at_say(self, speaker, message=None)
```


 > Called on this object if an object inside this object speaks.
 > The string returned from this method is the final form
 > of the speech. Obs - you don't have to add things like
 > 'you say: ' or similar, that is handled by the say command.

 > speaker - the object speaking
 > message - the words spoken.

### DefaultRoom.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1018)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DefaultRoom.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1026)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DefaultRoom.at_traverse
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1135)]

```python
at_traverse(self, traversing_object, target_location=None)
```


 > This hook is responsible for handling the actual traversal, normally
 > by calling traversing_object.move_to(target_location). It is normally
 > only implemented by Exit objects. If it returns False (usually because
 > move_to returned False), at_after_traverse below should not be called
 > and instead at_failed_traverse should be called.

### DefaultRoom.basetype_posthook_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L935)]

```python
basetype_posthook_setup(self)
```


 > Called once, after basetype_setup and at_object_creation. This
 > should generally not be overloaded unless you are redefining
 > how a room/exit/object works. It allows for basetype-like
 > setup after the object is created. An example of this is
 > EXITs, who need to know keys, aliases, locks etc to set up
 > their exit-cmdsets.

### DefaultRoom.basetype_setup
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1353)]

```python
basetype_setup(self)
```


 > Simple setup, shown as an example
 > (since default is None anyway)

### DefaultRoom.clear_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L707)]

```python
clear_contents(self)
```


 > Moves all objects (players/things) to their home
 > location or to default home.

### DefaultRoom.clear_exits
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L697)]

```python
clear_exits(self)
```


 > Destroys all of the exits and any exits pointing to this
 > object as a destination.

### DefaultRoom.contents_get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L289)]

```python
contents_get(self, exclude=None)
```


 > Returns the contents of this object, i.e. all
 > objects that has this object set as its location.
 > This should be publically available.

 > exclude is one or more objects to not return

### DefaultRoom.copy
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L752)]

```python
copy(self, new_key=None)
```


 > Makes an identical copy of this object. If you want to customize the
 > copy by changing some settings, use ObjectDB.object.copy_object()
 > directly.

 > new_key (string) - new key/name of copied object. If new_key is not
  specified, the copy will be named <old_key>_copy
  by default.
#### Returns: Object (copy of this one)

### DefaultRoom.delete
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L781)]

```python
delete(self)
```


 > Deletes this object.
 > Before deletion, this method makes sure to move all contained
 > objects to their respective home locations, as well as clean
 > up all exits to/from the object.

### DefaultRoom.execute_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L468)]

```python
execute_cmd(self, raw_string, sessid=None, **kwargs)
```


 > Do something as this object. This method is a copy of the execute_
 > cmd method on the session. This is never called normally, it's only
 > used when wanting specifically to let an object be the caller of a
 > command. It makes use of nicks of eventual connected players as well.

 > Argument:
 > raw_string (string) - raw command input
 > sessid (int) - optional session id to return results to
 > **kwargs - other keyword arguments will be added to the found command
  object instace as variables before it executes. This is
  unused by default Evennia but may be used to set flags and
  change operating paramaters for commands at run-time.

 > Returns Deferred - this is an asynchronous Twisted object that will
  not fire until the command has actually finished executing. To
  overload this one needs to attach callback functions to it, with
  addCallback(function). This function will be called with an
  eventual return value from the command execution.

  This return is not used at all by Evennia by default, but might
  be useful for coders intending to implement some sort of nested
  command structure.

### DefaultRoom.move_to
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L558)]

```python
move_to(self, destination, quiet=False, emit_to_obj=None, \
    use_destination=True, to_none=False, move_hooks=True)
```


 > Moves this object to a new location.

 > Moves this object to a new location. Note that if <destination> is an
 > exit object (i.e. it has "destination"!=None), the move_to will
 > happen to this destination and -not- into the exit object itself, unless
 > use_destination=False. Note that no lock checks are done by this
 > function, such things are assumed to have been handled before calling
 > move_to.

#### Args:
 - **destination** (Object):  Reference to the object to move to. This
  can also be an exit object, in which case the
  destination property is used as destination.
 - **quiet** (bool):  If true, turn off the calling of the emit hooks
  (announce_move_to/from etc)
 - **emit_to_obj** (Object):  object to receive error messages
 - **use_destination** (bool):  Default is for objects to use the "destination"
  property of destinations as the target to move to. Turning off this
  keyword allows objects to move "inside" exit objects.
 - **to_none** (bool):  Allow destination to be None. Note that no hooks are run when
  moving to a None location. If you want to run hooks, run them manually
  (and make sure they can manage None locations).
 - **move_hooks** (bool):  If False, turn off the calling of move-related hooks (at_before/after_move etc)
  with quiet=True, this is as quiet a move as can be done.

#### Returns:
 - **result** (bool):  True/False depending on if there were problems with the move.
  This method may also return various error messages to the
  emit_to_obj.

### DefaultRoom.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L501)]

```python
msg(self, text=None, from_obj=None, sessid=0, **kwargs)
```


 > Emits something to a session attached to the object.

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

### DefaultRoom.msg_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L544)]

```python
msg_contents(self, message, exclude=None, from_obj=None, **kwargs)
```


 > Emits something to all objects inside an object.

 > exclude is a list of objects not to send to. See self.msg() for
  more info.

### DefaultRoom.return_appearance
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L1198)]

```python
return_appearance(self, pobject=None)
```


 > This is a convenient hook for a 'look'
 > command to call.

### DefaultRoom.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L313)]

```python
search(self, searchdata, global_search=False, use_nicks=True, \
    typeclass=None, location=None, attribute_name=None, quiet=False, \
    exact=False, candidates=None, nofound_string=None, \
    multimatch_string=None)
```


 > Returns the typeclass of an `Object` matching a search
 > string/condition

 > Perform a standard object search in the database, handling
 > multiple results and lack thereof gracefully. By default, only
 > objects in the current `location` of `self` or its inventory are searched for.

#### Args:
 - **searchdata** (str or obj):  Primary search criterion. Will be matched
  against `object.key` (with `object.aliases` second) unless
  the keyword attribute_name specifies otherwise.
  **Special strings:**
  - `#<num>`: search by unique dbref. This is always
  a global search.
  - `me,self`: self-reference to this object
  - `<num>-<string>` - can be used to differentiate
  between multiple same-named matches
 - **global_search** (bool):  Search all objects globally. This is overruled
  by `location` keyword.
 - **use_nicks** (bool):  Use nickname-replace (nicktype "object") on `searchdata`.
 - **typeclass** (str or Typeclass, or list of either):  Limit search only
  to `Objects` with this typeclass. May be a list of typeclasses
  for a broader search.
 - **location** (Object):  Specify a location to search, if different from the
  self's given `location` plus its contents. This can also
  be a list of locations.
 - **attribute_name** (str):  Define which property to search. If set, no
  key+alias search will be performed. This can be used
  to search database fields (db_ will be automatically
  appended), and if that fails, it will try to return
  objects having Attributes with this name and value
  equal to searchdata. A special use is to search for
  "key" here if you want to do a key-search without
  including aliases.
 - **quiet** (bool):  don't display default error messages - this tells the
  search method that the user wants to handle all errors
  themselves. It also changes the return value type, see
  below.
 - **exact** (bool):  if unset (default) - prefers to match to beginning of
  string rather than not matching at all. If set, requires
  exact mathing of entire string.
 - **candidates** (list of objects):  this is an optional custom list of objects
  to search (filter) between. It is ignored if `global_search`
  is given. If not set, this list will automatically be defined
  to include the location, the contents of location and the
  caller's contents (inventory).
 - **nofound_string** (str):   optional custom string for not-found error message.
 - **multimatch_string** (str):  optional custom string for multimatch error header.

#### Returns:
 - **match** (Object, None or list):  will return an Object/None if `quiet=False`,
  otherwise it will return a list of 0, 1 or more matches.

#### Notes:
To find Players, use eg. `evennia.player_search`. If
`quiet=False`, error messages will be handled by
`settings.SEARCH_AT_RESULT` and echoed automatically (on
error, return will be `None`). If `quiet=True`, the error
messaging is assumed to be handled by the caller.

### DefaultRoom.search_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L433)]

```python
search_player(self, searchdata, quiet=False)
```


 > Simple shortcut wrapper to search for players, not characters.

 > searchdata - search criterion - the key or dbref of the player
  to search for. If this is "here" or "me", search
  for the player connected to this object.
 > quiet - return the results as a list rather than echo eventual
  standard error messages.

#### Returns:
  quiet=False (default):
  no match or multimatch:
  auto-echoes errors to self.msg, then returns None
  (results are handled by settings.SEARCH_AT_RESULT
  and settings.SEARCH_AT_MULTIMATCH_INPUT)
  match:
  a unique player match
  quiet=True:
  no match or multimatch:
  returns None or list of multi-matches
  match:
  a unique object match



-------------------

## SessidHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L44)]


 > Handles the get/setting of the sessid
 > comma-separated integer field

('SessidHandler', '### SessidHandler.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L49)]\n\n```python\n`__init__`(self, obj=None)\n```\n\n\n\n\n')





### SessidHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L62)]

```python
add(self, sessid=None)
```


 > Add sessid to handler

### SessidHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L57)]

```python
get(self)
```


 > Returns a list of one or more session ids

### SessidHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L80)]

```python
clear(self)
```


 > Clear sessids

### SessidHandler.count
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L86)]

```python
count(self)
```


 > Return amount of sessions connected

### SessidHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L57)]

```python
get(self)
```


 > Returns a list of one or more session ids

### SessidHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/objects.py#L72)]

```python
remove(self, sessid=None)
```


 > Remove sessid from handler





