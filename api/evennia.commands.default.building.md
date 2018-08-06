
**Source:** [evennia/commands/default/building.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L0) | **[^up](evennia.commands.default)**

-------------------

Building and world design commands

-------------------

**Module global variables**

- **CHAR_TYPECLASS**
- **EXIT_TYPECLASS**
- **ROOM_TYPECLASS**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Sequence
  - newrange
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
- Exception
  - [LockException](evennia.locks.lockhandler#lockexception)
- newobject
  - [EvEditor](evennia.utils.eveditor#eveditor)
  - [EvMore](evennia.utils.evmore#evmore)

-------------------

*No functions found.*

-------------------

## CmdCopy
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L201)]


 > copy an object and its properties

 > Usage:
  @copy[/reset] <original obj> [= <new_name>][;alias;alias..]
  [:<new_location>] [,<new_name2> ...]

 > switch:
  reset - make a 'clean' copy off the object, thus
  removing any changes that might have been made to the original
  since it was first created.

 > Create one or more copies of an object. If you don't supply any targets,
 > one exact copy of the original object will be created with the name *_copy.



### CmdCopy.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdCopy.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L223)]

```python
func(self)
```


 > Uses ObjManipCommand.parse()

### CmdCopy.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L65)]

```python
parse(self)
```


 > We need to expand the default parsing to get all
 > the cases, see the module doc.



-------------------

## CmdCpAttr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L278)]


 > copy attributes between objects

 > Usage:
  @cpattr[/switch] <obj>/<attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
  @cpattr[/switch] <obj>/<attr> = <obj1> [,<obj2>,<obj3>,...]
  @cpattr[/switch] <attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
  @cpattr[/switch] <attr> = <obj1>[,<obj2>,<obj3>,...]

 > Switches:
  move - delete the attribute from the source object after copying.

#### Example:
  @cpattr coolness = Anna/chillout, Anna/nicety, Tom/nicety
  ->
  copies the coolness attribute (defined on yourself), to attributes
  on Anna and Tom.

 > Copy the attribute one object to one or more attributes on another object.
 > If you don't supply a source object, yourself is used.



### CmdCpAttr.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdCpAttr.check_from_attr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L305)]

```python
check_from_attr(self, obj, attr, clear=False)
```


 > Hook for overriding on subclassed commands. Checks to make sure a
 > caller can copy the attr from the object in question. If not, return a
 > false value and the command will abort. An error message should be
 > provided by this function.

 > If clear is True, user is attempting to move the attribute.

### CmdCpAttr.check_has_attr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L325)]

```python
check_has_attr(self, obj, attr)
```


 > Hook for overriding on subclassed commands. Do any preprocessing
 > required and verify an object has an attribute.

### CmdCpAttr.check_to_attr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L316)]

```python
check_to_attr(self, obj, attr)
```


 > Hook for overriding on subclassed commands. Checks to make sure a
 > caller can write to the specified attribute on the specified object.
 > If not, return a false value and the attribute will be skipped. An
 > error message should be provided by this function.

### CmdCpAttr.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L343)]

```python
func(self)
```


 > Do the copying.

### CmdCpAttr.get_attr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L336)]

```python
get_attr(self, obj, attr)
```


 > Hook for overriding on subclassed commands. Do any preprocessing
 > required and get the attribute from the object.

### CmdCpAttr.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L65)]

```python
parse(self)
```


 > We need to expand the default parsing to get all
 > the cases, see the module doc.



-------------------

## CmdCreate
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L467)]


 > create new objects

 > Usage:
  @create[/drop] <objname>[;alias;alias...][:typeclass], <objname>...

 > switch:
  drop - automatically drop the new object into your current
  location (this is not echoed). This also sets the new
  object's home to the current location rather than to you.

 > Creates one or more new objects. If typeclass is given, the object
 > is created as a child of this typeclass. The typeclass script is
 > assumed to be located under types/ and any further
 > directory structure is given in Python notation. So if you have a
 > correct typeclass 'RedButton' defined in
 > types/examples/red_button.py, you could create a new
 > object of this type like this:

  @create/drop button;red : examples.red_button.RedButton



### CmdCreate.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdCreate.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L500)]

```python
func(self)
```


 > Creates the object.

### CmdCreate.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L65)]

```python
parse(self)
```


 > We need to expand the default parsing to get all
 > the cases, see the module doc.



-------------------

## CmdDesc
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L563)]


 > describe an object or the current room.

 > Usage:
  @desc [<obj> =] <description>

 > Switches:
  edit - Open up a line editor for more advanced editing.

 > Sets the "desc" attribute on an object. If an object is not given,
 > describe the current room.



### CmdDesc.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdDesc.edit_handler
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L582)]

```python
edit_handler(self)
```




### CmdDesc.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L603)]

```python
func(self)
```


 > Define command



-------------------

## CmdDestroy
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L633)]


 > permanently delete objects

 > Usage:
  @destroy[/switches] [obj, obj2, obj3, [dbref-dbref], ...]

 > Switches:
  override - The @destroy command will usually avoid accidentally
  destroying account objects. This switch overrides this safety.
  force - destroy without confirmation.
#### Examples:
  @destroy house, roof, door, 44-78
  @destroy 5-10, flower, 45
  @destroy/force north

 > Destroys one or many objects. If dbrefs are used, a range to delete can be
 > given, e.g. 4-10. Also the end points will be deleted. This command
 > displays a confirmation before destroying, to make sure of your choice.
 > You can specify the /force switch to bypass this confirmation.



### CmdDestroy.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdDestroy.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L664)]

```python
func(self)
```


 > Implements the command.



-------------------

## CmdDig
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L757)]


 > build new rooms and connect them to the current location

 > Usage:
  @dig[/switches] <roomname>[;alias;alias...][:typeclass]
  [= <exit_to_there>[;alias][:typeclass]]
  [, <exit_to_here>[;alias][:typeclass]]

 > Switches:
  tel or teleport - move yourself to the new room

#### Examples:
  @dig kitchen = north;n, south;s
  @dig house:myrooms.MyHouseTypeclass
  @dig sheer cliff;cliff;sheer = climb up, climb down

 > This command is a convenient way to build rooms quickly; it creates the
 > new room and you can optionally set up exits back and forth between your
 > current room and the new one. You can add as many aliases as you
 > like to the name of the room and the exits in question; an example
 > would be 'north;no;n'.



### CmdDig.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdDig.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L791)]

```python
func(self)
```


 > Do the digging. Inherits variables from ObjManipCommand.parse()

### CmdDig.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L65)]

```python
parse(self)
```


 > We need to expand the default parsing to get all
 > the cases, see the module doc.



-------------------

## CmdExamine
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2041)]


 > get detailed information about an object

 > Usage:
  examine [<object>[/attrname]]
  examine [*<account>[/attrname]]

 > Switch:
  account - examine an Account (same as adding *)
  object - examine an Object (useful when OOC)

 > The examine command shows detailed game info about an
 > object and optionally a specific attribute on it.
 > If object is not specified, the current location is examined.

 > Append a * before the search string to examine an account.



### CmdExamine.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdExamine.format_attributes
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2082)]

```python
format_attributes(self, obj, attrname=None, crop=True)
```


 > Helper function that returns info about attributes and/or
 > non-persistent data stored on object

### CmdExamine.format_output
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2111)]

```python
format_output(self, obj, avail_cmdset)
```


 > Helper function that creates a nice report about an object.

 > returns a string.

### CmdExamine.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2243)]

```python
func(self)
```


 > Process command

### CmdExamine.list_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2068)]

```python
list_attribute(self, crop, attr, value)
```


 > Formats a single attribute line.

### CmdExamine.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L65)]

```python
parse(self)
```


 > We need to expand the default parsing to get all
 > the cases, see the module doc.



-------------------

## CmdFind
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2315)]


 > search the database for objects

 > Usage:
  @find[/switches] <name or dbref or *account> [= dbrefmin[-dbrefmax]]
  @locate - this is a shorthand for using the /loc switch.

 > Switches:
  room       - only look for rooms (location=None)
  exit       - only look for exits (destination!=None)
  char       - only look for characters (BASE_CHARACTER_TYPECLASS)
  exact      - only exact matches are returned.
  loc        - display object location if exists and match has one result
  startswith - search for names starting with the string, rather than containing

 > Searches the database for an object of a particular name or exact #dbref.
 > Use *accountname to search for an account. The switches allows for
 > limiting object matches to certain game entities. Dbrefmin and dbrefmax
 > limits matches to within the given dbrefs range, or above/below if only
 > one is given.



### CmdFind.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdFind.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2344)]

```python
func(self)
```


 > Search functionality



-------------------

## CmdLink
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L991)]


 > link existing rooms together with exits

 > Usage:
  @link[/switches] <object> = <target>
  @link[/switches] <object> =
  @link[/switches] <object>

 > Switch:
  twoway - connect two exits. For this to work, BOTH <object>
  and <target> must be exit objects.

 > If <object> is an exit, set its destination to <target>. Two-way operation
 > instead sets the destination to the *locations* of the respective given
 > arguments.
 > The second form (a lone =) sets the destination to None (same as
 > the @unlink command) and the third form (without =) just shows the
 > currently set destination.



### CmdLink.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdLink.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1016)]

```python
func(self)
```


 > Perform the link



-------------------

## CmdListCmdSets
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1166)]


 > list command sets defined on an object

 > Usage:
  @cmdsets <obj>

 > This displays all cmdsets assigned
 > to a user. Defaults to yourself.



### CmdListCmdSets.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdListCmdSets.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1181)]

```python
func(self)
```


 > list the cmdsets



-------------------

## CmdLock
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1913)]


 > assign a lock definition to an object

 > Usage:
  @lock <object or *account>[ = <lockstring>]
  or
  @lock[/switch] <object or *account>/<access_type>

 > Switch:
  del - delete given access type
  view - view lock associated with given access type (default)

 > If no lockstring is given, shows all locks on
 > object.

 > Lockstring is of the form
 - **access_type**: [NOT] func1(args)[ AND|OR][ NOT] func2(args) ...]
 > Where func1, func2 ... valid lockfuncs with or without arguments.
 > Separator expressions need not be capitalized.

 > For example:
'get: id(25) or perm(Admin)'
 > The 'get' lock access_type is checked e.g. by the 'get' command.
 > An object locked with this example lock will only be possible to pick up
 > by Admins or by an object with id=25.

 > You can add several access_types after one another by separating
 > them by ';', i.e:
'get:id(25); delete:perm(Builder)'



### CmdLock.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdLock.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1949)]

```python
func(self)
```


 > Sets up the command

### CmdLock.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L65)]

```python
parse(self)
```


 > We need to expand the default parsing to get all
 > the cases, see the module doc.



-------------------

## CmdMvAttr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L426)]


 > move attributes between objects

 > Usage:
  @mvattr[/switch] <obj>/<attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
  @mvattr[/switch] <obj>/<attr> = <obj1> [,<obj2>,<obj3>,...]
  @mvattr[/switch] <attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
  @mvattr[/switch] <attr> = <obj1>[,<obj2>,<obj3>,...]

 > Switches:
  copy - Don't delete the original after moving.

 > Move an attribute from one object to one or more attributes on another
 > object. If you don't supply a source object, yourself is used.



### CmdMvAttr.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdMvAttr.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L447)]

```python
func(self)
```


 > Do the moving

### CmdMvAttr.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L65)]

```python
parse(self)
```


 > We need to expand the default parsing to get all
 > the cases, see the module doc.



-------------------

## CmdName
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1195)]


 > change the name and/or aliases of an object

 > Usage:
  @name <obj> = <newname>;alias1;alias2

 > Rename an object to something new. Use *obj to
 > rename an account.



### CmdName.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdName.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1212)]

```python
func(self)
```


 > change the name

### CmdName.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L65)]

```python
parse(self)
```


 > We need to expand the default parsing to get all
 > the cases, see the module doc.



-------------------

## CmdOpen
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1270)]


 > open a new exit from the current room

 > Usage:
  @open <new exit>[;alias;alias..][:typeclass] [,<return exit>[;alias;..][:typeclass]]] = <destination>

 > Handles the creation of exits. If a destination is given, the exit
 > will point there. The <return exit> argument sets up an exit at the
 > destination leading back to the current room. Destination name
 > can be given both as a #dbref and a name, if that name is globally
 > unique.



### CmdOpen.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdOpen.create_exit
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1289)]

```python
create_exit(self, exit_name, location, destination, exit_aliases=None, \
    typeclass=None)
```


 > Helper function to avoid code duplication.
 > At this point we know destination is a valid location

### CmdOpen.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1350)]

```python
func(self)
```


 > This is where the processing starts.
 > Uses the ObjManipCommand.parser() for pre-processing
 > as well as the self.create_exit() method.

### CmdOpen.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L65)]

```python
parse(self)
```


 > We need to expand the default parsing to get all
 > the cases, see the module doc.



-------------------

## CmdScript
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2572)]


 > attach a script to an object

 > Usage:
  @script[/switch] <obj> [= script_path or <scriptkey>]

 > Switches:
  start - start all non-running scripts on object, or a given script only
  stop - stop all scripts on objects, or a given script only

 > If no script path/key is given, lists all scripts active on the given
 > object.
 > Script path can be given from the base location for scripts as given in
 > settings. If adding a new script, it will be started automatically
 > (no /start switch is needed). Using the /start or /stop switches on an
 > object without specifying a script key/path will start/stop ALL scripts on
 > the object.



### CmdScript.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdScript.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2598)]

```python
func(self)
```


 > Do stuff



-------------------

## CmdSetAttribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1474)]


 > set attribute on an object or account

 > Usage:
  @set <obj>/<attr> = <value>
  @set <obj>/<attr> =
  @set <obj>/<attr>
  @set *<account>/attr = <value>

 > Switch:
 - **edit**:  Open the line editor (string values only)
 - **script**:  If we're trying to set an attribute on a script
 - **channel**:  If we're trying to set an attribute on a channel
 - **account**:  If we're trying to set an attribute on an account
 - **room**:  Setting an attribute on a room (global search)
 - **exit**:  Setting an attribute on an exit (global search)
 - **char**:  Setting an attribute on a character (global search)
 - **character**:  Alias for char, as above.

 > Sets attributes on objects. The second form clears
 > a previously set attribute while the last form
 > inspects the current value of the attribute
 > (if any).

 > The most common data to save with this command are strings and
 > numbers. You can however also set Python primitives such as lists,
 > dictionaries and tuples on objects (this might be important for
 > the functionality of certain custom objects).  This is indicated
 > by you starting your value with one of |c'|n, |c"|n, |c(|n, |c[|n
 > or |c{ |n.
 > Note that you should leave a space after starting a dictionary ('{ ')
 > so as to not confuse the dictionary start with a colour code like \{g.
 > Remember that if you use Python primitives like this, you must
 > write proper Python syntax too - notably you must include quotes
 > around your strings or you will get an error.



### CmdSetAttribute.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdSetAttribute.check_attr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1529)]

```python
check_attr(self, obj, attr_name)
```


 > This may be overridden by subclasses in case restrictions need to be
 > placed on what attributes can be set by who beyond the normal lock.

 > This functions is expected to display its own error message. It is
 > run once for every attribute that is checked, blocking only those
 > attributes which are not permitted and letting the others through.

### CmdSetAttribute.check_obj
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1517)]

```python
check_obj(self, obj)
```


 > This may be overridden by subclasses in case restrictions need to be
 > placed on whether certain objects can have attributes set by certain
 > accounts.

 > This function is expected to display its own error message.

 > Returning False will abort the command.

### CmdSetAttribute.edit_handler
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1574)]

```python
edit_handler(self, obj, attr)
```


 > Activate the line editor

### CmdSetAttribute.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1625)]

```python
func(self)
```


 > Implement the set attribute - a limited form of @py.

### CmdSetAttribute.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L65)]

```python
parse(self)
```


 > We need to expand the default parsing to get all
 > the cases, see the module doc.

### CmdSetAttribute.rm_attr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1550)]

```python
rm_attr(self, obj, attr)
```


 > Remove an attribute from the object, and report back.

### CmdSetAttribute.search_for_obj
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1593)]

```python
search_for_obj(self, objname)
```


 > Searches for an object matching objname. The object may be of different typeclasses.
#### Args:
 - **objname**:  Name of the object we're looking for

#### Returns:
A typeclassed object, or None if nothing is found.

### CmdSetAttribute.set_attr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1561)]

```python
set_attr(self, obj, attr, value)
```




### CmdSetAttribute.view_attr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1540)]

```python
view_attr(self, obj, attr)
```


 > Look up the value of an attribute and return a string displaying it.



-------------------

## CmdSetHome
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1114)]


 > set an object's home location

 > Usage:
  @sethome <obj> [= <home_location>]

 > The "home" location is a "safety" location for objects; they
 > will be moved there if their current location ceases to exist. All
 > objects should always have a home location for this reason.
 > It is also a convenient target of the "home" command.

 > If no location is given, just view the object's home location.



### CmdSetHome.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdSetHome.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1133)]

```python
func(self)
```


 > implement the command



-------------------

## CmdSetObjAlias
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L99)]


 > adding permanent aliases for object

 > Usage:
  @alias <obj> [= [alias[,alias,alias,...]]]
  @alias <obj> =
  @alias/category <obj> = [alias[,alias,...]:<category>

 > Switches:
  category - requires ending input with :category, to store the
  given aliases with the given category.

 > Assigns aliases to an object so it can be referenced by more
 > than one name. Assign empty to remove all aliases from object. If
 > assigning a category, all aliases given will be using this category.

 > Observe that this is not the same thing as personal aliases
 > created with the 'nick' command! Aliases set with @alias are
 > changing the object in question, making those aliases usable
 > by everyone.



### CmdSetObjAlias.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdSetObjAlias.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L128)]

```python
func(self)
```


 > Set the aliases.



-------------------

## CmdSpawn
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2793)]


 > spawn objects from prototype

 > Usage:
  @spawn[/noloc] <prototype_key>
  @spawn[/noloc] <prototype_dict>

  @spawn/search [prototype_keykey][;tag[,tag]]
  @spawn/list [tag, tag, ...]
  @spawn/show [<prototype_key>]
  @spawn/update <prototype_key>

  @spawn/save <prototype_dict>
  @spawn/edit [<prototype_key>]
  @olc     - equivalent to @spawn/edit

 > Switches:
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
  @spawn GOBLIN
  @spawn {"key":"goblin", "typeclass":"monster.Monster", "location":"#2"}
  @spawn/save {"key": "grunt", prototype: "goblin"};;mobs;edit:all()

 > Dictionary keys:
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

 > The available prototypes are defined globally in modules set in
 > settings.PROTOTYPE_MODULES. If @spawn is used without arguments it
 > displays a list of available prototypes.



### CmdSpawn.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdSpawn.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2863)]

```python
func(self)
```


 > Implements the spawner



-------------------

## CmdTag
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2670)]


 > handles the tags of an object

 > Usage:
  @tag[/del] <obj> [= <tag>[:<category>]]
  @tag/search <tag>[:<category]

 > Switches:
  search - return all objects with a given Tag
  del - remove the given tag. If no tag is specified,
  clear all tags on object.

 > Manipulates and lists tags on objects. Tags allow for quick
 > grouping of and searching for objects.  If only <obj> is given,
 > list all tags on the object.  If /search is used, list objects
 > with the given tag.
 > The category can be used for grouping tags themselves, but it
 > should be used with restrain - tags on their own are usually
 > enough to for most grouping schemes.



### CmdTag.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdTag.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2699)]

```python
func(self)
```


 > Implement the @tag functionality



-------------------

## CmdTeleport
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2456)]


 > teleport object to another location

 > Usage:
  @tel/switch [<object> to||=] <target location>

#### Examples:
  @tel Limbo
  @tel/quiet box = Limbo
  @tel/tonone box

 > Switches:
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

 > Teleports an object somewhere. If no object is given, you yourself
 > is teleported to the target location.



### CmdTeleport.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdTeleport.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2490)]

```python
func(self)
```


 > Performs the teleport



-------------------

## CmdTunnel
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L895)]


 > create new rooms in cardinal directions only

 > Usage:
  @tunnel[/switch] <direction>[:typeclass] [= <roomname>[;alias;alias;...][:typeclass]]

 > Switches:
  oneway - do not create an exit back to the current location
  tel - teleport to the newly created room

#### Example:
  @tunnel n
  @tunnel n = house;mike's place;green building

 > This is a simple way to build using pre-defined directions:
|wn,ne,e,se,s,sw,w,nw|n (north, northeast etc)
|wu,d|n (up and down)
|wi,o|n (in and out)
 > The full names (north, in, southwest, etc) will always be put as
 > main name for the exit, using the abbreviation as an alias (so an
 > exit will always be able to be used with both "north" as well as
 > "n" for example). Opposite directions will automatically be
 > created back from the new room unless the /oneway switch is given.
 > For more flexibility and power in creating rooms, use @dig.



### CmdTunnel.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdTunnel.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L942)]

```python
func(self)
```


 > Implements the tunnel command



-------------------

## CmdTypeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1693)]


 > set or change an object's typeclass

 > Usage:
  @typeclass[/switch] <object> [= typeclass.path]
  @type                     ''
  @parent                   ''
  @typeclass/list/show [typeclass.path]
  @swap - this is a shorthand for using /force/reset flags.
  @update - this is a shorthand for using the /force/reload flag.

 > Switch:
  show, examine - display the current typeclass of object (default) or, if
  given a typeclass path, show the docstring of that typeclass.
  update - *only* re-run at_object_creation on this object
  meaning locks or other properties set later may remain.
  reset - clean out *all* the attributes and properties on the
  object - basically making this a new clean object.
  force - change to the typeclass also if the object
  already has a typeclass of the same name.
  list - show available typeclasses.


#### Example:
  @type button = examples.red_button.RedButton

 > If the typeclass_path is not given, the current object's
 > typeclass is assumed.

 > View or set an object's typeclass. If setting, the creation hooks
 > of the new typeclass will be run on the object. If you have
 > clashing properties on the old class, use /reset. By default you
 > are protected from changing to a typeclass of the same name as the
 > one you already have - use /force to override this protection.

 > The given typeclass must be identified by its location using
 > python dot-notation pointing to the correct module and class. If
 > no typeclass is given (or a wrong typeclass is given). Errors in
 > the path or new typeclass will lead to the old typeclass being
 > kept. The location of the typeclass module is searched from the
 > default typeclass directory, as defined in the server settings.



### CmdTypeclass.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdTypeclass.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1744)]

```python
func(self)
```


 > Implements command



-------------------

## CmdUnLink
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1079)]


 > remove exit-connections between rooms

 > Usage:
  @unlink <Object>

 > Unlinks an object, for example an exit, disconnecting
 > it from whatever it was connected to.



### CmdUnLink.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdUnLink.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1095)]

```python
func(self)
```


 > All we need to do here is to set the right command
 > and call func in CmdLink



-------------------

## CmdWipe
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1862)]


 > clear all attributes from an object

 > Usage:
  @wipe <object>[/<attr>[/<attr>...]]

#### Example:
  @wipe box
  @wipe box/colour

 > Wipes all of an object's attributes, or optionally only those
 > matching the given attribute-wildcard search string.



### CmdWipe.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdWipe.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1880)]

```python
func(self)
```


 > inp is the dict produced in ObjManipCommand.parse()

### CmdWipe.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L65)]

```python
parse(self)
```


 > We need to expand the default parsing to get all
 > the cases, see the module doc.



-------------------

## ObjManipCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L42)]


 > This is a parent class for some of the defining objmanip commands
 > since they tend to have some more variables to define new objects.

 > Each object definition can have several components. First is
 > always a name, followed by an optional alias list and finally an
 > some optional data, such as a typeclass or a location. A comma ','
 > separates different objects. Like this:

  name1;alias;alias;alias:option, name2;alias;alias ...

 > Spaces between all components are stripped.

 > A second situation is attribute manipulation. Such commands
 > are simpler and offer combinations

  objname/attr/attr/attr, objname/attr, ...



### ObjManipCommand.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### ObjManipCommand.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L65)]

```python
parse(self)
```


 > We need to expand the default parsing to get all
 > the cases, see the module doc.





