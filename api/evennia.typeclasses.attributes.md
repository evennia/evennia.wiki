
----------------
|[evennia/typeclasses/attributes.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L0) | **[^up](evennia.typeclasses)** |
----------------

(_**bold**_ classes are found in this module)

   - object (_builtin_)
     - [LockHandler](evennia.locks.lockhandler#lockhandler)
     - _**[AttributeHandler](evennia.typeclasses.attributes#attributehandler)**_
       - _**[NickHandler](evennia.typeclasses.attributes#nickhandler)**_
     - _**[NAttributeHandler](evennia.typeclasses.attributes#nattributehandler)**_
     - [lazy_property](evennia.utils.utils#lazy_property)
   - Model
     - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
       - _**[Attribute](evennia.typeclasses.attributes#attribute)**_
   - NewBase
     - [PickledObjectField](evennia.utils.picklefield#pickledobjectfield)

-------------------

> Attributes are arbitrary data stored on objects. Attributes supports
> both pure-string values and pickled arbitrary data.
> 
> Attributes are also used to implement Nicks. This module also contains
> the Attribute- and NickHandlers as well as the NAttributeHandler,
> which is a non-db version of Attributes.

-------------------

## Attribute

--------
|[evennia/typeclasses/attributes.py#L32](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L32)|
--------

> Attributes are things that are specific to different types of objects. For
> example, a drink container needs to store its fill level, whereas an exit
> needs to store its open/closed/locked/unlocked state. These are done via
> attributes, rather than making different classes for each object type and
> storing them directly. The added benefit is that we can add/remove
> attributes on the fly as we like.
> The Attribute class defines the following properties:
>   key - primary identifier
>   lock_storage - perm strings
>   obj - which object the attribute is defined on
>   date_created - when the attribute was created.
>   value - the data stored in the attribute, in pickled form
>   using wrappers to be able to store/retrieve models.
>   strvalue - string-only data. This data is not pickled and is
>   thus faster to search for in the database.
>   category - optional character string for grouping the Attribute




#### Handler: `Attribute.locks`

### Attribute.access

```python
access(self, accessing_obj, access_type="read", default=False, **kwargs)
```
--------
|[evennia/typeclasses/attributes.py#L163](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L163)|
--------

> Determines if another object has permission to access.
> accessing_obj - object trying to access this one
> access_type - type of access sought
> default - what to return if no lock of access_type was found
> **kwargs - passed to at_access hook along with result.



-------------------

## AttributeHandler

--------
|[evennia/typeclasses/attributes.py#L180](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L180)|
--------

> Handler for adding Attributes to the object.

### `__init__`

```python
__init__(self, obj=None)
```
--------
|[evennia/typeclasses/attributes.py#L190](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L190)|
--------

> Initialize handler





### AttributeHandler.add

```python
add(self, key, value, category=None, lockstring="", strattr=False, accessing_obj=None, default_access=True)
```
--------
|[evennia/typeclasses/attributes.py#L277](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L277)|
--------

> Add attribute to object, with optional lockstring.
> 
> If strattr is set, the db_strvalue field will be used (no pickling).
> Use the get() method with the strattr keyword to get it back.
> 
> If accessing_obj is given, self.obj's  'attrcreate' lock access
> will be checked against it. If no accessing_obj is given, no check
> will be done.

### AttributeHandler.all

```python
all(self, accessing_obj=None, default_access=True)
```
--------
|[evennia/typeclasses/attributes.py#L415](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L415)|
--------

> Return all Attribute objects on this object.
> 
> If accessing_obj is given, check the "attrread" lock on
> each attribute before returning them. If not given, this
> check is skipped.

### AttributeHandler.batch_add

```python
batch_add(self, key, value, category=None, lockstring="", strattr=False, accessing_obj=None, default_access=True)
```
--------
|[evennia/typeclasses/attributes.py#L324](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L324)|
--------

> Batch-version of add(). This is more efficient than
> repeat-calling add.
> 
> key and value must be sequences of the same length, each
> representing a key-value pair.

### AttributeHandler.clear

```python
clear(self, category=None, accessing_obj=None, default_access=True)
```
--------
|[evennia/typeclasses/attributes.py#L400](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L400)|
--------

> Remove all Attributes on this object. If accessing_obj is
> given, check the 'attredit' lock on each Attribute before
> continuing. If not given, skip check.

### AttributeHandler.get

```python
get(self, key=None, category=None, default=None, return_obj=False, strattr=False, raise_exception=False, accessing_obj=None, default_access=True, not_found_none=False)
```
--------
|[evennia/typeclasses/attributes.py#L221](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L221)|
--------

> Returns the value of the given Attribute or list of Attributes.
> strattr will cause the string-only value field instead of the normal
> pickled field data. Use to get back values from Attributes added with
> the strattr keyword.
> If return_obj=True, return the matching Attribute object
> instead. Returns default if no matches (or [ ] if key was a list
> with no matches). If raise_exception=True, failure to find a
> match will raise AttributeError instead.
> 
> If accessing_obj is given, its "attrread" permission lock will be
> checked before displaying each looked-after Attribute. If no
> accessing_obj is given, no check will be done.

### AttributeHandler.has

```python
has(self, key, category=None)
```
--------
|[evennia/typeclasses/attributes.py#L206](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L206)|
--------

> Checks if the given Attribute (or list of Attributes) exists on
> the object.
> 
> If an iterable is given, returns list of booleans.

### AttributeHandler.remove

```python
remove(self, key, raise_exception=False, category=None, accessing_obj=None, default_access=True)
```
--------
|[evennia/typeclasses/attributes.py#L379](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L379)|
--------

> Remove attribute or a list of attributes from object.
> 
> If accessing_obj is given, will check against the 'attredit' lock.
> If not given, this check is skipped.



-------------------

## NAttributeHandler

--------
|[evennia/typeclasses/attributes.py#L476](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L476)|
--------

> This stand-alone handler manages non-database saving.
> It is similar to AttributeHandler and is used
> by the .ndb handler in the same way as .db does
> for the AttributeHandler.

### `__init__`

```python
__init__(self, obj=None)
```
--------
|[evennia/typeclasses/attributes.py#L483](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L483)|
--------

> initialized on the object





### NAttributeHandler.add

```python
add(self, key, value=None)
```
--------
|[evennia/typeclasses/attributes.py#L496](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L496)|
--------

> Add new key and value

### NAttributeHandler.all

```python
all(self, return_tuples=False)
```
--------
|[evennia/typeclasses/attributes.py#L511](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L511)|
--------

> List all keys or (keys, values) stored, except _keys

### NAttributeHandler.clear

```python
clear(self)
```
--------
|[evennia/typeclasses/attributes.py#L507](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L507)|
--------

> Remove all nattributes from handler

### NAttributeHandler.get

```python
get(self, key=None)
```
--------
|[evennia/typeclasses/attributes.py#L492](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L492)|
--------

> Returns named key value

### NAttributeHandler.has

```python
has(self, key=None)
```
--------
|[evennia/typeclasses/attributes.py#L488](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L488)|
--------

> Check if object has this attribute or not

### NAttributeHandler.remove

```python
remove(self, key=None)
```
--------
|[evennia/typeclasses/attributes.py#L501](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L501)|
--------

> Remove key from storage



-------------------

## NickHandler

--------
|[evennia/typeclasses/attributes.py#L433](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L433)|
--------

> Handles the addition and removal of Nicks
> (uses Attributes' strvalue and category fields)
> 
> Nicks are stored as Attributes
> with categories nick_<nicktype>

### `__init__`

```python
__init__(self, obj=None)
```
--------
|[evennia/typeclasses/attributes.py#L190](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L190)|
--------

> Initialize handler





### NickHandler.add

```python
add(self, key, replacement, category="inputline", **kwargs)
```
--------
|[evennia/typeclasses/attributes.py#L450](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L450)|
--------

> Add a new nick

### NickHandler.all

```python
all(self, accessing_obj=None, default_access=True)
```
--------
|[evennia/typeclasses/attributes.py#L415](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L415)|
--------

> Return all Attribute objects on this object.
> 
> If accessing_obj is given, check the "attrread" lock on
> each attribute before returning them. If not given, this
> check is skipped.

### NickHandler.batch_add

```python
batch_add(self, key, value, category=None, lockstring="", strattr=False, accessing_obj=None, default_access=True)
```
--------
|[evennia/typeclasses/attributes.py#L324](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L324)|
--------

> Batch-version of add(). This is more efficient than
> repeat-calling add.
> 
> key and value must be sequences of the same length, each
> representing a key-value pair.

### NickHandler.clear

```python
clear(self, category=None, accessing_obj=None, default_access=True)
```
--------
|[evennia/typeclasses/attributes.py#L400](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L400)|
--------

> Remove all Attributes on this object. If accessing_obj is
> given, check the 'attredit' lock on each Attribute before
> continuing. If not given, skip check.

### NickHandler.get

```python
get(self, key=None, category="inputline", **kwargs)
```
--------
|[evennia/typeclasses/attributes.py#L446](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L446)|
--------

> Get the replacement value matching the given key and category

### NickHandler.has

```python
has(self, key, category="inputline")
```
--------
|[evennia/typeclasses/attributes.py#L443](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L443)|
--------

> 

### NickHandler.nickreplace

```python
nickreplace(self, raw_string, categories=('inputline', 'channel'), include_player=True)
```
--------
|[evennia/typeclasses/attributes.py#L458](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L458)|
--------

> Replace entries in raw_string with nick replacement

### NickHandler.remove

```python
remove(self, key, category="inputline", **kwargs)
```
--------
|[evennia/typeclasses/attributes.py#L454](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L454)|
--------

> Remove Nick with matching category





