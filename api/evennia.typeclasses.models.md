
**Source:** [evennia/typeclasses/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L0) | **[^up](evennia.typeclasses)**

-------------------

> This is the *abstract* django models for many of the database objects
> in Evennia. A django abstract (obs, not the same as a Python metaclass!) is
> a model which is not actually created in the database, but which only exists
> for other models to inherit from, to avoid code duplication. Any model can
> import and inherit from these classes.
> 
> Attributes are database objects stored on other objects. The implementing
> class needs to supply a ForeignKey field attr_object pointing to the kind
> of object being mapped. Attributes storing iterables actually store special
> types of iterables named PackedList/PackedDict respectively. These make
> sure to save changes to them to database - this is criticial in order to
> allow for obj.db.mylist[2] = data. Also, all dbobjects are saved as
> dbrefs but are also aggressively cached.
> 
> TypedObjects are objects 'decorated' with a typeclass - that is, the typeclass
> (which is a normal Python class implementing some special tricks with its
> get/set attribute methods, allows for the creation of all sorts of different
> objects all with the same database object underneath. Usually attributes are
> used to permanently store things not hard-coded as field on the database object.
> The admin should usually not have to deal directly  with the database object
> layer.
> 
> This module also contains the Managers for the respective models; inherit from
> these to create custom managers.

-------------------

**Module functions**

- [post_save](evennia.typeclasses.models#post_save)

-------------------

 **Module classes**

- object (_builtin_)
  - [LockHandler](evennia.locks.lockhandler#lockhandler)
  - [AttributeHandler](evennia.typeclasses.attributes#attributehandler)
  - [NAttributeHandler](evennia.typeclasses.attributes#nattributehandler)
  - [TagHandler](evennia.typeclasses.tags#taghandler)
    - [AliasHandler](evennia.typeclasses.tags#aliashandler)
    - [PermissionHandler](evennia.typeclasses.tags#permissionhandler)
  - [lazy_property](evennia.utils.utils#lazy_property)
- Model
  - [Tag](evennia.typeclasses.tags#tag)
  - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
    - [Attribute](evennia.typeclasses.attributes#attribute)
    - _**[TypedObject](evennia.typeclasses.models#typedobject)**_
- ModelBase
  - [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
    - _**[TypeclassBase](evennia.typeclasses.models#typeclassbase)**_
- Exception
  - ObjectDoesNotExist

_(classes found in this module are **bold**)_

-------------------

### post_save

```python
post_save(sender, instance, created=None, **kwargs)
```
**Source:** [evennia/typeclasses/models.py#L70](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L70)

> Receives a signal just after the object is saved.



-------------------

## TypeclassBase

**Source:** [evennia/typeclasses/models.py#L79](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L79)

> Metaclass which should be set for the root of model proxies
> that don't define any new fields, like Object, Script etc. This
> is the basis for the typeclassing system.







-------------------

## TypedObject

**Source:** [evennia/typeclasses/models.py#L120](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L120)

> Abstract Django model.
> 
> This is the basis for a typed object. It also contains all the
> mechanics for managing connected attributes.
> 
> The TypedObject has the following properties:
>   key - main name
>   name - alias for key
>   typeclass_path - the path to the decorating typeclass
>   typeclass - auto-linked typeclass
>   date_created - time stamp of object creation
>   permissions - perm strings
>   dbref - #id of object
>   db - persistent attribute storage
>   ndb - non-persistent attribute storage

### `__init__`

```python
__init__(self, *args, **kwargs)
```
**Source:** [evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.




#### Handler: `TypedObject.aliases`
#### Handler: `TypedObject.attributes`
#### Handler: `TypedObject.locks`
#### Handler: `TypedObject.nattributes`
#### Handler: `TypedObject.permissions`
#### Handler: `TypedObject.tags`

### TypedObject.access

```python
access(self, accessing_obj, access_type="read", default=False, **kwargs)
```
**Source:** [evennia/typeclasses/models.py#L392](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L392)

> Determines if another object has permission to access.
> accessing_obj - object trying to access this one
> access_type - type of access sought
> default - what to return if no lock of access_type was found
> **kwargs - this is ignored, but is there to make the api consistent with the
>   object-typeclass method access, which use it to feed to its hook methods.

### TypedObject.check_permstring

```python
check_permstring(self, permstring=None)
```
**Source:** [evennia/typeclasses/models.py#L403](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L403)

> This explicitly checks if we hold particular permission without
> involving any locks. It does -not- trigger the at_access hook.

### TypedObject.delete

```python
delete(self)
```
**Source:** [evennia/typeclasses/models.py#L437](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L437)

> Cleaning up handlers on the typeclass level

### TypedObject.flush_from_cache

```python
flush_from_cache(self)
```
**Source:** [evennia/typeclasses/models.py#L457](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L457)

> Flush this object instance from cache, forcing an object reload.
> Note that this will kill all temporary attributes on this object
> since it will be recreated as a new Typeclass instance.

### TypedObject.is_typeclass

```python
is_typeclass(self, typeclass, exact=True)
```
**Source:** [evennia/typeclasses/models.py#L294](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L294)

> Returns true if this object has this type OR has a typeclass
> which is an subclass of the given typeclass. This operates on
> the actually loaded typeclass (this is important since a
> failing typeclass may instead have its default currently
> loaded) typeclass - can be a class object or the python path
> to such an object to match against.
> 
> typeclass - a class or the full python path to the class
> exact - returns true only
>   if the object's type is exactly this typeclass, ignoring
>   parents.

### TypedObject.swap_typeclass

```python
swap_typeclass(self, new_typeclass, clean_attributes=False, run_start_hooks=True, no_default=True)
```
**Source:** [evennia/typeclasses/models.py#L318](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L318)

> This performs an in-situ swap of the typeclass. This means
> that in-game, this object will suddenly be something else.
> Player will not be affected. To 'move' a player to a different
> object entirely (while retaining this object's type), use
> self.player.swap_object().
> 
> Note that this might be an error prone operation if the
> old/new typeclass was heavily customized - your code
> might expect one and not the other, so be careful to
> bug test your code if using this feature! Often its easiest
> to create a new object and just swap the player over to
> that one instead.
> 
> #### Arguments:
> new_typeclass (path/classobj) - type to switch to
> clean_attributes (bool/list) - will delete all attributes
>   stored on this object (but not any
>   of the database fields such as name or
>   location). You can't get attributes back,
>   but this is often the safest bet to make
>   sure nothing in the new typeclass clashes
>   with the old one. If you supply a list,
>   only those named attributes will be cleared.
> run_start_hooks - trigger the start hooks of the object, as if
>   it was created for the first time.
> no_default - if this is active, the swapper will not allow for
>   swapping to a default typeclass in case the given
>   one fails for some reason. Instead the old one
>   will be preserved.
> #### Returns:
>   boolean True/False depending on if the swap worked or not.





