
**Source:** [evennia/commands/default/building.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L0) | **[^up](evennia.commands.default)**

-------------------

> import sys
> 
> Building and world design commands

-------------------

**Module functions**



-------------------

 **Module classes**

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

_(classes found in this module are **bold**)_

-------------------



-------------------

## CmdCopy

**Source:** [evennia/commands/default/building.py#L179](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L179)

> copy an object and its properties
> 
> Usage:
>   @copy[/reset] <original obj> [= new_name][;alias;alias..][:new_location] [,new_name2 ...]
> 
> switch:
>   reset - make a 'clean' copy off the object, thus
>   removing any changes that might have been made to the original
>   since it was first created.
> 
> Create one or more copies of an object. If you don't supply any targets,
> one exact copy of the original object will be created with the name *_copy.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdCopy.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L199](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L199)

> Uses ObjManipCommand.parse()

### CmdCopy.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/building.py#L64](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L64)

> We need to expand the default parsing to get all
> the cases, see the module doc.



-------------------

## CmdCpAttr

**Source:** [evennia/commands/default/building.py#L253](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L253)

> copy attributes between objects
> 
> Usage:
>   @cpattr[/switch] <obj>/<attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
>   @cpattr[/switch] <obj>/<attr> = <obj1> [,<obj2>,<obj3>,...]
>   @cpattr[/switch] <attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
>   @cpattr[/switch] <attr> = <obj1>[,<obj2>,<obj3>,...]
> 
> Switches:
>   move - delete the attribute from the source object after copying.
> 
> Example:
>   @cpattr coolness = Anna/chillout, Anna/nicety, Tom/nicety
>   ->
>   copies the coolness attribute (defined on yourself), to attributes
>   on Anna and Tom.
> 
> Copy the attribute one object to one or more attributes on another object.
> If you don't supply a source object, yourself is used.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdCpAttr.check_from_attr

```python
check_from_attr(self, obj, attr, clear=False)
```
**Source:** [evennia/commands/default/building.py#L279](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L279)

> Hook for overriding on subclassed commands. Checks to make sure a
> caller can copy the attr from the object in question. If not, return a
> false value and the command will abort. An error message should be
> provided by this function.
> 
> If clear is True, user is attempting to move the attribute.

### CmdCpAttr.check_has_attr

```python
check_has_attr(self, obj, attr=None)
```
**Source:** [evennia/commands/default/building.py#L299](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L299)

> Hook for overriding on subclassed commands. Do any preprocessing
> required and verify an object has an attribute.

### CmdCpAttr.check_to_attr

```python
check_to_attr(self, obj, attr=None)
```
**Source:** [evennia/commands/default/building.py#L290](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L290)

> Hook for overriding on subclassed commands. Checks to make sure a
> caller can write to the specified attribute on the specified object.
> If not, return a false value and the attribute will be skipped. An
> error message should be provided by this function.

### CmdCpAttr.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L318](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L318)

> Do the copying.

### CmdCpAttr.get_attr

```python
get_attr(self, obj, attr=None)
```
**Source:** [evennia/commands/default/building.py#L311](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L311)

> Hook for overriding on subclassed commands. Do any preprocessing
> required and get the attribute from the object.

### CmdCpAttr.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/building.py#L64](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L64)

> We need to expand the default parsing to get all
> the cases, see the module doc.



-------------------

## CmdCreate

**Source:** [evennia/commands/default/building.py#L441](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L441)

> create new objects
> 
> Usage:
>   @create[/drop] objname[;alias;alias...][:typeclass], objname...
> 
> switch:
>   drop - automatically drop the new object into your current
>   location (this is not echoed). This also sets the new
>   object's home to the current location rather than to you.
> 
> Creates one or more new objects. If typeclass is given, the object
> is created as a child of this typeclass. The typeclass script is
> assumed to be located under types/ and any further
> directory structure is given in Python notation. So if you have a
> correct typeclass 'RedButton' defined in
> types/examples/red_button.py, you could create a new
> object of this type like this:
> 
>   @create/drop button;red : examples.red_button.RedButton

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdCreate.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L469](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L469)

> Creates the object.

### CmdCreate.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/building.py#L64](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L64)

> We need to expand the default parsing to get all
> the cases, see the module doc.



-------------------

## CmdDesc

**Source:** [evennia/commands/default/building.py#L513](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L513)

> describe an object
> 
> Usage:
>   @desc [<obj> =] >description>
> 
> Setts the "desc" attribute on an
> object. If an object is not given,
> describe the current room.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdDesc.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L529](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L529)

> Define command



-------------------

## CmdDestroy

**Source:** [evennia/commands/default/building.py#L551](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L551)

> permanently delete objects
> 
> Usage:
>   @destroy[/switches] [obj, obj2, obj3, [dbref-dbref], ...]
> 
> switches:
>   override - The @destroy command will usually avoid accidentally
>   destroying player objects. This switch overrides this safety.
> #### examples:
>   @destroy house, roof, door, 44-78
>   @destroy 5-10, flower, 45
> 
> Destroys one or many objects. If dbrefs are used, a range to delete can be
> given, e.g. 4-10. Also the end points will be deleted.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdDestroy.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L574](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L574)

> Implements the command.



-------------------

## CmdDig

**Source:** [evennia/commands/default/building.py#L632](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L632)

> build new rooms and connect them to the current location
> 
> Usage:
>   @dig[/switches] roomname[;alias;alias...][:typeclass]
>   [= exit_to_there[;alias][:typeclass]]
>   [, exit_to_here[;alias][:typeclass]]
> 
> Switches:
>   tel or teleport - move yourself to the new room
> 
> #### Examples:
>   @dig kitchen = north;n, south;s
>   @dig house:myrooms.MyHouseTypeclass
>   @dig sheer cliff;cliff;sheer = climb up, climb down
> 
> This command is a convenient way to build rooms quickly; it creates the
> new room and you can optionally set up exits back and forth between your
> current room and the new one. You can add as many aliases as you
> like to the name of the room and the exits in question; an example
> would be 'north;no;n'.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdDig.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L659](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L659)

> Do the digging. Inherits variables from ObjManipCommand.parse()

### CmdDig.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/building.py#L64](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L64)

> We need to expand the default parsing to get all
> the cases, see the module doc.



-------------------

## CmdExamine

**Source:** [evennia/commands/default/building.py#L1687](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1687)

> get detailed information about an object
> 
> Usage:
>   examine [<object>[/attrname]]
>   examine [*<player>[/attrname]]
> 
> Switch:
>   player - examine a Player (same as adding *)
> 
> The examine command shows detailed game info about an
> object and optionally a specific attribute on it.
> If object is not specified, the current location is examined.
> 
> Append a * before the search string to examine a player.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdExamine.format_attributes

```python
format_attributes(self, obj, attrname=None, crop=True)
```
**Source:** [evennia/commands/default/building.py#L1727](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1727)

> Helper function that returns info about attributes and/or
> non-persistent data stored on object

### CmdExamine.format_output

```python
format_output(self, obj, avail_cmdset=None)
```
**Source:** [evennia/commands/default/building.py#L1756](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1756)

> Helper function that creates a nice report about an object.
> 
> returns a string.

### CmdExamine.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L1881](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1881)

> Process command

### CmdExamine.list_attribute

```python
list_attribute(self, crop, attr, value=None)
```
**Source:** [evennia/commands/default/building.py#L1713](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1713)

> Formats a single attribute line.

### CmdExamine.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/building.py#L64](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L64)

> We need to expand the default parsing to get all
> the cases, see the module doc.



-------------------

## CmdFind

**Source:** [evennia/commands/default/building.py#L1951](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1951)

> search the database for objects
> 
> Usage:
>   @find[/switches] <name or dbref or *player> [= dbrefmin[-dbrefmax]]
> 
> Switches:
>   room - only look for rooms (location=None)
>   exit - only look for exits (destination!=None)
>   char - only look for characters (BASE_CHARACTER_TYPECLASS)
>   exact- only exact matches are returned.
> 
> Searches the database for an object of a particular name or exact #dbref.
> Use *playername to search for a player. The switches allows for
> limiting object matches to certain game entities. Dbrefmin and dbrefmax
> limits matches to within the given dbrefs range, or above/below if only
> one is given.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdFind.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L1976](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1976)

> Search functionality



-------------------

## CmdLink

**Source:** [evennia/commands/default/building.py#L847](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L847)

> link existing rooms together with exits
> 
> Usage:
>   @link[/switches] <object> = <target>
>   @link[/switches] <object> =
>   @link[/switches] <object>
> 
> Switch:
>   twoway - connect two exits. For this to work, BOTH <object>
>   and <target> must be exit objects.
> 
> If <object> is an exit, set its destination to <target>. Two-way operation
> instead sets the destination to the *locations* of the respective given
> arguments.
> The second form (a lone =) sets the destination to None (same as
> the @unlink command) and the third form (without =) just shows the
> currently set destination.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdLink.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L872](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L872)

> Perform the link



-------------------

## CmdListCmdSets

**Source:** [evennia/commands/default/building.py#L1021](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1021)

> list command sets defined on an object
> 
> Usage:
>   @cmdsets [obj]
> 
> This displays all cmdsets assigned
> to a user. Defaults to yourself.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdListCmdSets.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L1036](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1036)

> list the cmdsets



-------------------

## CmdLock

**Source:** [evennia/commands/default/building.py#L1599](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1599)

> assign a lock definition to an object
> 
> Usage:
>   @lock <object>[ = <lockstring>]
>   or
>   @lock[/switch] object/<access_type>
> 
> Switch:
>   del - delete given access type
>   view - view lock associated with given access type (default)
> 
> If no lockstring is given, shows all locks on
> object.
> 
> Lockstring is on the form
>   'access_type:[NOT] func1(args)[ AND|OR][ NOT] func2(args) ...]
> Where func1, func2 ... valid lockfuncs with or without arguments.
> Separator expressions need not be capitalized.
> 
> For example:
>   'get: id(25) or perm(Wizards)'
> The 'get' access_type is checked by the get command and will
> an object locked with this string will only be possible to
> pick up by Wizards or by object with id 25.
> 
> You can add several access_types after oneanother by separating
> them by ';', i.e:
>   'get:id(25);delete:perm(Builders)'

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdLock.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L1635](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1635)

> Sets up the command

### CmdLock.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/building.py#L64](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L64)

> We need to expand the default parsing to get all
> the cases, see the module doc.



-------------------

## CmdMvAttr

**Source:** [evennia/commands/default/building.py#L401](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L401)

> move attributes between objects
> 
> Usage:
>   @mvattr[/switch] <obj>/<attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
>   @mvattr[/switch] <obj>/<attr> = <obj1> [,<obj2>,<obj3>,...]
>   @mvattr[/switch] <attr> = <obj1>/<attr1> [,<obj2>/<attr2>,<obj3>/<attr3>,...]
>   @mvattr[/switch] <attr> = <obj1>[,<obj2>,<obj3>,...]
> 
> Switches:
>   copy - Don't delete the original after moving.
> 
> Move an attribute from one object to one or more attributes on another
> object. If you don't supply a source object, yourself is used.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdMvAttr.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L421](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L421)

> Do the moving

### CmdMvAttr.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/building.py#L64](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L64)

> We need to expand the default parsing to get all
> the cases, see the module doc.



-------------------

## CmdName

**Source:** [evennia/commands/default/building.py#L1050](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1050)

> change the name and/or aliases of an object
> 
> Usage:
>   @name obj = name;alias1;alias2
> 
> Rename an object to something new.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdName.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L1066](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1066)

> change the name

### CmdName.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/building.py#L64](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L64)

> We need to expand the default parsing to get all
> the cases, see the module doc.



-------------------

## CmdOpen

**Source:** [evennia/commands/default/building.py#L1102](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1102)

> open a new exit from the current room
> 
> Usage:
>   @open <new exit>[;alias;alias..][:typeclass] [,<return exit>[;alias;..][:typeclass]]] = <destination>
> 
> Handles the creation of exits. If a destination is given, the exit
> will point there. The <return exit> argument sets up an exit at the
> destination leading back to the current room. Destination name
> can be given both as a #dbref and a name, if that name is globally
> unique.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdOpen.create_exit

```python
create_exit(self, exit_name, location, destination, exit_aliases=None, typeclass=None)
```
**Source:** [evennia/commands/default/building.py#L1121](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1121)

> Helper function to avoid code duplication.
> At this point we know destination is a valid location

### CmdOpen.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L1180](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1180)

> This is where the processing starts.
> Uses the ObjManipCommand.parser() for pre-processing
> as well as the self.create_exit() method.

### CmdOpen.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/building.py#L64](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L64)

> We need to expand the default parsing to get all
> the cases, see the module doc.



-------------------

## CmdScript

**Source:** [evennia/commands/default/building.py#L2179](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2179)

> attach a script to an object
> 
> Usage:
>   @script[/switch] <obj> [= <script.path or scriptkey>]
> 
> Switches:
>   start - start all non-running scripts on object, or a given script only
>   stop - stop all scripts on objects, or a given script only
> 
> If no script path/key is given, lists all scripts active on the given
> object.
> Script path can be given from the base location for scripts as given in
> settings. If adding a new script, it will be started automatically
> (no /start switch is needed). Using the /start or /stop switches on an
> object without specifying a script key/path will start/stop ALL scripts on
> the object.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdScript.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L2204](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2204)

> Do stuff



-------------------

## CmdSetAttribute

**Source:** [evennia/commands/default/building.py#L1301](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1301)

> set attribute on an object or player
> 
> Usage:
>   @set <obj>/<attr> = <value>
>   @set <obj>/<attr> =
>   @set <obj>/<attr>
>   @set *<player>/attr = <value>
> 
> Sets attributes on objects. The second form clears
> a previously set attribute while the last form
> inspects the current value of the attribute
> (if any).
> 
> The most common data to save with this command are strings and
> numbers. You can however also set Python primities such as lists,
> dictionaries and tuples on objects (this might be important for
> the functionality of certain custom objects).  This is indicated
> by you starting your value with one of {c'{n, {c"{n, {c({n, {c[{n
> or {c{ {n.
> Note that you should leave a space after starting a dictionary ('{ ')
> so as to not confuse the dictionary start with a colour code like \{g.
> Remember that if you use Python primitives like this, you must
> write proper Python syntax too - notably you must include quotes
> around your strings or you will get an error.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdSetAttribute.check_attr

```python
check_attr(self, obj, attr_name=None)
```
**Source:** [evennia/commands/default/building.py#L1346](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1346)

> This may be overridden by subclasses in case restrictions need to be
> placed on what attributes can be set by who beyond the normal lock.
> 
> This functions is expected to display its own error message. It is
> run once for every attribute that is checked, blocking only those
> attributes which are not permitted and letting the others through.

### CmdSetAttribute.check_obj

```python
check_obj(self, obj=None)
```
**Source:** [evennia/commands/default/building.py#L1334](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1334)

> This may be overridden by subclasses in case restrictions need to be
> placed on whether certain objects can have attributes set by certain
> players.
> 
> This function is expected to display its own error message.
> 
> Returning False will abort the command.

### CmdSetAttribute.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L1390](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1390)

> Implement the set attribute - a limited form of @py.

### CmdSetAttribute.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/building.py#L64](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L64)

> We need to expand the default parsing to get all
> the cases, see the module doc.

### CmdSetAttribute.rm_attr

```python
rm_attr(self, obj, attr=None)
```
**Source:** [evennia/commands/default/building.py#L1367](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1367)

> Remove an attribute from the object, and report back.

### CmdSetAttribute.set_attr

```python
set_attr(self, obj, attr, value=None)
```
**Source:** [evennia/commands/default/building.py#L1378](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1378)

> 

### CmdSetAttribute.view_attr

```python
view_attr(self, obj, attr=None)
```
**Source:** [evennia/commands/default/building.py#L1357](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1357)

> Look up the value of an attribute and return a string displaying it.



-------------------

## CmdSetHome

**Source:** [evennia/commands/default/building.py#L969](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L969)

> set an object's home location
> 
> Usage:
>   @home <obj> [= home_location]
> 
> The "home" location is a "safety" location for objects; they
> will be moved there if their current location ceases to exist. All
> objects should always have a home location for this reason.
> It is also a convenient target of the "home" command.
> 
> If no location is given, just view the object's home location.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdSetHome.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L989](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L989)

> implement the command



-------------------

## CmdSetObjAlias

**Source:** [evennia/commands/default/building.py#L98](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L98)

> adding permanent aliases for object
> 
> Usage:
>   @alias <obj> [= [alias[,alias,alias,...]]]
>   @alias <obj> =
> 
> Assigns aliases to an object so it can be referenced by more
> than one name. Assign empty to remove all aliases from object.
> 
> Observe that this is not the same thing as personal aliases
> created with the 'nick' command! Aliases set with @alias are
> changing the object in question, making those aliases usable
> by everyone.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdSetObjAlias.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L120](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L120)

> Set the aliases.



-------------------

## CmdSpawn

**Source:** [evennia/commands/default/building.py#L2385](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2385)

> spawn objects from prototype
> 
> Usage:
>   @spawn
>   @spawn[/switch] prototype_name
>   @spawn[/switch] {prototype dictionary}
> 
> Switch:
>   noloc - allow location to be None if not specified explicitly. Otherwise,
>   location will default to caller's current location.
> 
> Example:
>   @spawn GOBLIN
>   @spawn {"key":"goblin", "typeclass":"monster.Monster", "location":"#2"}
> 
> Dictionary keys:
>   {wprototype  {n - name of parent prototype to use. Can be a list for
>   multiple inheritance (inherits left to right)
>   {wkey        {n - string, the main object identifier
>   {wtypeclass  {n - string, if not set, will use settings.BASE_OBJECT_TYPECLASS
>   {wlocation   {n - this should be a valid object or #dbref
>   {whome       {n - valid object or #dbref
>   {wdestination{n - only valid for exits (object or dbref)
>   {wpermissions{n - string or list of permission strings
>   {wlocks      {n - a lock-string
>   {waliases    {n - string or list of strings
>   {wndb_{n<name>  - value of a nattribute (ndb_ is stripped)
>   any other keywords are interpreted as Attributes and their values.
> 
> The available prototypes are defined globally in modules set in
> settings.PROTOTYPE_MODULES. If @spawn is used without arguments it
> displays a list of available prototypes.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdSpawn.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L2426](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2426)

> Implements the spawner



-------------------

## CmdTag

**Source:** [evennia/commands/default/building.py#L2271](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2271)

> handles the tags of an object
> 
> Usage:
>   @tag[/del] <obj> [= <tag>[:<category>]]
>   @tag/search <tag>
> 
> Switches:
>   search - return all objects
>   del - remove the given tag. If no tag is specified,
>   clear all tags on object.
> 
> Manipulates and lists tags on objects. Tags allow for quick
> grouping of and searching for objects.  If only <obj> is given,
> list all tags on the object.  If /search is used, list objects
> with the given tag.
> The category can be used for grouping tags themselves, but it
> should be used with restrain - tags on their own are usually
> enough to for most grouping schemes.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdTag.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L2297](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2297)

> Implement the @tag functionality



-------------------

## CmdTeleport

**Source:** [evennia/commands/default/building.py#L2078](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2078)

> teleport object to another location
> 
> Usage:
>   @tel/switch [<object> =] <target location>
> 
> #### Examples:
>   @tel Limbo
>   @tel/quiet box Limbo
>   @tel/tonone box
> 
> Switches:
>   quiet  - don't echo leave/arrive messages to the source/target
>   locations for the move.
>   intoexit - if target is an exit, teleport INTO
>   the exit object instead of to its destination
>   tonone - if set, teleport the object to a None-location. If this
>   switch is set, <target location> is ignored.
>   Note that the only way to retrieve
>   an object from a None location is by direct #dbref
>   reference.
> 
> Teleports an object somewhere. If no object is given, you yourself
> is teleported to the target location.     

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdTeleport.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L2108](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L2108)

> Performs the teleport



-------------------

## CmdTunnel

**Source:** [evennia/commands/default/building.py#L767](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L767)

> create new rooms in cardinal directions only
> 
> Usage:
>   @tunnel[/switch] <direction> [= roomname[;alias;alias;...][:typeclass]]
> 
> Switches:
>   oneway - do not create an exit back to the current location
>   tel - teleport to the newly created room
> 
> Example:
>   @tunnel n
>   @tunnel n = house;mike's place;green building
> 
> This is a simple way to build using pre-defined directions:
> {wn,ne,e,se,s,sw,w,nw{n (north, northeast etc)
> {wu,d{n (up and down)
> {wi,o{n (in and out)
> The full names (north, in, southwest, etc) will always be put as
> main name for the exit, using the abbreviation as an alias (so an
> exit will always be able to be used with both "north" as well as
> "n" for example). Opposite directions will automatically be
> created back from the new room unless the /oneway switch is given.
> For more flexibility and power in creating rooms, use @dig.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdTunnel.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L813](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L813)

> Implements the tunnel command



-------------------

## CmdTypeclass

**Source:** [evennia/commands/default/building.py#L1443](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1443)

> set or change an object's typeclass
> 
> Usage:
>   @typclass[/switch] <object> [= <typeclass.path>]
>   @type                     ''
>   @parent                   ''
>   @swap - this is a shorthand for using /force/reset flags.
> 
> Switch:
>   reset - clean out *all* the attributes on the object -
>   basically making this a new clean object.
>   force - change to the typeclass also if the object
>   already has a typeclass of the same name.
> Example:
>   @type button = examples.red_button.RedButton
> 
> View or set an object's typeclass. If setting, the creation hooks
> of the new typeclass will be run on the object. If you have
> clashing properties on the old class, use /reset. By default you
> are protected from changing to a typeclass of the same name as the
> one you already have, use /force to override this protection.
> 
> The given typeclass must be identified by its location using
> python dot-notation pointing to the correct module and class. If
> no typeclass is given (or a wrong typeclass is given). Errors in
> the path or new typeclass will lead to the old typeclass being
> kept. The location of the typeclass module is searched from the
> default typeclass directory, as defined in the server settings.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdTypeclass.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L1481](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1481)

> Implements command



-------------------

## CmdUnLink

**Source:** [evennia/commands/default/building.py#L934](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L934)

> remove exit-connections between rooms
> 
> Usage:
>   @unlink <Object>
> 
> Unlinks an object, for example an exit, disconnecting
> it from whatever it was connected to.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdUnLink.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L950](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L950)

> All we need to do here is to set the right command
> and call func in CmdLink



-------------------

## CmdWipe

**Source:** [evennia/commands/default/building.py#L1547](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1547)

> clear all attributes from an object
> 
> Usage:
>   @wipe <object>[/attribute[/attribute...]]
> 
> Example:
>   @wipe box
>   @wipe box/colour
> 
> Wipes all of an object's attributes, or optionally only those
> matching the given attribute-wildcard search string.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdWipe.func

```python
func(self)
```
**Source:** [evennia/commands/default/building.py#L1565](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L1565)

> inp is the dict produced in ObjManipCommand.parse()

### CmdWipe.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/building.py#L64](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L64)

> We need to expand the default parsing to get all
> the cases, see the module doc.



-------------------

## ObjManipCommand

**Source:** [evennia/commands/default/building.py#L41](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L41)

> This is a parent class for some of the defining objmanip commands
> since they tend to have some more variables to define new objects.
> 
> Each object definition can have several components. First is
> always a name, followed by an optional alias list and finally an
> some optional data, such as a typeclass or a location. A comma ','
> separates different objects. Like this:
> 
>   name1;alias;alias;alias:option, name2;alias;alias ...
> 
> Spaces between all components are stripped.
> 
> A second situation is attribute manipulation. Such commands
> are simpler and offer combinations
> 
>   objname/attr/attr/attr, objname/attr, ...

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### ObjManipCommand.parse

```python
parse(self)
```
**Source:** [evennia/commands/default/building.py#L64](https://github.com/evennia/evennia/blob/master/evennia/commands/default/building.py#L64)

> We need to expand the default parsing to get all
> the cases, see the module doc.





