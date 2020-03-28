
**Source:** [evennia/commands/default/building.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L0) | **[^up](evennia.commands.default)**

-------------------

Building and world design commands

-------------------

**Module global variables**

- **LIST_APPEND_CHAR**
- **CHAR_TYPECLASS**
- **ROOM_TYPECLASS**
- **EXIT_TYPECLASS**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Exception
  - [LockException](evennia.locks.lockhandler#lockexception)
- object
  - [EvEditor](evennia.utils.eveditor#eveditor)
  - [EvMore](evennia.utils.evmore#evmore)
- Aggregate
  - Max
  - Min
- Node
  - Q
- [Command](evennia.commands.command#command)
  - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
    - _**[CmdDesc](evennia.commands.default.building#cmddesc)**_
    - _**[CmdDestroy](evennia.commands.default.building#cmddestroy)**_
    - _**[CmdFind](evennia.commands.default.building#cmdfind)**_
    - _**[CmdLink](evennia.commands.default.building#cmdlink)**_
      - _**[CmdSetHome](evennia.commands.default.building#cmdsethome)**_
      - _**[CmdUnLink](evennia.commands.default.building#cmdunlink)**_
    - _**[CmdListCmdSets](evennia.commands.default.building#cmdlistcmdsets)**_
    - _**[CmdScript](evennia.commands.default.building#cmdscript)**_
    - _**[CmdSetObjAlias](evennia.commands.default.building#cmdsetobjalias)**_
    - _**[CmdSpawn](evennia.commands.default.building#cmdspawn)**_
    - _**[CmdTag](evennia.commands.default.building#cmdtag)**_
    - _**[CmdTeleport](evennia.commands.default.building#cmdteleport)**_
    - _**[CmdTunnel](evennia.commands.default.building#cmdtunnel)**_
    - _**[CmdTypeclass](evennia.commands.default.building#cmdtypeclass)**_
    - _**[ObjManipCommand](evennia.commands.default.building#objmanipcommand)**_
      - _**[CmdCopy](evennia.commands.default.building#cmdcopy)**_
      - _**[CmdCpAttr](evennia.commands.default.building#cmdcpattr)**_
      - _**[CmdCreate](evennia.commands.default.building#cmdcreate)**_
      - _**[CmdDig](evennia.commands.default.building#cmddig)**_
      - _**[CmdExamine](evennia.commands.default.building#cmdexamine)**_
      - _**[CmdLock](evennia.commands.default.building#cmdlock)**_
      - _**[CmdMvAttr](evennia.commands.default.building#cmdmvattr)**_
      - _**[CmdName](evennia.commands.default.building#cmdname)**_
      - _**[CmdOpen](evennia.commands.default.building#cmdopen)**_
      - _**[CmdSetAttribute](evennia.commands.default.building#cmdsetattribute)**_
      - _**[CmdWipe](evennia.commands.default.building#cmdwipe)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ObjectDB](evennia.objects.models#objectdb)

-------------------

*No functions found.*

-------------------

## CmdCopy
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L248)]


 *copy an object and its properties*

 *Usage:*
  copy[/reset] <original obj> [= <new_name>][;alias;alias..]
  [:<new_location>] [,<new_name2> ...]

 *switch:*
  reset - make a 'clean' copy off the object, thus
  removing any changes that might have been made to the original
  since it was first created.

 *Create one or more copies of an object. If you don't supply any targets,*
 *one exact copy of the original object will be created with the name *_copy.*



### CmdCopy.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdCpAttr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L334)]


 *copy attributes between objects*

 *Usage:*
  cpattr[/switch] <obj>/<attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
  cpattr[/switch] <obj>/<attr> = <obj1> [,<obj2>,<obj3>,...]
  cpattr[/switch] <attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
  cpattr[/switch] <attr> = <obj1>[,<obj2>,<obj3>,...]

 *Switches:*
  move - delete the attribute from the source object after copying.

#### Example:
  cpattr coolness = Anna/chillout, Anna/nicety, Tom/nicety
  ->
  copies the coolness attribute (defined on yourself), to attributes
  on Anna and Tom.

 *Copy the attribute one object to one or more attributes on another object.*
 *If you don't supply a source object, yourself is used.*



### CmdCpAttr.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdCreate
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L521)]


 *create new objects*

 *Usage:*
  create[/drop] <objname>[;alias;alias...][:typeclass], <objname>...

 *switch:*
  drop - automatically drop the new object into your current
  location (this is not echoed). This also sets the new
  object's home to the current location rather than to you.

 *Creates one or more new objects. If typeclass is given, the object*
 *is created as a child of this typeclass. The typeclass script is*
 *assumed to be located under types/ and any further*
 *directory structure is given in Python notation. So if you have a*
 *correct typeclass 'RedButton' defined in*
 *types/examples/red_button.py, you could create a new*
 *object of this type like this:*

  create/drop button;red : examples.red_button.RedButton



### CmdCreate.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdDesc
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L623)]


 *describe an object or the current room.*

 *Usage:*
  desc [<obj> =] <description>

 *Switches:*
  edit - Open up a line editor for more advanced editing.

 *Sets the "desc" attribute on an object. If an object is not given,*
 *describe the current room.*



### CmdDesc.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdDestroy
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L699)]


 *permanently delete objects*

 *Usage:*
  destroy[/switches] [obj, obj2, obj3, [dbref-dbref], ...]

 *Switches:*
  override - The destroy command will usually avoid accidentally
  destroying account objects. This switch overrides this safety.
  force - destroy without confirmation.
#### Examples:
  destroy house, roof, door, 44-78
  destroy 5-10, flower, 45
  destroy/force north

 *Destroys one or many objects. If dbrefs are used, a range to delete can be*
 *given, e.g. 4-10. Also the end points will be deleted. This command*
 *displays a confirmation before destroying, to make sure of your choice.*
 *You can specify the /force switch to bypass this confirmation.*



### CmdDestroy.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdDig
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L839)]


 *build new rooms and connect them to the current location*

 *Usage:*
  dig[/switches] <roomname>[;alias;alias...][:typeclass]
  [= <exit_to_there>[;alias][:typeclass]]
  [, <exit_to_here>[;alias][:typeclass]]

 *Switches:*
  tel or teleport - move yourself to the new room

#### Examples:
  dig kitchen = north;n, south;s
  dig house:myrooms.MyHouseTypeclass
  dig sheer cliff;cliff;sheer = climb up, climb down

 *This command is a convenient way to build rooms quickly; it creates the*
 *new room and you can optionally set up exits back and forth between your*
 *current room and the new one. You can add as many aliases as you*
 *like to the name of the room and the exits in question; an example*
 *would be 'north;no;n'.*



### CmdDig.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdExamine
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2336)]


 *get detailed information about an object*

 *Usage:*
  examine [<object>[/attrname]]
  examine [*<account>[/attrname]]

 *Switch:*
  account - examine an Account (same as adding *)
  object - examine an Object (useful when OOC)

 *The examine command shows detailed game info about an*
 *object and optionally a specific attribute on it.*
 *If object is not specified, the current location is examined.*

 *Append a * before the search string to examine an account.*



### CmdExamine.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdFind
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2664)]


 *search the database for objects*

 *Usage:*
  find[/switches] <name or dbref or *account> [= dbrefmin[-dbrefmax]]
  locate - this is a shorthand for using the /loc switch.

 *Switches:*
  room       - only look for rooms (location=None)
  exit       - only look for exits (destination!=None)
  char       - only look for characters (BASE_CHARACTER_TYPECLASS)
  exact      - only exact matches are returned.
  loc        - display object location if exists and match has one result
  startswith - search for names starting with the string, rather than containing

 *Searches the database for an object of a particular name or exact #dbref.*
 *Use *accountname to search for an account. The switches allows for*
 *limiting object matches to certain game entities. Dbrefmin and dbrefmax*
 *limits matches to within the given dbrefs range, or above/below if only*
 *one is given.*



### CmdFind.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdLink
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1092)]


 *link existing rooms together with exits*

 *Usage:*
  link[/switches] <object> = <target>
  link[/switches] <object> =
  link[/switches] <object>

 *Switch:*
  twoway - connect two exits. For this to work, BOTH <object>
  and <target> must be exit objects.

 *If <object> is an exit, set its destination to <target>. Two-way operation*
 *instead sets the destination to the *locations* of the respective given*
 *arguments.*
 *The second form (a lone =) sets the destination to None (same as*
 *the unlink command) and the third form (without =) just shows the*
 *currently set destination.*



### CmdLink.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdListCmdSets
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1291)]


 *list command sets defined on an object*

 *Usage:*
  cmdsets <obj>

 *This displays all cmdsets assigned*
 *to a user. Defaults to yourself.*



### CmdListCmdSets.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdLock
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2203)]


 *assign a lock definition to an object*

 *Usage:*
  lock <object or *account>[ = <lockstring>]
  or
  lock[/switch] <object or *account>/<access_type>

 *Switch:*
  del - delete given access type
  view - view lock associated with given access type (default)

 *If no lockstring is given, shows all locks on*
 *object.*

 *Lockstring is of the form*
 - **access_type**: [NOT] func1(args)[ AND|OR][ NOT] func2(args) ...]
 *Where func1, func2 ... valid lockfuncs with or without arguments.*
 *Separator expressions need not be capitalized.*

 *For example:*
'get: id(25) or perm(Admin)'
 *The 'get' lock access_type is checked e.g. by the 'get' command.*
 *An object locked with this example lock will only be possible to pick up*
 *by Admins or by an object with id=25.*

 *You can add several access_types after one another by separating*
 *them by ';', i.e:*
'get:id(25); delete:perm(Builder)'



### CmdLock.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdMvAttr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L479)]


 *move attributes between objects*

 *Usage:*
  mvattr[/switch] <obj>/<attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
  mvattr[/switch] <obj>/<attr> = <obj1> [,<obj2>,<obj3>,...]
  mvattr[/switch] <attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
  mvattr[/switch] <attr> = <obj1>[,<obj2>,<obj3>,...]

 *Switches:*
  copy - Don't delete the original after moving.

 *Move an attribute from one object to one or more attributes on another*
 *object. If you don't supply a source object, yourself is used.*



### CmdMvAttr.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdName
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1321)]


 *change the name and/or aliases of an object*

 *Usage:*
  name <obj> = <newname>;alias1;alias2

 *Rename an object to something new. Use *obj to*
 *rename an account.*



### CmdName.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdOpen
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1396)]


 *open a new exit from the current room*

 *Usage:*
  open <new exit>[;alias;alias..][:typeclass] [,<return exit>[;alias;..][:typeclass]]] = <destination>

 *Handles the creation of exits. If a destination is given, the exit*
 *will point there. The <return exit> argument sets up an exit at the*
 *destination leading back to the current room. Destination name*
 *can be given both as a #dbref and a name, if that name is globally*
 *unique.*



### CmdOpen.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdScript
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2982)]


 *attach a script to an object*

 *Usage:*
  script[/switch] <obj> [= script_path or <scriptkey>]

 *Switches:*
  start - start all non-running scripts on object, or a given script only
  stop - stop all scripts on objects, or a given script only

 *If no script path/key is given, lists all scripts active on the given*
 *object.*
 *Script path can be given from the base location for scripts as given in*
 *settings. If adding a new script, it will be started automatically*
 *(no /start switch is needed). Using the /start or /stop switches on an*
 *object without specifying a script key/path will start/stop ALL scripts on*
 *the object.*



### CmdScript.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdSetAttribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1573)]


 *set attribute on an object or account*

 *Usage:*
  set <obj>/<attr> = <value>
  set <obj>/<attr> =
  set <obj>/<attr>
  set *<account>/<attr> = <value>

 *Switch:*
 - **edit**:  Open the line editor (string values only)
 - **script**:  If we're trying to set an attribute on a script
 - **channel**:  If we're trying to set an attribute on a channel
 - **account**:  If we're trying to set an attribute on an account
 - **room**:  Setting an attribute on a room (global search)
 - **exit**:  Setting an attribute on an exit (global search)
 - **char**:  Setting an attribute on a character (global search)
 - **character**:  Alias for char, as above.

 *Sets attributes on objects. The second example form above clears a*
 *previously set attribute while the third form inspects the current value of*
 *the attribute (if any). The last one (with the star) is a shortcut for*
 *operating on a player Account rather than an Object.*

 *The most common data to save with this command are strings and*
 *numbers. You can however also set Python primitives such as lists,*
 *dictionaries and tuples on objects (this might be important for*
 *the functionality of certain custom objects).  This is indicated*
 *by you starting your value with one of |c'|n, |c"|n, |c(|n, |c[|n*
 *or |c{ |n.*

 *Once you have stored a Python primitive as noted above, you can include*
 *|c[<key>]|n in <attr> to reference nested values in e.g. a list or dict.*

 *Remember that if you use Python primitives like this, you must*
 *write proper Python syntax too - notably you must include quotes*
 *around your strings or you will get an error.*



### CmdSetAttribute.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdSetHome
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1234)]


 *set an object's home location*

 *Usage:*
  sethome <obj> [= <home_location>]
  sethom <obj>

 *The "home" location is a "safety" location for objects; they*
 *will be moved there if their current location ceases to exist. All*
 *objects should always have a home location for this reason.*
 *It is also a convenient target of the "home" command.*

 *If no location is given, just view the object's home location.*



### CmdSetHome.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdSetObjAlias
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L128)]


 *adding permanent aliases for object*

 *Usage:*
  alias <obj> [= [alias[,alias,alias,...]]]
  alias <obj> =
  alias/category <obj> = [alias[,alias,...]:<category>

 *Switches:*
  category - requires ending input with :category, to store the
  given aliases with the given category.

 *Assigns aliases to an object so it can be referenced by more*
 *than one name. Assign empty to remove all aliases from object. If*
 *assigning a category, all aliases given will be using this category.*

 *Observe that this is not the same thing as personal aliases*
 *created with the 'nick' command! Aliases set with alias are*
 *changing the object in question, making those aliases usable*
 *by everyone.*



### CmdSetObjAlias.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdSpawn
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L3230)]


 *spawn objects from prototype*

 *Usage:*
  spawn[/noloc] <prototype_key>
  spawn[/noloc] <prototype_dict>

  spawn/search [prototype_keykey][;tag[,tag]]
  spawn/list [tag, tag, ...]
  spawn/show [<prototype_key>]
  spawn/update <prototype_key>

  spawn/save <prototype_dict>
  spawn/edit [<prototype_key>]
  olc     - equivalent to spawn/edit

 *Switches:*
  noloc - allow location to be None if not specified explicitly. Otherwise,
  location will default to caller's current location.
  search - search prototype by name or tags.
  list - list available prototypes, optionally limit by tags.
  show, examine - inspect prototype by key. If not given, acts like list.
  save - save a prototype to the database. It will be listable by /list.
  delete - remove a prototype from database, if allowed to.
  update - find existing objects with the same prototype_key and update
  them with latest version of given prototype. If given with /save,
  will auto-update all objects with the old version of the prototype
  without asking first.
  edit, olc - create/manipulate prototype in a menu interface.

#### Example:
  spawn GOBLIN
  spawn {"key":"goblin", "typeclass":"monster.Monster", "location":"#2"}
  spawn/save {"key": "grunt", prototype: "goblin"};;mobs;edit:all()

 *Dictionary keys:*
  |wprototype_parent  |n - name of parent prototype to use. Required if typeclass is
  not set. Can be a path or a list for multiple inheritance (inherits
  left to right). If set one of the parents must have a typeclass.
  |wtypeclass  |n - string. Required if prototype_parent is not set.
  |wkey        |n - string, the main object identifier
  |wlocation   |n - this should be a valid object or #dbref
  |whome       |n - valid object or #dbref
  |wdestination|n - only valid for exits (object or dbref)
  |wpermissions|n - string or list of permission strings
  |wlocks      |n - a lock-string
  |waliases    |n - string or list of strings.
  |wndb_|n<name>  - value of a nattribute (ndb_ is stripped)

  |wprototype_key|n   - name of this prototype. Unique. Used to store/retrieve from db
  and update existing prototyped objects if desired.
  |wprototype_desc|n  - desc of this prototype. Used in listings
  |wprototype_locks|n - locks of this prototype. Limits who may use prototype
  |wprototype_tags|n  - tags of this prototype. Used to find prototype

  any other keywords are interpreted as Attributes and their values.

 *The available prototypes are defined globally in modules set in*
 *settings.PROTOTYPE_MODULES. If spawn is used without arguments it*
 *displays a list of available prototypes.*



### CmdSpawn.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdTag
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L3090)]


 *handles the tags of an object*

 *Usage:*
  tag[/del] <obj> [= <tag>[:<category>]]
  tag/search <tag>[:<category]

 *Switches:*
  search - return all objects with a given Tag
  del - remove the given tag. If no tag is specified,
  clear all tags on object.

 *Manipulates and lists tags on objects. Tags allow for quick*
 *grouping of and searching for objects.  If only <obj> is given,*
 *list all tags on the object.  If /search is used, list objects*
 *with the given tag.*
 *The category can be used for grouping tags themselves, but it*
 *should be used with restrain - tags on their own are usually*
 *enough to for most grouping schemes.*



### CmdTag.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdTeleport
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2864)]


 *teleport object to another location*

 *Usage:*
  tel/switch [<object> to||=] <target location>

#### Examples:
  tel Limbo
  tel/quiet box = Limbo
  tel/tonone box

 *Switches:*
  quiet  - don't echo leave/arrive messages to the source/target
  locations for the move.
  intoexit - if target is an exit, teleport INTO
  the exit object instead of to its destination
  tonone - if set, teleport the object to a None-location. If this
  switch is set, <target location> is ignored.
  Note that the only way to retrieve
  an object from a None location is by direct #dbref
  reference. A puppeted object cannot be moved to None.
  loc - teleport object to the target's location instead of its contents

 *Teleports an object somewhere. If no object is given, you yourself are*
 *teleported to the target location.*



### CmdTeleport.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdTunnel
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L992)]


 *create new rooms in cardinal directions only*

 *Usage:*
  tunnel[/switch] <direction>[:typeclass] [= <roomname>[;alias;alias;...][:typeclass]]

 *Switches:*
  oneway - do not create an exit back to the current location
  tel - teleport to the newly created room

#### Example:
  tunnel n
  tunnel n = house;mike's place;green building

 *This is a simple way to build using pre-defined directions:*
|wn,ne,e,se,s,sw,w,nw|n (north, northeast etc)
|wu,d|n (up and down)
|wi,o|n (in and out)
 *The full names (north, in, southwest, etc) will always be put as*
 *main name for the exit, using the abbreviation as an alias (so an*
 *exit will always be able to be used with both "north" as well as*
 *"n" for example). Opposite directions will automatically be*
 *created back from the new room unless the /oneway switch is given.*
 *For more flexibility and power in creating rooms, use dig.*



### CmdTunnel.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdTypeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1910)]


 *set or change an object's typeclass*

 *Usage:*
  typeclass[/switch] <object> [= typeclass.path]
  typeclass/prototype <object> = prototype_key

  typeclass/list/show [typeclass.path]
  swap - this is a shorthand for using /force/reset flags.
  update - this is a shorthand for using the /force/reload flag.

 *Switch:*
  show, examine - display the current typeclass of object (default) or, if
  given a typeclass path, show the docstring of that typeclass.
  update - *only* re-run at_object_creation on this object
  meaning locks or other properties set later may remain.
  reset - clean out *all* the attributes and properties on the
  object - basically making this a new clean object.
  force - change to the typeclass also if the object
  already has a typeclass of the same name.
  list - show available typeclasses. Only typeclasses in modules actually
  imported or used from somewhere in the code will show up here
  (those typeclasses are still available if you know the path)
  prototype - clean and overwrite the object with the specified
  prototype key - effectively making a whole new object.

#### Example:
  type button = examples.red_button.RedButton
  type/prototype button=a red button

 *If the typeclass_path is not given, the current object's typeclass is*
 *assumed.*

 *View or set an object's typeclass. If setting, the creation hooks of the*
 *new typeclass will be run on the object. If you have clashing properties on*
 *the old class, use /reset. By default you are protected from changing to a*
 *typeclass of the same name as the one you already have - use /force to*
 *override this protection.*

 *The given typeclass must be identified by its location using python*
 *dot-notation pointing to the correct module and class. If no typeclass is*
 *given (or a wrong typeclass is given). Errors in the path or new typeclass*
 *will lead to the old typeclass being kept. The location of the typeclass*
 *module is searched from the default typeclass directory, as defined in the*
 *server settings.*



### CmdTypeclass.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdUnLink
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1198)]


 *remove exit-connections between rooms*

 *Usage:*
  unlink <Object>

 *Unlinks an object, for example an exit, disconnecting*
 *it from whatever it was connected to.*



### CmdUnLink.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdWipe
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2151)]


 *clear all attributes from an object*

 *Usage:*
  wipe <object>[/<attr>[/<attr>...]]

#### Example:
  wipe box
  wipe box/colour

 *Wipes all of an object's attributes, or optionally only those*
 *matching the given attribute-wildcard search string.*



### CmdWipe.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## ObjManipCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L70)]


 *This is a parent class for some of the defining objmanip commands*
 *since they tend to have some more variables to define new objects.*

 *Each object definition can have several components. First is*
 *always a name, followed by an optional alias list and finally an*
 *some optional data, such as a typeclass or a location. A comma ','*
 *separates different objects. Like this:*

  name1;alias;alias;alias:option, name2;alias;alias ...

 *Spaces between all components are stripped.*

 *A second situation is attribute manipulation. Such commands*
 *are simpler and offer combinations*

  objname/attr/attr/attr, objname/attr, ...



### ObjManipCommand.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*









