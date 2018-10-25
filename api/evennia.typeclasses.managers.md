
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

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Model
  - [Tag](evennia.typeclasses.tags#tag)
- Node
  - Q
- [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
  - _**[TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)**_
    - _**[TypeclassManager](evennia.typeclasses.managers#typeclassmanager)**_
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [Attribute](evennia.typeclasses.attributes#attribute)

-------------------

*No functions found.*

-------------------

## TypeclassManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L507)]


 *Manager for the typeclasses. The main purpose of this manager is*
 *to limit database queries to the given typeclass despite all*
 *typeclasses technically being defined in the same core database*
 *model.*


#### TypeclassManager.db
 



### TypeclassManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2.7/local/lib/python2.7/site-packages/django/db/models/manager.py#L29)]

```python
__init__(self)
```








### TypeclassManager.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L608)]

```python
all(self)
```


 *Overload method to return all matches, filtering for typeclass.*

#### Returns:
 - **objects** (queryset):  The objects found.

### TypeclassManager.all_family
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L746)]

```python
all_family(self)
```


 *Return all matches, allowing matches from all subclasses of*
 *the typeclass.*

#### Returns:
 - **objects** (list):  The objects found.

### TypeclassManager.annotate
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L656)]

```python
annotate(self, *args, **kwargs)
```


 *Overload annotate method to filter on typeclass before annotating.*
#### Args:
  *args (any): Positional arguments passed along to queryset annotate method.
  **kwargs (any): Keyword arguments passed along to queryset annotate method.

#### Returns:
  Annotated queryset.

### TypeclassManager.count
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L646)]

```python
count(self)
```


 *Overload method to return number of matches, filtering for typeclass.*

#### Returns:
  integer : Number of objects found.

### TypeclassManager.create_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L311)]

```python
create_tag(self, key=None, category=None, data=None, tagtype=None)
```


 *Create a new Tag of the base type associated with this*
 *object.  This makes sure to create case-insensitive tags.*
 *If the exact same tag configuration (key+category+tagtype+dbmodel)*
 *exists on the model, a new tag will not be created, but an old*
 *one returned.*


#### Args:
 - **key** (str, optional):  Tag key. Not case sensitive.
 - **category** (str, optional):  Tag category. Not case sensitive.
 - **data** (str, optional):  Extra information about the tag.
 - **tagtype** (str or None, optional):  'type' of Tag, by default
  this is either `None` (a normal Tag), `alias` or
  `permission`.
#### Notes:
The `data` field is not part of the uniqueness of the tag:
Setting `data` on an existing tag will overwrite the old
data field. It is intended only as a way to carry
information about the tag (like a help text), not to carry
any information about the tagged objects themselves.

### TypeclassManager.dbref
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L361)]

```python
dbref(self, dbref, reqhash=True)
```


 *Determing if input is a valid dbref.*

#### Args:
 - **dbref** (str or int):  A possible dbref.
 - **reqhash** (bool, optional):  If the "#" is required for this
  to be considered a valid hash.

#### Returns:
 - **dbref** (int or None):  The integer part of the dbref.

#### Notes:
Valid forms of dbref (database reference number) are
either a string '#N' or an integer N.

### TypeclassManager.dbref_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L407)]

```python
dbref_search(self, dbref)
```


 *Alias to get_id.*

#### Args:
 - **dbref** (str or int):  The id to search for.

#### Returns:
 - **object** (TypedObject):  The matched object.

### TypeclassManager.filter
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L590)]

```python
filter(self, *args, **kwargs)
```


 *Overload of the standard filter function. This filter will*
 *limit itself to only the current typeclass.*

#### Args:
 - **args** (any):  These are passed on as arguments to the default
  django filter method.
#### Kwargs:
 - **kwargs** (any):  These are passed on as normal arguments
  to the default django filter method.
#### Returns:
 - **objects** (queryset):  The objects found.

### TypeclassManager.filter_family
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L725)]

```python
filter_family(self, *args, **kwargs)
```


 *Variation of filter that allows results both from typeclass*
 *and from subclasses of typeclass*

#### Args:
 - **args** (any):  These are passed on as arguments to the default
  django filter method.
#### Kwargs:
 - **kwargs** (any):  These are passed on as normal arguments
  to the default django filter method.
#### Returns:
 - **objects** (list):  The objects found.

### TypeclassManager.first
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L618)]

```python
first(self)
```


 *Overload method to return first match, filtering for typeclass.*

#### Returns:
 - **object** (object):  The object found.

#### Raises:
 - **ObjectNotFound**:  The exact name of this exception depends
  on the model base used.

### TypeclassManager.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L568)]

```python
get(self, *args, **kwargs)
```


 *Overload the standard get. This will limit itself to only*
 *return the current typeclass.*

#### Args:
 - **args** (any):  These are passed on as arguments to the default
  django get method.
#### Kwargs:
 - **kwargs** (any):  These are passed on as normal arguments
  to the default django get method
#### Returns:
 - **object** (object):  The object found.

#### Raises:
 - **ObjectNotFound**:  The exact name of this exception depends
  on the model base used.

### TypeclassManager.get_alias
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L215)]

```python
get_alias(self, key=None, category=None, obj=None)
```


 *Get an alias from the database.*

#### Args:
 - **key** (str, optional):  The permission's identifier.
 - **category** (str, optional):  The permission's category.
 - **obj** (object, optional):  The object on which this Tag is set.

#### Returns:
 - **alias** (list):  Alias objects.

### TypeclassManager.get_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L30)]

```python
get_attribute(self, key=None, category=None, value=None, strvalue=None, \
    obj=None, attrtype=None)
```


 *Return Attribute objects by key, by category, by value, by*
 *strvalue, by object (it is stored on) or with a combination of*
 *those criteria.*

 *Attrs:*
 - **key** (str, optional):  The attribute's key to search for
 - **category** (str, optional):  The category of the attribute(s)
  to search for.
 - **value** (str, optional):  The attribute value to search for.
  Note that this is not a very efficient operation since it
  will query for a pickled entity. Mutually exclusive to
  `strvalue`.
 - **strvalue** (str, optional):  The str-value to search for.
  Most Attributes will not have strvalue set. This is
  mutually exclusive to the `value` keyword and will take
  precedence if given.
 - **obj** (Object, optional):  On which object the Attribute to
  search for is.
 - **attrype** (str, optional):  An attribute-type to search for.
  By default this is either `None` (normal Attributes) or
  `"nick"`.

#### Returns:
 - **attributes** (list):  The matching Attributes.

### TypeclassManager.get_by_alias
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L298)]

```python
get_by_alias(self, key=None, category=None)
```


 *Return objects having aliases with a given key or category or*
 *combination of the two.*

#### Args:
 - **key** (str, optional):  Alias key. Not case sensitive.
 - **category** (str, optional):  Alias category. Not case sensitive.
#### Returns:
 - **objects** (list):  Objects with matching alias.

### TypeclassManager.get_by_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L96)]

```python
get_by_attribute(self, key=None, category=None, value=None, strvalue=None, \
    attrtype=None)
```


 *Return objects having attributes with the given key, category,*
 *value, strvalue or combination of those criteria.*

#### Args:
 - **key** (str, optional):  The attribute's key to search for
 - **category** (str, optional):  The category of the attribute
  to search for.
 - **value** (str, optional):  The attribute value to search for.
  Note that this is not a very efficient operation since it
  will query for a pickled entity. Mutually exclusive to
  `strvalue`.
 - **strvalue** (str, optional):  The str-value to search for.
  Most Attributes will not have strvalue set. This is
  mutually exclusive to the `value` keyword and will take
  precedence if given.
 - **attrype** (str, optional):  An attribute-type to search for.
  By default this is either `None` (normal Attributes) or
  `"nick"`.

#### Returns:
 - **obj** (list):  Objects having the matching Attributes.

### TypeclassManager.get_by_nick
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L134)]

```python
get_by_nick(self, key=None, nick=None, category="inputline")
```


 *Get object based on its key or nick.*

#### Args:
 - **key** (str, optional):  The attribute's key to search for
 - **nick** (str, optional):  The nickname to search for
 - **category** (str, optional):  The category of the nick
  to search for.

#### Returns:
 - **obj** (list):  Objects having the matching Nicks.

### TypeclassManager.get_by_permission
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L285)]

```python
get_by_permission(self, key=None, category=None)
```


 *Return objects having permissions with a given key or category or*
 *combination of the two.*

#### Args:
 - **key** (str, optional):  Permissions key. Not case sensitive.
 - **category** (str, optional):  Permission category. Not case sensitive.
#### Returns:
 - **objects** (list):  Objects with matching permission.

### TypeclassManager.get_by_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L230)]

```python
get_by_tag(self, key=None, category=None, tagtype=None)
```


 *Return objects having tags with a given key or category or combination of the two.*
 *Also accepts multiple tags/category/tagtype*

#### Args:
 - **key** (str or list, optional):  Tag key or list of keys. Not case sensitive.
 - **category** (str or list, optional):  Tag category. Not case sensitive. If `key` is
  a list, a single category can either apply to all keys in that list or this
  must be a list matching the `key` list element by element. If no `key` is given,
  all objects with tags of this category are returned.
 - **tagtype** (str, optional):  'type' of Tag, by default
  this is either `None` (a normal Tag), `alias` or
  `permission`. This always apply to all queried tags.

#### Returns:
 - **objects** (list):  Objects with matching tag.

#### Raises:
 - **IndexError**:  If `key` and `category` are both lists and `category` is shorter
  than `key`.

### TypeclassManager.get_dbref_range
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L420)]

```python
get_dbref_range(self, min_dbref=None, max_dbref=None)
```


 *Get objects within a certain range of dbrefs.*

#### Args:
 - **min_dbref** (int):  Start of dbref range.
 - **max_dbref** (int):  End of dbref range (inclusive)

#### Returns:
 - **objects** (list):  TypedObjects with dbrefs within
  the given dbref ranges.

### TypeclassManager.get_family
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L704)]

```python
get_family(self, **kwargs)
```


 *Variation of get that not only returns the current typeclass*
 *but also all subclasses of that typeclass.*

#### Kwargs:
 - **kwargs** (any):  These are passed on as normal arguments
  to the default django get method.
#### Returns:
 - **objects** (list):  The objects found.

#### Raises:
 - **ObjectNotFound**:  The exact name of this exception depends
  on the model base used.

### TypeclassManager.get_id
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L389)]

```python
get_id(self, dbref)
```


 *Find object with given dbref.*

#### Args:
 - **dbref** (str or int):  The id to search for.

#### Returns:
 - **object** (TypedObject):  The matched object.

### TypeclassManager.get_nick
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L75)]

```python
get_nick(self, key=None, category=None, value=None, strvalue=None, \
    obj=None)
```


 *Get a nick, in parallel to `get_attribute`.*

 *Attrs:*
 - **key** (str, optional):  The nicks's key to search for
 - **category** (str, optional):  The category of the nicks(s) to search for.
 - **value** (str, optional):  The attribute value to search for. Note that this
  is not a very efficient operation since it will query for a pickled
  entity. Mutually exclusive to `strvalue`.
 - **strvalue** (str, optional):  The str-value to search for. Most Attributes
  will not have strvalue set. This is mutually exclusive to the `value`
  keyword and will take precedence if given.
 - **obj** (Object, optional):  On which object the Attribute to search for is.

#### Returns:
 - **nicks** (list):  The matching Nicks.

### TypeclassManager.get_permission
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L200)]

```python
get_permission(self, key=None, category=None, obj=None)
```


 *Get a permission from the database.*

#### Args:
 - **key** (str, optional):  The permission's identifier.
 - **category** (str, optional):  The permission's category.
 - **obj** (object, optional):  The object on which this Tag is set.

#### Returns:
 - **permission** (list):  Permission objects.

### TypeclassManager.get_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L153)]

```python
get_tag(self, key=None, category=None, obj=None, tagtype=None, \
    global_search=False)
```


 *Return Tag objects by key, by category, by object (it is*
 *stored on) or with a combination of those criteria.*

 *Attrs:*
 - **key** (str, optional):  The Tag's key to search for
 - **category** (str, optional):  The Tag of the attribute(s)
  to search for.
 - **obj** (Object, optional):  On which object the Tag to
  search for is.
 - **tagtype** (str, optional):  One of None (normal tags),
  "alias" or "permission"
 - **global_search** (bool, optional):  Include all possible tags,
  not just tags on this object

#### Returns:
 - **tag** (list):  The matching Tags.

### TypeclassManager.last
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L632)]

```python
last(self)
```


 *Overload method to return last match, filtering for typeclass.*

#### Returns:
 - **object** (object):  The object found.

#### Raises:
 - **ObjectNotFound**:  The exact name of this exception depends
  on the model base used.

### TypeclassManager.object_totals
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L440)]

```python
object_totals(self)
```


 *Get info about database statistics.*

#### Returns:
 - **census** (dict):  A dictionary `{typeclass_path: number, ...}` with
  all the typeclasses active in-game as well as the number
  of such objects defined (i.e. the number of database
  object having that typeclass set on themselves).

### TypeclassManager.smart_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L517)]

```python
smart_search(self, query)
```


 *Search by supplying a string with optional extra search criteria to aid the query.*

#### Args:
 - **query** (str):  A search criteria that accepts extra search criteria on the

  following forms: [key|alias|#dbref...] [tag==<tagstr>[:category]...] [attr==<key>:<value>:category...]
  "                !=             "               !=      "
#### Returns:
 - **matches** (queryset):  A queryset result matching all queries exactly. If wanting to use spaces or
==, != in tags or attributes, enclose them in quotes.

#### Note:
The flexibility of this method is limited by the input line format. Tag/attribute
matching only works for matching primitives.  For even more complex queries, such as
'in' operations or object field matching, use the full django query language.

### TypeclassManager.typeclass_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L458)]

```python
typeclass_search(self, typeclass, include_children=False, \
    include_parents=False)
```


 *Searches through all objects returning those which has a*
 *certain typeclass. If location is set, limit search to objects*
 *in that location.*

#### Args:
 - **typeclass** (str or class):  A typeclass class or a python path to a typeclass.
 - **include_children** (bool, optional):  Return objects with
  given typeclass *and* all children inheriting from this
  typeclass. Mutuall exclusive to `include_parents`.
 - **include_parents** (bool, optional):  Return objects with
  given typeclass *and* all parents to this typeclass.
  Mutually exclusive to `include_children`.

#### Returns:
 - **objects** (list):  The objects found with the given typeclasses.

### TypeclassManager.values
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L668)]

```python
values(self, *args, **kwargs)
```


 *Overload values method to filter on typeclass first.*
#### Args:
  *args (any): Positional arguments passed along to values method.
  **kwargs (any): Keyword arguments passed along to values method.

#### Returns:
  Queryset of values dictionaries, just filtered by typeclass first.

### TypeclassManager.values_list
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L680)]

```python
values_list(self, *args, **kwargs)
```


 *Overload values method to filter on typeclass first.*
#### Args:
  *args (any): Positional arguments passed along to values_list method.
  **kwargs (any): Keyword arguments passed along to values_list method.

#### Returns:
  Queryset of value_list tuples, just filtered by typeclass first.



-------------------

## TypedObjectManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L21)]


 *Common ObjectManager for all dbobjects.*


#### TypedObjectManager.db
 



### TypedObjectManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2.7/local/lib/python2.7/site-packages/django/db/models/manager.py#L29)]

```python
__init__(self)
```








### TypedObjectManager.create_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L311)]

```python
create_tag(self, key=None, category=None, data=None, tagtype=None)
```


 *Create a new Tag of the base type associated with this*
 *object.  This makes sure to create case-insensitive tags.*
 *If the exact same tag configuration (key+category+tagtype+dbmodel)*
 *exists on the model, a new tag will not be created, but an old*
 *one returned.*


#### Args:
 - **key** (str, optional):  Tag key. Not case sensitive.
 - **category** (str, optional):  Tag category. Not case sensitive.
 - **data** (str, optional):  Extra information about the tag.
 - **tagtype** (str or None, optional):  'type' of Tag, by default
  this is either `None` (a normal Tag), `alias` or
  `permission`.
#### Notes:
The `data` field is not part of the uniqueness of the tag:
Setting `data` on an existing tag will overwrite the old
data field. It is intended only as a way to carry
information about the tag (like a help text), not to carry
any information about the tagged objects themselves.

### TypedObjectManager.dbref
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L361)]

```python
dbref(self, dbref, reqhash=True)
```


 *Determing if input is a valid dbref.*

#### Args:
 - **dbref** (str or int):  A possible dbref.
 - **reqhash** (bool, optional):  If the "#" is required for this
  to be considered a valid hash.

#### Returns:
 - **dbref** (int or None):  The integer part of the dbref.

#### Notes:
Valid forms of dbref (database reference number) are
either a string '#N' or an integer N.

### TypedObjectManager.dbref_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L407)]

```python
dbref_search(self, dbref)
```


 *Alias to get_id.*

#### Args:
 - **dbref** (str or int):  The id to search for.

#### Returns:
 - **object** (TypedObject):  The matched object.

### TypedObjectManager.get_alias
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L215)]

```python
get_alias(self, key=None, category=None, obj=None)
```


 *Get an alias from the database.*

#### Args:
 - **key** (str, optional):  The permission's identifier.
 - **category** (str, optional):  The permission's category.
 - **obj** (object, optional):  The object on which this Tag is set.

#### Returns:
 - **alias** (list):  Alias objects.

### TypedObjectManager.get_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L30)]

```python
get_attribute(self, key=None, category=None, value=None, strvalue=None, \
    obj=None, attrtype=None)
```


 *Return Attribute objects by key, by category, by value, by*
 *strvalue, by object (it is stored on) or with a combination of*
 *those criteria.*

 *Attrs:*
 - **key** (str, optional):  The attribute's key to search for
 - **category** (str, optional):  The category of the attribute(s)
  to search for.
 - **value** (str, optional):  The attribute value to search for.
  Note that this is not a very efficient operation since it
  will query for a pickled entity. Mutually exclusive to
  `strvalue`.
 - **strvalue** (str, optional):  The str-value to search for.
  Most Attributes will not have strvalue set. This is
  mutually exclusive to the `value` keyword and will take
  precedence if given.
 - **obj** (Object, optional):  On which object the Attribute to
  search for is.
 - **attrype** (str, optional):  An attribute-type to search for.
  By default this is either `None` (normal Attributes) or
  `"nick"`.

#### Returns:
 - **attributes** (list):  The matching Attributes.

### TypedObjectManager.get_by_alias
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L298)]

```python
get_by_alias(self, key=None, category=None)
```


 *Return objects having aliases with a given key or category or*
 *combination of the two.*

#### Args:
 - **key** (str, optional):  Alias key. Not case sensitive.
 - **category** (str, optional):  Alias category. Not case sensitive.
#### Returns:
 - **objects** (list):  Objects with matching alias.

### TypedObjectManager.get_by_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L96)]

```python
get_by_attribute(self, key=None, category=None, value=None, strvalue=None, \
    attrtype=None)
```


 *Return objects having attributes with the given key, category,*
 *value, strvalue or combination of those criteria.*

#### Args:
 - **key** (str, optional):  The attribute's key to search for
 - **category** (str, optional):  The category of the attribute
  to search for.
 - **value** (str, optional):  The attribute value to search for.
  Note that this is not a very efficient operation since it
  will query for a pickled entity. Mutually exclusive to
  `strvalue`.
 - **strvalue** (str, optional):  The str-value to search for.
  Most Attributes will not have strvalue set. This is
  mutually exclusive to the `value` keyword and will take
  precedence if given.
 - **attrype** (str, optional):  An attribute-type to search for.
  By default this is either `None` (normal Attributes) or
  `"nick"`.

#### Returns:
 - **obj** (list):  Objects having the matching Attributes.

### TypedObjectManager.get_by_nick
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L134)]

```python
get_by_nick(self, key=None, nick=None, category="inputline")
```


 *Get object based on its key or nick.*

#### Args:
 - **key** (str, optional):  The attribute's key to search for
 - **nick** (str, optional):  The nickname to search for
 - **category** (str, optional):  The category of the nick
  to search for.

#### Returns:
 - **obj** (list):  Objects having the matching Nicks.

### TypedObjectManager.get_by_permission
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L285)]

```python
get_by_permission(self, key=None, category=None)
```


 *Return objects having permissions with a given key or category or*
 *combination of the two.*

#### Args:
 - **key** (str, optional):  Permissions key. Not case sensitive.
 - **category** (str, optional):  Permission category. Not case sensitive.
#### Returns:
 - **objects** (list):  Objects with matching permission.

### TypedObjectManager.get_by_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L230)]

```python
get_by_tag(self, key=None, category=None, tagtype=None)
```


 *Return objects having tags with a given key or category or combination of the two.*
 *Also accepts multiple tags/category/tagtype*

#### Args:
 - **key** (str or list, optional):  Tag key or list of keys. Not case sensitive.
 - **category** (str or list, optional):  Tag category. Not case sensitive. If `key` is
  a list, a single category can either apply to all keys in that list or this
  must be a list matching the `key` list element by element. If no `key` is given,
  all objects with tags of this category are returned.
 - **tagtype** (str, optional):  'type' of Tag, by default
  this is either `None` (a normal Tag), `alias` or
  `permission`. This always apply to all queried tags.

#### Returns:
 - **objects** (list):  Objects with matching tag.

#### Raises:
 - **IndexError**:  If `key` and `category` are both lists and `category` is shorter
  than `key`.

### TypedObjectManager.get_dbref_range
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L420)]

```python
get_dbref_range(self, min_dbref=None, max_dbref=None)
```


 *Get objects within a certain range of dbrefs.*

#### Args:
 - **min_dbref** (int):  Start of dbref range.
 - **max_dbref** (int):  End of dbref range (inclusive)

#### Returns:
 - **objects** (list):  TypedObjects with dbrefs within
  the given dbref ranges.

### TypedObjectManager.get_id
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L389)]

```python
get_id(self, dbref)
```


 *Find object with given dbref.*

#### Args:
 - **dbref** (str or int):  The id to search for.

#### Returns:
 - **object** (TypedObject):  The matched object.

### TypedObjectManager.get_nick
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L75)]

```python
get_nick(self, key=None, category=None, value=None, strvalue=None, \
    obj=None)
```


 *Get a nick, in parallel to `get_attribute`.*

 *Attrs:*
 - **key** (str, optional):  The nicks's key to search for
 - **category** (str, optional):  The category of the nicks(s) to search for.
 - **value** (str, optional):  The attribute value to search for. Note that this
  is not a very efficient operation since it will query for a pickled
  entity. Mutually exclusive to `strvalue`.
 - **strvalue** (str, optional):  The str-value to search for. Most Attributes
  will not have strvalue set. This is mutually exclusive to the `value`
  keyword and will take precedence if given.
 - **obj** (Object, optional):  On which object the Attribute to search for is.

#### Returns:
 - **nicks** (list):  The matching Nicks.

### TypedObjectManager.get_permission
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L200)]

```python
get_permission(self, key=None, category=None, obj=None)
```


 *Get a permission from the database.*

#### Args:
 - **key** (str, optional):  The permission's identifier.
 - **category** (str, optional):  The permission's category.
 - **obj** (object, optional):  The object on which this Tag is set.

#### Returns:
 - **permission** (list):  Permission objects.

### TypedObjectManager.get_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L153)]

```python
get_tag(self, key=None, category=None, obj=None, tagtype=None, \
    global_search=False)
```


 *Return Tag objects by key, by category, by object (it is*
 *stored on) or with a combination of those criteria.*

 *Attrs:*
 - **key** (str, optional):  The Tag's key to search for
 - **category** (str, optional):  The Tag of the attribute(s)
  to search for.
 - **obj** (Object, optional):  On which object the Tag to
  search for is.
 - **tagtype** (str, optional):  One of None (normal tags),
  "alias" or "permission"
 - **global_search** (bool, optional):  Include all possible tags,
  not just tags on this object

#### Returns:
 - **tag** (list):  The matching Tags.

### TypedObjectManager.object_totals
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L440)]

```python
object_totals(self)
```


 *Get info about database statistics.*

#### Returns:
 - **census** (dict):  A dictionary `{typeclass_path: number, ...}` with
  all the typeclasses active in-game as well as the number
  of such objects defined (i.e. the number of database
  object having that typeclass set on themselves).

### TypedObjectManager.typeclass_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L458)]

```python
typeclass_search(self, typeclass, include_children=False, \
    include_parents=False)
```


 *Searches through all objects returning those which has a*
 *certain typeclass. If location is set, limit search to objects*
 *in that location.*

#### Args:
 - **typeclass** (str or class):  A typeclass class or a python path to a typeclass.
 - **include_children** (bool, optional):  Return objects with
  given typeclass *and* all children inheriting from this
  typeclass. Mutuall exclusive to `include_parents`.
 - **include_parents** (bool, optional):  Return objects with
  given typeclass *and* all parents to this typeclass.
  Mutually exclusive to `include_children`.

#### Returns:
 - **objects** (list):  The objects found with the given typeclasses.





