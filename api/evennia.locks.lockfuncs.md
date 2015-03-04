
**Source:** [evennia/locks/lockfuncs.py#L0](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L0) | **[^up](evennia.locks)**

-------------------

> This module provides a set of permission lock functions for use
> with Evennia's permissions system.
> 
> To call these locks, make sure this module is included in the
> settings tuple PERMISSION_FUNC_MODULES then define a lock on the form
> '<access_type>:func(args)' and add it to the object's lockhandler.
> Run the access() method of the handler to execute the lock check.
> 
> Note that accessing_obj and accessed_obj can be any object type
> with a lock variable/field, so be careful to not expect
> a certain object type.
> 
> 
> Appendix: MUX locks
> 
> Below is a list nicked from the MUX help file on the locks available
> in standard MUX. Most of these are not relevant to core Evennia since
> locks in Evennia are considerably more flexible and can be implemented
> on an individual command/typeclass basis rather than as globally
> available like the MUX ones. So many of these are not available in
> basic Evennia, but could all be implemented easily if needed for the
> individual game.
> 
> MUX Name:      Affects:        Effect:
> -------------------------------------------------------------------------------
> DefaultLock:   Exits:          controls who may traverse the exit to
>   its destination.
>   Evennia: "traverse:<lockfunc()>"
>   Rooms:          controls whether the player sees the SUCC
>   or FAIL message for the room following the
>   room description when looking at the room.
>   Evennia: Custom typeclass
>   Players/Things: controls who may GET the object.
>   Evennia: "get:<lockfunc()"
> EnterLock:    Players/Things: controls who may ENTER the object
>   Evennia:
> GetFromLock:  All but Exits:  controls who may gets things from a given
>   location.
>   Evennia:
> GiveLock:     Players/Things: controls who may give the object.
>   Evennia:
> LeaveLock:    Players/Things: controls who may LEAVE the object.
>   Evennia:
> LinkLock:     All but Exits:  controls who may link to the location if the
>   location is LINK_OK (for linking exits or
>   setting drop-tos) or ABODE (for setting
>   homes)
>   Evennia:
> MailLock:     Players:        controls who may @mail the player.
>   Evennia:
> OpenLock:     All but Exits:  controls who may open an exit.
>   Evennia:
> PageLock:     Players:        controls who may page the player.
>   Evennia: "send:<lockfunc()>"
> ParentLock:   All:            controls who may make @parent links to the
>   object.
>   Evennia: Typeclasses and "puppet:<lockstring()>"
> ReceiveLock:  Players/Things: controls who may give things to the object.
>   Evennia:
> SpeechLock:   All but Exits:  controls who may speak in that location
>   Evennia:
> TeloutLock:   All but Exits:  controls who may teleport out of the
>   location.
>   Evennia:
> TportLock:    Rooms/Things:   controls who may teleport there
>   Evennia:
> UseLock:      All but Exits:  controls who may USE the object, GIVE the
>   object money and have the PAY attributes
>   run, have their messages heard and possibly
>   acted on by LISTEN and AxHEAR, and invoke
>   $-commands stored on the object.
>   Evennia: Commands and Cmdsets.
> DropLock:     All but rooms:  controls who may drop that object.
>   Evennia:
> VisibleLock:  All:            Controls object visibility when the object
>   is not dark and the looker passes the lock.
>   In DARK locations, the object must also be
>   set LIGHT and the viewer must pass the
>   VisibleLock.
>   Evennia: Room typeclass with Dark/light script

-------------------

**Module functions**

- [all](evennia.locks.lockfuncs#all)
- [attr](evennia.locks.lockfuncs#attr)
- [attr_eq](evennia.locks.lockfuncs#attr_eq)
- [attr_ge](evennia.locks.lockfuncs#attr_ge)
- [attr_gt](evennia.locks.lockfuncs#attr_gt)
- [attr_le](evennia.locks.lockfuncs#attr_le)
- [attr_lt](evennia.locks.lockfuncs#attr_lt)
- [attr_ne](evennia.locks.lockfuncs#attr_ne)
- [dbref](evennia.locks.lockfuncs#dbref)
- [false](evennia.locks.lockfuncs#false)
- [has_player](evennia.locks.lockfuncs#has_player)
- [holds](evennia.locks.lockfuncs#holds)
- [id](evennia.locks.lockfuncs#id)
- [inside](evennia.locks.lockfuncs#inside)
- [locattr](evennia.locks.lockfuncs#locattr)
- [none](evennia.locks.lockfuncs#none)
- [objattr](evennia.locks.lockfuncs#objattr)
- [objlocattr](evennia.locks.lockfuncs#objlocattr)
- [objtag](evennia.locks.lockfuncs#objtag)
- [pdbref](evennia.locks.lockfuncs#pdbref)
- [perm](evennia.locks.lockfuncs#perm)
- [perm_above](evennia.locks.lockfuncs#perm_above)
- [pid](evennia.locks.lockfuncs#pid)
- [pperm](evennia.locks.lockfuncs#pperm)
- [pperm_above](evennia.locks.lockfuncs#pperm_above)
- [self](evennia.locks.lockfuncs#self)
- [serversetting](evennia.locks.lockfuncs#serversetting)
- [superuser](evennia.locks.lockfuncs#superuser)
- [tag](evennia.locks.lockfuncs#tag)
- [true](evennia.locks.lockfuncs#true)

-------------------

 **Module classes**



_(classes found in this module are **bold**)_

-------------------

### all

```python
all(*args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L105](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L105)

> 


### attr

```python
attr(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L282](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L282)

> Usage:
>   attr(attrname)
>   attr(attrname, value)
>   attr(attrname, value, compare=type)
> 
> where compare's type is one of (eq,gt,lt,ge,le,ne) and signifies
> how the value should be compared with one on accessing_obj (so
> compare=gt means the accessing_obj must have a value greater than
> the one given).
> 
> Searches attributes *and* properties stored on the accessing_obj.
> if accessing_obj has a property "obj", then this is used as
> accessing_obj (this makes this usable for Commands too)
> 
> The first form works like a flag - if the attribute/property
> exists on the object, the value is checked for True/False. The
> second form also requires that the value of the attribute/property
> matches. Note that all retrieved values will be converted to
> strings before doing the comparison.


### attr_eq

```python
attr_eq(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L399](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L399)

> Usage:
>   attr_gt(attrname, 54)


### attr_ge

```python
attr_ge(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L417](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L417)

> Usage:
>   attr_gt(attrname, 54)
> 
> Only true if access_obj's attribute >= the value given.


### attr_gt

```python
attr_gt(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L407](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L407)

> Usage:
>   attr_gt(attrname, 54)
> 
> Only true if access_obj's attribute > the value given.


### attr_le

```python
attr_le(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L437](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L437)

> Usage:
>   attr_gt(attrname, 54)
> 
> Only true if access_obj's attribute <= the value given.


### attr_lt

```python
attr_lt(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L427](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L427)

> Usage:
>   attr_gt(attrname, 54)
> 
> Only true if access_obj's attribute < the value given.


### attr_ne

```python
attr_ne(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L447](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L447)

> Usage:
>   attr_gt(attrname, 54)
> 
> Only true if access_obj's attribute != the value given.


### dbref

```python
dbref(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L234](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L234)

> Usage:
>   dbref(3)
> 
> This lock type checks if the checking object
> has a particular dbref. Note that this only
> works for checking objects that are stored
> in the database (e.g. not for commands)


### false

```python
false(*args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L109](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L109)

> Always returns False


### has_player

```python
has_player(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L555](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L555)

> Only returns true if accessing_obj has_player is true, that is,
> this is a player-controlled object. It fails on actual players!
> 
> This is a useful lock for traverse-locking Exits to restrain NPC
> mobiles from moving outside their areas.


### holds

```python
holds(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L493](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L493)

> Usage:
>   holds()            checks if accessed_obj or accessed_obj.obj
>   is held by accessing_obj
>   holds(key/dbref)   checks if accessing_obj holds an object
>   with given key/dbref
>   holds(attrname, value)   checks if accessing_obj holds an
>   object with the given attrname and value
> 
> This is passed if accessed_obj is carried by accessing_obj (that is,
> accessed_obj.location == accessing_obj), or if accessing_obj itself holds
> an object matching the given key.


### id

```python
id(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L262](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L262)

> Alias to dbref


### inside

```python
inside(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L483](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L483)

> Usage:
>   inside()
> 
> Only true if accessing_obj is "inside" accessed_obj


### locattr

```python
locattr(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L360](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L360)

> Usage:
>   locattr(attrname)
>   locattr(attrname, value)
>   locattr(attrname, value, compare=type)
> 
> Works like attr, except it looks for an attribute on
> accessing_obj.location, if such an entity exists.
> 
> if accessing_obj has a property ".obj" (such as is the case for a
> Command), then accessing_obj.obj.location is used instead.


### none

```python
none(*args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L114](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L114)

> 


### objattr

```python
objattr(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L347](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L347)

> Usage:
>   objattr(attrname)
>   objattr(attrname, value)
>   objattr(attrname, value, compare=type)
> 
> Works like attr, except it looks for an attribute on
> accessed_obj instead.


### objlocattr

```python
objlocattr(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L379](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L379)

> Usage:
>   locattr(attrname)
>   locattr(attrname, value)
>   locattr(attrname, value, compare=type)
> 
> Works like attr, except it looks for an attribute on
> accessed_obj.location, if such an entity exists.
> 
> if accessed_obj has a property ".obj" (such as is the case for a
> Command), then accessing_obj.obj.location is used instead.


### objtag

```python
objtag(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L472](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L472)

> Usage:
>   objtag(tagkey)
>   objtag(tagkey, category)
> 
> Only true if accessed_obj has the specified tag and optional
> category.


### pdbref

```python
pdbref(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L255](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L255)

> Same as dbref, but making sure accessing_obj is a player.


### perm

```python
perm(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L131](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L131)

> The basic permission-checker. Ignores case.
> 
> Usage:
>   perm(<permission>)
> 
> where <permission> is the permission accessing_obj must
> have in order to pass the lock.
> 
> If the given permission is part of settings.PERMISSION_HIERARCHY,
> permission is also granted to all ranks higher up in the hierarchy.
> 
> If accessing_object is an Object controlled by a Player, the
> permissions of the Player is used unless the Attribute _quell
> is set to True on the Object. In this case however, the
> LOWEST hieararcy-permission of the Player/Object-pair will be used
> (this is order to avoid Players potentially escalating their own permissions
> by use of a higher-level Object)


### perm_above

```python
perm_above(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L198](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L198)

> Only allow objects with a permission *higher* in the permission
> hierarchy than the one given. If there is no such higher rank,
> it's assumed we refer to superuser. If no hierarchy is defined,
> this function has no meaning and returns False.


### pid

```python
pid(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L267](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L267)

> Alias to dbref, for Players


### pperm

```python
pperm(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L209](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L209)

> The basic permission-checker only for Player objects. Ignores case.
> 
> Usage:
>   pperm(<permission>)
> 
> where <permission> is the permission accessing_obj must
> have in order to pass the lock. If the given permission
> is part of _PERMISSION_HIERARCHY, permission is also granted
> to all ranks higher up in the hierarchy.


### pperm_above

```python
pperm_above(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L224](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L224)

> Only allow Player objects with a permission *higher* in the permission
> hierarchy than the one given. If there is no such higher rank,
> it's assumed we refer to superuser. If no hierarchy is defined,
> this function has no meaning and returns False.


### self

```python
self(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L118](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L118)

> Check if accessing_obj is the same as accessed_obj
> 
> Usage:
>   self()
> 
> This can be used to lock specifically only to
> the same object that the lock is defined on.


### serversetting

```python
serversetting(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L565](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L565)

> Only returns true if the Evennia settings exists, alternatively has
> a certain value.
> 
> Usage:
>   serversetting(IRC_ENABLED)
>   serversetting(BASE_SCRIPT_PATH, ['types'])
> 
> A given True/False or integers will be converted properly.


### superuser

```python
superuser(*args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L545](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L545)

> Only accepts an accesing_obj that is superuser (e.g. user #1)
> 
> Since a superuser would not ever reach this check (superusers
> bypass the lock entirely), any user who gets this far cannot be a
> superuser, hence we just return False. :)


### tag

```python
tag(accessing_obj, accessed_obj=None, *args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L456](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L456)

> Usage:
>   tag(tagkey)
>   tag(tagkey, category)
> 
> Only true if accessing_obj has the specified tag and optional
> category.
> If accessing_obj has the ".obj" property (such as is the case for
> a command), then accessing_obj.obj is used instead.


### true

```python
true(*args, **kwargs)
```
**Source:** [evennia/locks/lockfuncs.py#L100](https://github.com/evennia/evennia/blob/master/evennia/locks/lockfuncs.py#L100)

> Always returns True.





