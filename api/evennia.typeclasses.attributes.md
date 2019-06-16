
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

- [initialize_nick_templates](evennia.typeclasses.attributes#initialize_nick_templates)
- [parse_nick_template](evennia.typeclasses.attributes#parse_nick_template)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - newobject
    - [LockHandler](evennia.locks.lockhandler#lockhandler)
    - _**[AttributeHandler](evennia.typeclasses.attributes#attributehandler)**_
      - _**[NickHandler](evennia.typeclasses.attributes#nickhandler)**_
    - _**[NAttributeHandler](evennia.typeclasses.attributes#nattributehandler)**_
    - [lazy_property](evennia.utils.utils#lazy_property)
- Model
  - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
    - _**[Attribute](evennia.typeclasses.attributes#attribute)**_
- Field
  - [PickledObjectField](evennia.utils.picklefield#pickledobjectfield)
- ValueError
  - _**[NickTemplateInvalid](evennia.typeclasses.attributes#nicktemplateinvalid)**_

-------------------

### initialize_nick_templates
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L746)]

```python
initialize_nick_templates(in_template, out_template)
```


 *Initialize the nick templates for matching and remapping a string.*

#### Args:
 - **in_template** (str):  The template to be used for nick recognition.
 - **out_template** (str):  The template to be used to replace the string
  matched by the in_template.

#### Returns:
 - **regex** (regex):  Regex to match against strings
 - **template** (str):  Template with markers {arg1}, {arg2}, etc for
  replacement using the standard .format method.

#### Raises:
 - **NickTemplateInvalid**:  If the in/out template does not have a matching
  number of $args.


### parse_nick_template
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L785)]

```python
parse_nick_template(string, template_regex, outtemplate)
```


 *Parse a text using a template and map it to another template*

#### Args:
 - **string** (str):  The input string to processj
 - **template_regex** (regex):  A template regex created with
  initialize_nick_template.
 - **outtemplate** (str):  The template to which to map the matches
  produced by the template_regex. This should have $1, $2,
  etc to match the regex.



-------------------

## Attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L35)]


 *Attributes are things that are specific to different types of objects. For*
 *example, a drink container needs to store its fill level, whereas an exit*
 *needs to store its open/closed/locked/unlocked state. These are done via*
 *attributes, rather than making different classes for each object type and*
 *storing them directly. The added benefit is that we can add/remove*
 *attributes on the fly as we like.*

 *The Attribute class defines the following properties:*
- key (str): Primary identifier.
- lock_storage (str): Perm strings.
- model (str): A string defining the model this is connected to. This
  is a natural_key, like "objects.objectdb"
- date_created (datetime): When the attribute was created.
- value (any): The data stored in the attribute, in pickled form
  using wrappers to be able to store/retrieve models.
- strvalue (str): String-only data. This data is not pickled and
  is thus faster to search for in the database.
- category (str): Optional character string for grouping the
  Attribute.


#### Attribute.attrtype
 


#### Attribute.category
 


#### Attribute.date_created
 


#### Attribute.key
 


#### Attribute.lock_storage
 


#### Attribute.model
 


#### Attribute.pk
 


#### Attribute.strvalue
 


#### Attribute.value
 
 *Getter. Allows for `value = self.value`.*
 *We cannot cache here since it makes certain cases (such*
 *as storing a dbobj which is then deleted elsewhere) out-of-sync.*
 *The overhead of unpickling seems hard to avoid.*


### Attribute.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2.7/local/lib/python2.7/site-packages/django/db/models/base.py#L473)]

```python
__init__(self, *args, **kwargs)
```







#### Attribute.locks
 *Handler*

### Attribute.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L173)]

```python
access(self, accessing_obj, access_type="read", default=False, **kwargs)
```


 *Determines if another object has permission to access.*

#### Args:
 - **accessing_obj** (object):  Entity trying to access this one.
 - **access_type** (str, optional):  Type of access sought, see
  the lock documentation.
 - **default** (bool, optional):  What result to return if no lock
  of access_type was found. The default, `False`, means a lockdown
  policy, only allowing explicit access.
 - **kwargs** (any, optional):  Not used; here to make the API consistent with
  other access calls.

#### Returns:
 - **result** (bool):  If the lock was passed or not.



-------------------

## AttributeHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L199)]


 *Handler for adding Attributes to the object.*



### AttributeHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L209)]

```python
__init__(self, obj)
```


 *Initialize handler.*





### AttributeHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L471)]

```python
add(self, key, value, category=None, lockstring="", strattr=False, \
    accessing_obj=None, default_access=True)
```


 *Add attribute to object, with optional `lockstring`.*

#### Args:
 - **key** (str):  An Attribute name to add.
 - **value** (any or str):  The value of the Attribute. If
  `strattr` keyword is set, this *must* be a string.
 - **category** (str, optional):  The category for the Attribute.
  The default `None` is the normal category used.
 - **lockstring** (str, optional):  A lock string limiting access
  to the attribute.
 - **strattr** (bool, optional):  Make this a string-only Attribute.
  This is only ever useful for optimization purposes.
 - **accessing_obj** (object, optional):  An entity to check for
  the `attrcreate` access-type. If not passing, this method
  will be exited.
 - **default_access** (bool, optional):  What access to grant if
  `accessing_obj` is given but no lock of the type
  `attrcreate` is defined on the Attribute in question.

### AttributeHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L679)]

```python
all(self, accessing_obj=None, default_access=True)
```


 *Return all Attribute objects on this object, regardless of category.*

#### Args:
 - **accessing_obj** (object, optional):  Check the `attrread`
  lock on each attribute before returning them. If not
  given, this check is skipped.
 - **default_access** (bool, optional):  Use this permission as a
  fallback if `accessing_obj` is given but one or more
  Attributes has no lock of type `attrread` defined on them.

#### Returns:
 - **Attributes** (list):  All the Attribute objects (note: Not
  their values!) in the handler.

### AttributeHandler.batch_add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L530)]

```python
batch_add(self, *args, **kwargs)
```


 *Batch-version of `add()`. This is more efficient than*
 *repeat-calling add when having many Attributes to add.*

#### Args:
 - **indata** (list):  List of tuples of varying length representing the
  Attribute to add to this object. Supported tuples are
  - `(key, value)`
  - `(key, value, category)`
  - `(key, value, category, lockstring)`
  - `(key, value, category, lockstring, default_access)`

#### Kwargs:
 - **strattr** (bool):  If `True`, value must be a string. This
  will save the value without pickling which is less
  flexible but faster to search (not often used except
  internally).

#### Raises:
 - **RuntimeError**:  If trying to pass a non-iterable as argument.

#### Notes:
The indata tuple order matters, so if you want a lockstring
but no category, set the category to `None`. This method
does not have the ability to check editing permissions like
normal .add does, and is mainly used internally. It does not
use the normal self.add but apply the Attributes directly
to the database.

### AttributeHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L652)]

```python
clear(self, category=None, accessing_obj=None, default_access=True)
```


 *Remove all Attributes on this object.*

#### Args:
 - **category** (str, optional):  If given, clear only Attributes
  of this category.
 - **accessing_obj** (object, optional):  If given, check the
  `attredit` lock on each Attribute before continuing.
 - **default_access** (bool, optional):  Use this permission as
  fallback if `access_obj` is given but there is no lock of
  type `attredit` on the Attribute in question.

### AttributeHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L392)]

```python
get(self, key=None, default=None, category=None, return_obj=False, \
    strattr=False, raise_exception=False, accessing_obj=None, \
    default_access=True, return_list=False)
```


 *Get the Attribute.*

#### Args:
 - **key** (str or list, optional):  the attribute identifier or
  multiple attributes to get. if a list of keys, the
  method will return a list.
 - **category** (str, optional):  the category within which to
  retrieve attribute(s).
 - **default** (any, optional):  The value to return if an
  Attribute was not defined. If set, it will be returned in
  a one-item list.
 - **return_obj** (bool, optional):  If set, the return is not the value of the
  Attribute but the Attribute object itself.
 - **strattr** (bool, optional):  Return the `strvalue` field of
  the Attribute rather than the usual `value`, this is a
  string-only value for quick database searches.
 - **raise_exception** (bool, optional):  When an Attribute is not
  found, the return from this is usually `default`. If this
  is set, an exception is raised instead.
 - **accessing_obj** (object, optional):  If set, an `attrread`
  permission lock will be checked before returning each
  looked-after Attribute.
 - **default_access** (bool, optional):  If no `attrread` lock is set on
  object, this determines if the lock should then be passed or not.
 - **return_list** (bool, optional): 

#### Returns:
 - **result** (any or list):  One or more matches for keys and/or categories. Each match will be
  the value of the found Attribute(s) unless `return_obj` is True, at which point it
  will be the attribute object itself or None. If `return_list` is True, this will
  always be a list, regardless of the number of elements.

#### Raises:
 - **AttributeError**:  If `raise_exception` is set and no matching Attribute
  was found matching `key`.

### AttributeHandler.has
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L368)]

```python
has(self, key=None, category=None)
```


 *Checks if the given Attribute (or list of Attributes) exists on*
 *the object.*

#### Args:
 - **key** (str or iterable):  The Attribute key or keys to check for.
  If `None`, search by category.
 - **category** (str or None):  Limit the check to Attributes with this
  category (note, that `None` is the default category).

#### Returns:
 - **has_attribute** (bool or list):  If the Attribute exists on
  this object or not. If `key` was given as an iterable then
  the return is a list of booleans.

### AttributeHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L604)]

```python
remove(self, key, raise_exception=False, category=None, \
    accessing_obj=None, default_access=True)
```


 *Remove attribute or a list of attributes from object.*

#### Args:
 - **key** (str or list):  An Attribute key to remove or a list of keys. If
  multiple keys, they must all be of the same `category`.
 - **raise_exception** (bool, optional):  If set, not finding the
  Attribute to delete will raise an exception instead of
  just quietly failing.
 - **category** (str, optional):  The category within which to
  remove the Attribute.
 - **accessing_obj** (object, optional):  An object to check
  against the `attredit` lock. If not given, the check will
  be skipped.
 - **default_access** (bool, optional):  The fallback access to
  grant if `accessing_obj` is given but there is no
  `attredit` lock set on the Attribute in question.

#### Raises:
 - **AttributeError**:  If `raise_exception` is set and no matching Attribute
  was found matching `key`.

### AttributeHandler.reset_cache
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L360)]

```python
reset_cache(self)
```


 *Reset cache from the outside.*



-------------------

## NAttributeHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L932)]


 *This stand-alone handler manages non-database saving.*
 *It is similar to `AttributeHandler` and is used*
 *by the `.ndb` handler in the same way as `.db` does*
 *for the `AttributeHandler`.*



### NAttributeHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L940)]

```python
__init__(self, obj)
```


 *Initialized on the object*





### NAttributeHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L973)]

```python
add(self, key, value)
```


 *Add new key and value.*

#### Args:
 - **key** (str):  The name of Nattribute to add.
 - **value** (any):  The value to store.

### NAttributeHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L1002)]

```python
all(self, return_tuples=False)
```


 *List the contents of the handler.*

#### Args:
 - **return_tuples** (bool, optional):  Defines if the Nattributes
  are returns as a list of keys or as a list of `(key, value)`.

#### Returns:
 - **nattributes** (list):  A list of keys `[key, key, ...]` or a
  list of tuples `[(key, value), ...]` depending on the
  setting of `return_tuples`.

### NAttributeHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L995)]

```python
clear(self)
```


 *Remove all NAttributes from handler.*

### NAttributeHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L960)]

```python
get(self, key)
```


 *Get the named key value.*

#### Args:
 - **key** (str):  The Nattribute key to get.

#### Returns:
the value of the Nattribute.

### NAttributeHandler.has
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L947)]

```python
has(self, key)
```


 *Check if object has this attribute or not.*

#### Args:
 - **key** (str):  The Nattribute key to check.

#### Returns:
 - **has_nattribute** (bool):  If Nattribute is set or not.

### NAttributeHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L984)]

```python
remove(self, key)
```


 *Remove Nattribute from storage.*

#### Args:
 - **key** (str):  The name of the Nattribute to remove.



-------------------

## NickHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L804)]


 *Handles the addition and removal of Nicks. Nicks are special*
 *versions of Attributes with an `_attrtype` hardcoded to `nick`.*
 *They also always use the `strvalue` fields for their data.*



### NickHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L813)]

```python
__init__(self, *args, **kwargs)
```








### NickHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L858)]

```python
add(self, key, replacement, category="inputline", **kwargs)
```


 *Add a new nick.*

#### Args:
 - **key** (str):  A key (or template) for the nick to match for.
 - **replacement** (str):  The string (or template) to replace `key` with (the "nickname").
 - **category** (str, optional):  the category within which to
  retrieve the nick. The "inputline" means replacing data
  sent by the user.
 - **kwargs** (any, optional):  These are passed on to `AttributeHandler.get`.

### NickHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L679)]

```python
all(self, accessing_obj=None, default_access=True)
```


 *Return all Attribute objects on this object, regardless of category.*

#### Args:
 - **accessing_obj** (object, optional):  Check the `attrread`
  lock on each attribute before returning them. If not
  given, this check is skipped.
 - **default_access** (bool, optional):  Use this permission as a
  fallback if `accessing_obj` is given but one or more
  Attributes has no lock of type `attrread` defined on them.

#### Returns:
 - **Attributes** (list):  All the Attribute objects (note: Not
  their values!) in the handler.

### NickHandler.batch_add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L530)]

```python
batch_add(self, *args, **kwargs)
```


 *Batch-version of `add()`. This is more efficient than*
 *repeat-calling add when having many Attributes to add.*

#### Args:
 - **indata** (list):  List of tuples of varying length representing the
  Attribute to add to this object. Supported tuples are
  - `(key, value)`
  - `(key, value, category)`
  - `(key, value, category, lockstring)`
  - `(key, value, category, lockstring, default_access)`

#### Kwargs:
 - **strattr** (bool):  If `True`, value must be a string. This
  will save the value without pickling which is less
  flexible but faster to search (not often used except
  internally).

#### Raises:
 - **RuntimeError**:  If trying to pass a non-iterable as argument.

#### Notes:
The indata tuple order matters, so if you want a lockstring
but no category, set the category to `None`. This method
does not have the ability to check editing permissions like
normal .add does, and is mainly used internally. It does not
use the normal self.add but apply the Attributes directly
to the database.

### NickHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L652)]

```python
clear(self, category=None, accessing_obj=None, default_access=True)
```


 *Remove all Attributes on this object.*

#### Args:
 - **category** (str, optional):  If given, clear only Attributes
  of this category.
 - **accessing_obj** (object, optional):  If given, check the
  `attredit` lock on each Attribute before continuing.
 - **default_access** (bool, optional):  Use this permission as
  fallback if `access_obj` is given but there is no lock of
  type `attredit` on the Attribute in question.

### NickHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L832)]

```python
get(self, key=None, category="inputline", return_tuple=False, **kwargs)
```


 *Get the replacement value matching the given key and category*

#### Args:
 - **key** (str or list, optional):  the attribute identifier or
  multiple attributes to get. if a list of keys, the
  method will return a list.
 - **category** (str, optional):  the category within which to
  retrieve the nick. The "inputline" means replacing data
  sent by the user.
 - **return_tuple** (bool, optional):  return the full nick tuple rather
  than just the replacement. For non-template nicks this is just
  a string.
 - **kwargs** (any, optional):  These are passed on to `AttributeHandler.get`.

### NickHandler.has
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L817)]

```python
has(self, key, category="inputline")
```


#### Args:
 - **key** (str or iterable):  The Nick key or keys to check for.
 - **category** (str):  Limit the check to Nicks with this
  category (note, that `None` is the default category).

#### Returns:
 - **has_nick** (bool or list):  If the Nick exists on this object
  or not. If `key` was given as an iterable then the return
  is a list of booleans.

### NickHandler.nickreplace
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L892)]

```python
nickreplace(self, raw_string, categories=('inputline', 'channel'), \
    include_account=True)
```


 *Apply nick replacement of entries in raw_string with nick replacement.*

#### Args:
 - **raw_string** (str):  The string in which to perform nick
  replacement.
 - **categories** (tuple, optional):  Replacement categories in
  which to perform the replacement, such as "inputline",
  "channel" etc.
 - **include_account** (bool, optional):  Also include replacement
  with nicks stored on the Account level.
 - **kwargs** (any, optional):  Not used.

#### Returns:
 - **string** (str):  A string with matching keys replaced with
  their nick equivalents.

### NickHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L878)]

```python
remove(self, key, category="inputline", **kwargs)
```


 *Remove Nick with matching category.*

#### Args:
 - **key** (str):  A key for the nick to match for.
 - **category** (str, optional):  the category within which to
  removethe nick. The "inputline" means replacing data
  sent by the user.
 - **kwargs** (any, optional):  These are passed on to `AttributeHandler.get`.

### NickHandler.reset_cache
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L360)]

```python
reset_cache(self)
```


 *Reset cache from the outside.*



-------------------

## NickTemplateInvalid
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/attributes.py#L742)]














