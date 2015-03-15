
**Source:** [evennia/typeclasses/managers.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L0) | **[^up](evennia.typeclasses)**

-------------------

This implements the common managers that are used by the
abstract models in dbobjects.py (and which are thus shared by
all Attributes and TypedObjects).

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [returns_typeclass](evennia.typeclasses.managers#returns_typeclass)
- [returns_typeclass_list](evennia.typeclasses.managers#returns_typeclass_list)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Node
  - Q
- [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
  - _**[TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)**_
    - _**[TypeclassManager](evennia.typeclasses.managers#typeclassmanager)**_

-------------------

### returns_typeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L35)]

```python
returns_typeclass(method)
```


 > Decorator: Returns a single match or None


### returns_typeclass_list
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L19)]

```python
returns_typeclass_list(method)
```


 > Decorator: Always returns a list, even
 > if it is empty.



-------------------

## TypeclassManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L321)]





#### TypeclassManager.db
 







### TypeclassManager.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L339)]

```python
all(self, **kwargs)
```


 > Overload method to return all matches, filtering for typeclass

### TypeclassManager.all_family
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L375)]

```python
all_family(self, **kwargs)
```


 > Return all matches, allowing matches from all subclasses of
 > the typeclass.

### TypeclassManager.create_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L182)]

```python
create_tag(self, key=None, category=None, data=None, tagtype=None)
```


 > Create a new Tag of the base type associated with this typedobject.
 > This makes sure to create case-insensitive tags. If the exact same
 > tag configuration (key+category+tagtype) exists on the model, a
 > new tag will not be created, but an old one returned.  A data
 > keyword is not part of the uniqueness of the tag and setting one
 > on an existing tag will overwrite the old data field.

### TypeclassManager.dbref
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L214)]

```python
dbref(self, dbref, reqhash=True)
```


 > Valid forms of dbref (database reference number)
 > are either a string '#N' or an integer N.
 > Output is the integer part.
 > reqhash - require input to be on form "#N" to be
 > identified as a dbref

### TypeclassManager.dbref_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L245)]

```python
dbref_search(self, dbref)
```


 > Alias to get_id

### TypeclassManager.filter
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L331)]

```python
filter(self, **kwargs)
```


 > Overload of the standard filter function. This filter will
 > limit itself to only the current typeclass.

### TypeclassManager.filter_family
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L364)]

```python
filter_family(self, **kwargs)
```


 > Variation of filter that allows results both from typeclass
 > and from subclasses of typeclass

### TypeclassManager.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L323)]

```python
get(self, **kwargs)
```


 > Overload the standard get. This will limit itself to only
 > return the current typeclass.

### TypeclassManager.get_alias
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L153)]

```python
get_alias(self, key=None, category=None, obj=None)
```




### TypeclassManager.get_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L56)]

```python
get_attribute(self, key=None, category=None, value=None, strvalue=None, \
    obj=None, attrtype=None)
```


 > Return Attribute objects by key, by category, by value, by
 > strvalue, by object (it is stored on) or with a combination of
 > those criteria.

 > Attrs:
 - **key** (str, optional):  The attribute's key to search for
 - **category** (str, optional):  The category of the attribute(s) to search for.
 - **value** (str, optional):  The attribute value to search for. Note that this
  is not a very efficient operation since it will query for a pickled
  entity. Mutually exclusive to `strvalue`.
 - **strvalue** (str, optional):  The str-value to search for. Most Attributes
  will not have strvalue set. This is mutually exclusive to the `value`
  keyword and will take precedence if given.
 - **obj** (Object, optional):  On which object the Attribute to search for is.
 - **attrype** (str, optional):  An attribute-type to search for. By default this
  is either `None` (normal Attributes) or `"nick"`.

### TypeclassManager.get_by_alias
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L179)]

```python
get_by_alias(self, key=None, category=None)
```




### TypeclassManager.get_by_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_by_attribute(self, *args, **kwargs)
```


 > Return objects having attributes with the given key, category, value,
 > strvalue or combination of those criteria.

### TypeclassManager.get_by_nick
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L111)]

```python
get_by_nick(self, key=None, nick=None, category="inputline")
```


 > Get object based on its key or nick.

### TypeclassManager.get_by_permission
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L176)]

```python
get_by_permission(self, key=None, category=None)
```




### TypeclassManager.get_by_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_by_tag(self, *args, **kwargs)
```


 > Return objects having tags with a given key or category or
 > combination of the two.

#### Args:
 - **key** (str, optional):  Tag key. Not case sensitive.
 - **category** (str, optional):  Tag category. Not case sensitive.
 - **tagtype** (str or None, optional):  'type' of Tag, by default
  this is either `None` (a normal Tag), `alias` or
  `permission`.

### TypeclassManager.get_dbref_range
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_dbref_range(self, *args, **kwargs)
```


 > Return all objects inside and including the
 > given boundaries.

### TypeclassManager.get_family
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L354)]

```python
get_family(self, **kwargs)
```


 > Variation of get that not only returns the current
 > typeclass but also all subclasses of that typeclass.

### TypeclassManager.get_id
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L39)]

```python
get_id(self, *args, **kwargs)
```


 > Find object with given dbref

### TypeclassManager.get_nick
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L90)]

```python
get_nick(self, key=None, category=None, value=None, strvalue=None, \
    obj=None)
```




### TypeclassManager.get_permission
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L150)]

```python
get_permission(self, key=None, category=None, obj=None)
```




### TypeclassManager.get_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L117)]

```python
get_tag(self, key=None, category=None, obj=None, tagtype=None, \
    global_search=False)
```


 > Return Tag objects by key, by category, by object (it is
 > stored on) or with a combination of those criteria.

 > tagtype - one of None (normal tags), "alias" or "permission"
 > global_search - include all possible tags, not just tags on
  this object

### TypeclassManager.object_totals
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L264)]

```python
object_totals(self)
```


 > Returns a dictionary with all the typeclasses active in-game
 > as well as the number of such objects defined (i.e. the number
 > of database object having that typeclass set on themselves).

### TypeclassManager.typeclass_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
typeclass_search(self, *args, **kwargs)
```


 > Searches through all objects returning those which has a
 > certain typeclass. If location is set, limit search to objects
 > in that location.

 > typeclass - a typeclass class or a python path to a typeclass
 > include_children - return objects with given typeclass and all
  children inheriting from this typeclass.
 > include_parents - return objects with given typeclass and all
  parents to this typeclass
 > The include_children/parents keywords are mutually exclusive.



-------------------

## TypedObjectManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L47)]


 > Common ObjectManager for all dbobjects.


#### TypedObjectManager.db
 







### TypedObjectManager.create_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L182)]

```python
create_tag(self, key=None, category=None, data=None, tagtype=None)
```


 > Create a new Tag of the base type associated with this typedobject.
 > This makes sure to create case-insensitive tags. If the exact same
 > tag configuration (key+category+tagtype) exists on the model, a
 > new tag will not be created, but an old one returned.  A data
 > keyword is not part of the uniqueness of the tag and setting one
 > on an existing tag will overwrite the old data field.

### TypedObjectManager.dbref
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L214)]

```python
dbref(self, dbref, reqhash=True)
```


 > Valid forms of dbref (database reference number)
 > are either a string '#N' or an integer N.
 > Output is the integer part.
 > reqhash - require input to be on form "#N" to be
 > identified as a dbref

### TypedObjectManager.dbref_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L245)]

```python
dbref_search(self, dbref)
```


 > Alias to get_id

### TypedObjectManager.get_alias
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L153)]

```python
get_alias(self, key=None, category=None, obj=None)
```




### TypedObjectManager.get_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L56)]

```python
get_attribute(self, key=None, category=None, value=None, strvalue=None, \
    obj=None, attrtype=None)
```


 > Return Attribute objects by key, by category, by value, by
 > strvalue, by object (it is stored on) or with a combination of
 > those criteria.

 > Attrs:
 - **key** (str, optional):  The attribute's key to search for
 - **category** (str, optional):  The category of the attribute(s) to search for.
 - **value** (str, optional):  The attribute value to search for. Note that this
  is not a very efficient operation since it will query for a pickled
  entity. Mutually exclusive to `strvalue`.
 - **strvalue** (str, optional):  The str-value to search for. Most Attributes
  will not have strvalue set. This is mutually exclusive to the `value`
  keyword and will take precedence if given.
 - **obj** (Object, optional):  On which object the Attribute to search for is.
 - **attrype** (str, optional):  An attribute-type to search for. By default this
  is either `None` (normal Attributes) or `"nick"`.

### TypedObjectManager.get_by_alias
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L179)]

```python
get_by_alias(self, key=None, category=None)
```




### TypedObjectManager.get_by_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_by_attribute(self, *args, **kwargs)
```


 > Return objects having attributes with the given key, category, value,
 > strvalue or combination of those criteria.

### TypedObjectManager.get_by_nick
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L111)]

```python
get_by_nick(self, key=None, nick=None, category="inputline")
```


 > Get object based on its key or nick.

### TypedObjectManager.get_by_permission
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L176)]

```python
get_by_permission(self, key=None, category=None)
```




### TypedObjectManager.get_by_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_by_tag(self, *args, **kwargs)
```


 > Return objects having tags with a given key or category or
 > combination of the two.

#### Args:
 - **key** (str, optional):  Tag key. Not case sensitive.
 - **category** (str, optional):  Tag category. Not case sensitive.
 - **tagtype** (str or None, optional):  'type' of Tag, by default
  this is either `None` (a normal Tag), `alias` or
  `permission`.

### TypedObjectManager.get_dbref_range
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_dbref_range(self, *args, **kwargs)
```


 > Return all objects inside and including the
 > given boundaries.

### TypedObjectManager.get_id
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L39)]

```python
get_id(self, *args, **kwargs)
```


 > Find object with given dbref

### TypedObjectManager.get_nick
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L90)]

```python
get_nick(self, key=None, category=None, value=None, strvalue=None, \
    obj=None)
```




### TypedObjectManager.get_permission
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L150)]

```python
get_permission(self, key=None, category=None, obj=None)
```




### TypedObjectManager.get_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L117)]

```python
get_tag(self, key=None, category=None, obj=None, tagtype=None, \
    global_search=False)
```


 > Return Tag objects by key, by category, by object (it is
 > stored on) or with a combination of those criteria.

 > tagtype - one of None (normal tags), "alias" or "permission"
 > global_search - include all possible tags, not just tags on
  this object

### TypedObjectManager.object_totals
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L264)]

```python
object_totals(self)
```


 > Returns a dictionary with all the typeclasses active in-game
 > as well as the number of such objects defined (i.e. the number
 > of database object having that typeclass set on themselves).

### TypedObjectManager.typeclass_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
typeclass_search(self, *args, **kwargs)
```


 > Searches through all objects returning those which has a
 > certain typeclass. If location is set, limit search to objects
 > in that location.

 > typeclass - a typeclass class or a python path to a typeclass
 > include_children - return objects with given typeclass and all
  children inheriting from this typeclass.
 > include_parents - return objects with given typeclass and all
  parents to this typeclass
 > The include_children/parents keywords are mutually exclusive.





