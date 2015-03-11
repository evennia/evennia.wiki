
**Source:** [evennia/typeclasses/attributes.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L0) | **[^up](evennia.typeclasses)**

-------------------

Attributes are arbitrary data stored on objects. Attributes supports
both pure-string values and pickled arbitrary data.

Attributes are also used to implement Nicks. This module also contains
the Attribute- and NickHandlers as well as the `NAttributeHandler`,
which is a non-db version of Attributes.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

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

*No functions found.*

-------------------

## Attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L32)]


 > Attributes are things that are specific to different types of objects. For
 > example, a drink container needs to store its fill level, whereas an exit
 > needs to store its open/closed/locked/unlocked state. These are done via
 > attributes, rather than making different classes for each object type and
 > storing them directly. The added benefit is that we can add/remove
 > attributes on the fly as we like.

 > The Attribute class defines the following properties:
  key - primary identifier.
  lock_storage - perm strings.
  obj - which object the attribute is defined on.
  date_created - when the attribute was created.
  value - the data stored in the attribute, in pickled form
  using wrappers to be able to store/retrieve models.
  strvalue - string-only data. This data is not pickled and is
  thus faster to search for in the database.
  category - optional character string for grouping the Attribute.


#### Attribute.attrtype
 


#### Attribute.category
 


#### Attribute.date_created
 


#### Attribute.key
 


#### Attribute.lock_storage
 


#### Attribute.model
 


#### Attribute.pk
 


#### Attribute.strvalue
 


#### Attribute.value
 
 > Getter. Allows for `value = self.value`.
 > We cannot cache here since it makes certain cases (such
 > as storing a dbobj which is then deleted elsewhere) out-of-sync.
 > The overhead of unpickling seems hard to avoid.





#### Attribute.locks
 *Handler*

### Attribute.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L164)]

```python
access(self, accessing_obj, access_type="read", default=False, **kwargs)
```


 > Determines if another object has permission to access.

#### Args:
 - **accessing_obj** (object):  object trying to access this one.
 - **access_type** (optional):  type of access sought.
 - **default** (optional):  what to return if no lock of access_type was found

#### Kwargs:
**kwargs: passed to `at_access` hook along with `result`.

#### Returns:
 - **result**: 



-------------------

## AttributeHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L188)]


 > Handler for adding Attributes to the object.



### AttributeHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L198)]

```python
__init__(self, obj)
```


 > Initialize handler





### AttributeHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L286)]

```python
add(self, key, value, category=None, lockstring="", strattr=False, \
    accessing_obj=None, default_access=True)
```


 > Add attribute to object, with optional `lockstring`.

 > If `strattr` is set, the `db_strvalue` field will be used (no pickling).
 > Use the `get()` method with the `strattr` keyword to get it back.

 > If `accessing_obj` is given, `self.obj`'s  `attrcreate` lock access
 > will be checked against it. If no `accessing_obj` is given, no check
 > will be done.

### AttributeHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L425)]

```python
all(self, accessing_obj=None, default_access=True)
```


 > Return all Attribute objects on this object.

 > If `accessing_obj` is given, check the `attrread` lock on
 > each attribute before returning them. If not given, this
 > check is skipped.

### AttributeHandler.batch_add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L333)]

```python
batch_add(self, key, value, category=None, lockstring="", strattr=False, \
    accessing_obj=None, default_access=True)
```


 > Batch-version of `add()`. This is more efficient than
 > repeat-calling add.

 > `key` and `value` must be sequences of the same length, each
 > representing a key-value pair.

### AttributeHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L410)]

```python
clear(self, category=None, accessing_obj=None, default_access=True)
```


 > Remove all Attributes on this object. If `accessing_obj` is
 > given, check the `attredit` lock on each Attribute before
 > continuing. If not given, skip check.

### AttributeHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L229)]

```python
get(self, key=None, category=None, default=None, return_obj=False, \
    strattr=False, raise_exception=False, accessing_obj=None, \
    default_access=True, not_found_none=False)
```


 > Returns the value of the given Attribute or list of Attributes.
 > `strattr` will cause the string-only value field instead of the normal
 > pickled field data. Use to get back values from Attributes added with
 > the `strattr` keyword.

 > If `return_obj=True`, return the matching Attribute object
 > instead. Returns `default` if no matches (or [ ] if `key` was a list
 > with no matches). If `raise_exception=True`, failure to find a
 > match will raise `AttributeError` instead.

 > If `accessing_obj` is given, its `attrread` permission lock will be
 > checked before displaying each looked-after Attribute. If no
 > `accessing_obj` is given, no check will be done.

### AttributeHandler.has
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L214)]

```python
has(self, key, category=None)
```


 > Checks if the given Attribute (or list of Attributes) exists on
 > the object.

 > If an iterable is given, returns list of booleans.

### AttributeHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L388)]

```python
remove(self, key, raise_exception=False, category=None, \
    accessing_obj=None, default_access=True)
```


 > Remove attribute or a list of attributes from object.

 > If `accessing_obj` is given, will check against the `attredit` lock.
 > If not given, this check is skipped.



-------------------

## NAttributeHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L486)]


 > This stand-alone handler manages non-database saving.
 > It is similar to `AttributeHandler` and is used
 > by the `.ndb` handler in the same way as `.db` does
 > for the `AttributeHandler`.



### NAttributeHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L493)]

```python
__init__(self, obj)
```


 > initialized on the object





### NAttributeHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L506)]

```python
add(self, key, value)
```


 > Add new key and value

### NAttributeHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L521)]

```python
all(self, return_tuples=False)
```


 > List all keys or (keys, values) stored, except _keys

### NAttributeHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L517)]

```python
clear(self)
```


 > Remove all nattributes from handler

### NAttributeHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L502)]

```python
get(self, key)
```


 > Returns named key value

### NAttributeHandler.has
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L498)]

```python
has(self, key)
```


 > Check if object has this attribute or not

### NAttributeHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L511)]

```python
remove(self, key)
```


 > Remove key from storage



-------------------

## NickHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L443)]


 > Handles the addition and removal of Nicks
 > (uses Attributes' `strvalue` and `category` fields)

 > Nicks are stored as Attributes
 > with categories `nick_<nicktype>`



### NickHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L198)]

```python
__init__(self, obj)
```


 > Initialize handler





### NickHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L460)]

```python
add(self, key, replacement, category="inputline", **kwargs)
```


 > Add a new nick

### NickHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L425)]

```python
all(self, accessing_obj=None, default_access=True)
```


 > Return all Attribute objects on this object.

 > If `accessing_obj` is given, check the `attrread` lock on
 > each attribute before returning them. If not given, this
 > check is skipped.

### NickHandler.batch_add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L333)]

```python
batch_add(self, key, value, category=None, lockstring="", strattr=False, \
    accessing_obj=None, default_access=True)
```


 > Batch-version of `add()`. This is more efficient than
 > repeat-calling add.

 > `key` and `value` must be sequences of the same length, each
 > representing a key-value pair.

### NickHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L410)]

```python
clear(self, category=None, accessing_obj=None, default_access=True)
```


 > Remove all Attributes on this object. If `accessing_obj` is
 > given, check the `attredit` lock on each Attribute before
 > continuing. If not given, skip check.

### NickHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L456)]

```python
get(self, key=None, category="inputline", **kwargs)
```


 > Get the replacement value matching the given key and category

### NickHandler.has
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L453)]

```python
has(self, key, category="inputline")
```




### NickHandler.nickreplace
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L468)]

```python
nickreplace(self, raw_string, categories=('inputline', 'channel'), \
    include_player=True)
```


 > Replace entries in raw_string with nick replacement

### NickHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L464)]

```python
remove(self, key, category="inputline", **kwargs)
```


 > Remove Nick with matching category





