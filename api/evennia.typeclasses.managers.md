
**Source:** [evennia/typeclasses/managers.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L0) | **[^up](evennia.typeclasses)**

-------------------

> This implements the common managers that are used by the
> abstract models in dbobjects.py (and which are thus shared by
> all Attributes and TypedObjects).

-------------------

**Module functions**

- [returns_typeclass](evennia.typeclasses.managers#returns_typeclass)
- [returns_typeclass_list](evennia.typeclasses.managers#returns_typeclass_list)

-------------------

 **Module classes**

- Node
  - Q
- [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
  - _**[TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)**_
    - _**[TypeclassManager](evennia.typeclasses.managers#typeclassmanager)**_

_(classes found in this module are **bold**)_

-------------------

### returns_typeclass

```python
returns_typeclass(method=None)
```
**Source:** [evennia/typeclasses/managers.py#L30](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L30)

> Decorator: Returns a single match or None


### returns_typeclass_list

```python
returns_typeclass_list(method=None)
```
**Source:** [evennia/typeclasses/managers.py#L19](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L19)

> Decorator: Always returns a list, even
> if it is empty.



-------------------

## TypeclassManager

**Source:** [evennia/typeclasses/managers.py#L304](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L304)

> 





### TypeclassManager.all

```python
all(self, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L322](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L322)

> Overload method to return all matches, filtering for typeclass

### TypeclassManager.all_family

```python
all_family(self, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L358](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L358)

> Return all matches, allowing matches from all subclasses of
> the typeclass.

### TypeclassManager.create_tag

```python
create_tag(self, key=None, category=None, data=None, tagtype=None)
```
**Source:** [evennia/typeclasses/managers.py#L165](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L165)

> Create a new Tag of the base type associated with this typedobject.
> This makes sure to create case-insensitive tags. If the exact same
> tag configuration (key+category+tagtype) exists on the model, a
> new tag will not be created, but an old one returned.  A data
> keyword is not part of the uniqueness of the tag and setting one
> on an existing tag will overwrite the old data field.

### TypeclassManager.dbref

```python
dbref(self, dbref, reqhash=True)
```
**Source:** [evennia/typeclasses/managers.py#L197](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L197)

> Valid forms of dbref (database reference number)
> are either a string '#N' or an integer N.
> Output is the integer part.
> reqhash - require input to be on form "#N" to be
> identified as a dbref

### TypeclassManager.dbref_search

```python
dbref_search(self, dbref=None)
```
**Source:** [evennia/typeclasses/managers.py#L228](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L228)

> Alias to get_id

### TypeclassManager.filter

```python
filter(self, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L314](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L314)

> Overload of the standard filter function. This filter will
> limit itself to only the current typeclass.

### TypeclassManager.filter_family

```python
filter_family(self, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L347](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L347)

> Variation of filter that allows results both from typeclass
> and from subclasses of typeclass

### TypeclassManager.get

```python
get(self, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L306](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L306)

> Overload the standard get. This will limit itself to only
> return the current typeclass.

### TypeclassManager.get_alias

```python
get_alias(self, key=None, category=None, obj=None)
```
**Source:** [evennia/typeclasses/managers.py#L136](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L136)

> 

### TypeclassManager.get_attribute

```python
get_attribute(self, key=None, category=None, value=None, strvalue=None, obj=None, attrtype=None)
```
**Source:** [evennia/typeclasses/managers.py#L51](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L51)

> Return Attribute objects by key, by category, by value, by
> strvalue, by object (it is stored on) or with a combination of
> those criteria.
> 
> attrtype - one of None (normal Attributes) or "nick"

### TypeclassManager.get_by_alias

```python
get_by_alias(self, key=None, category=None)
```
**Source:** [evennia/typeclasses/managers.py#L162](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L162)

> 

### TypeclassManager.get_by_attribute

```python
get_by_attribute(self, *args, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)

> Return objects having attributes with the given key, category, value,
> strvalue or combination of those criteria.

### TypeclassManager.get_by_nick

```python
get_by_nick(self, key=None, nick=None, category="inputline")
```
**Source:** [evennia/typeclasses/managers.py#L94](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L94)

> Get object based on its key or nick.

### TypeclassManager.get_by_permission

```python
get_by_permission(self, key=None, category=None)
```
**Source:** [evennia/typeclasses/managers.py#L159](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L159)

> 

### TypeclassManager.get_by_tag

```python
get_by_tag(self, *args, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)

> Return objects having tags with a given key or category or
> combination of the two.
> 
> #### Args:
>  - **key** (str, optional):  Tag key. Not case sensitive.
>  - **category** (str, optional):  Tag category. Not case sensitive.
>  - **tagtype** (str or None, optional):  'type' of Tag, by default
>   this is either `None` (a normal Tag), `alias` or
>   `permission`.

### TypeclassManager.get_dbref_range

```python
get_dbref_range(self, *args, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)

> Return all objects inside and including the
> given boundaries.

### TypeclassManager.get_family

```python
get_family(self, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L337](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L337)

> Variation of get that not only returns the current
> typeclass but also all subclasses of that typeclass.

### TypeclassManager.get_id

```python
get_id(self, *args, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L34](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L34)

> Find object with given dbref

### TypeclassManager.get_nick

```python
get_nick(self, key=None, category=None, value=None, strvalue=None, obj=None)
```
**Source:** [evennia/typeclasses/managers.py#L73](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L73)

> 

### TypeclassManager.get_permission

```python
get_permission(self, key=None, category=None, obj=None)
```
**Source:** [evennia/typeclasses/managers.py#L133](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L133)

> 

### TypeclassManager.get_tag

```python
get_tag(self, key=None, category=None, obj=None, tagtype=None, global_search=False)
```
**Source:** [evennia/typeclasses/managers.py#L100](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L100)

> Return Tag objects by key, by category, by object (it is
> stored on) or with a combination of those criteria.
> 
> tagtype - one of None (normal tags), "alias" or "permission"
> global_search - include all possible tags, not just tags on
>   this object

### TypeclassManager.object_totals

```python
object_totals(self)
```
**Source:** [evennia/typeclasses/managers.py#L247](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L247)

> Returns a dictionary with all the typeclasses active in-game
> as well as the number of such objects defined (i.e. the number
> of database object having that typeclass set on themselves).

### TypeclassManager.typeclass_search

```python
typeclass_search(self, *args, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)

> Searches through all objects returning those which has a
> certain typeclass. If location is set, limit search to objects
> in that location.
> 
> typeclass - a typeclass class or a python path to a typeclass
> include_children - return objects with given typeclass and all
>   children inheriting from this typeclass.
> include_parents - return objects with given typeclass and all
>   parents to this typeclass
> The include_children/parents keywords are mutually exclusive.



-------------------

## TypedObjectManager

**Source:** [evennia/typeclasses/managers.py#L42](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L42)

> Common ObjectManager for all dbobjects.





### TypedObjectManager.create_tag

```python
create_tag(self, key=None, category=None, data=None, tagtype=None)
```
**Source:** [evennia/typeclasses/managers.py#L165](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L165)

> Create a new Tag of the base type associated with this typedobject.
> This makes sure to create case-insensitive tags. If the exact same
> tag configuration (key+category+tagtype) exists on the model, a
> new tag will not be created, but an old one returned.  A data
> keyword is not part of the uniqueness of the tag and setting one
> on an existing tag will overwrite the old data field.

### TypedObjectManager.dbref

```python
dbref(self, dbref, reqhash=True)
```
**Source:** [evennia/typeclasses/managers.py#L197](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L197)

> Valid forms of dbref (database reference number)
> are either a string '#N' or an integer N.
> Output is the integer part.
> reqhash - require input to be on form "#N" to be
> identified as a dbref

### TypedObjectManager.dbref_search

```python
dbref_search(self, dbref=None)
```
**Source:** [evennia/typeclasses/managers.py#L228](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L228)

> Alias to get_id

### TypedObjectManager.get_alias

```python
get_alias(self, key=None, category=None, obj=None)
```
**Source:** [evennia/typeclasses/managers.py#L136](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L136)

> 

### TypedObjectManager.get_attribute

```python
get_attribute(self, key=None, category=None, value=None, strvalue=None, obj=None, attrtype=None)
```
**Source:** [evennia/typeclasses/managers.py#L51](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L51)

> Return Attribute objects by key, by category, by value, by
> strvalue, by object (it is stored on) or with a combination of
> those criteria.
> 
> attrtype - one of None (normal Attributes) or "nick"

### TypedObjectManager.get_by_alias

```python
get_by_alias(self, key=None, category=None)
```
**Source:** [evennia/typeclasses/managers.py#L162](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L162)

> 

### TypedObjectManager.get_by_attribute

```python
get_by_attribute(self, *args, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)

> Return objects having attributes with the given key, category, value,
> strvalue or combination of those criteria.

### TypedObjectManager.get_by_nick

```python
get_by_nick(self, key=None, nick=None, category="inputline")
```
**Source:** [evennia/typeclasses/managers.py#L94](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L94)

> Get object based on its key or nick.

### TypedObjectManager.get_by_permission

```python
get_by_permission(self, key=None, category=None)
```
**Source:** [evennia/typeclasses/managers.py#L159](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L159)

> 

### TypedObjectManager.get_by_tag

```python
get_by_tag(self, *args, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)

> Return objects having tags with a given key or category or
> combination of the two.
> 
> #### Args:
>  - **key** (str, optional):  Tag key. Not case sensitive.
>  - **category** (str, optional):  Tag category. Not case sensitive.
>  - **tagtype** (str or None, optional):  'type' of Tag, by default
>   this is either `None` (a normal Tag), `alias` or
>   `permission`.

### TypedObjectManager.get_dbref_range

```python
get_dbref_range(self, *args, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)

> Return all objects inside and including the
> given boundaries.

### TypedObjectManager.get_id

```python
get_id(self, *args, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L34](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L34)

> Find object with given dbref

### TypedObjectManager.get_nick

```python
get_nick(self, key=None, category=None, value=None, strvalue=None, obj=None)
```
**Source:** [evennia/typeclasses/managers.py#L73](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L73)

> 

### TypedObjectManager.get_permission

```python
get_permission(self, key=None, category=None, obj=None)
```
**Source:** [evennia/typeclasses/managers.py#L133](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L133)

> 

### TypedObjectManager.get_tag

```python
get_tag(self, key=None, category=None, obj=None, tagtype=None, global_search=False)
```
**Source:** [evennia/typeclasses/managers.py#L100](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L100)

> Return Tag objects by key, by category, by object (it is
> stored on) or with a combination of those criteria.
> 
> tagtype - one of None (normal tags), "alias" or "permission"
> global_search - include all possible tags, not just tags on
>   this object

### TypedObjectManager.object_totals

```python
object_totals(self)
```
**Source:** [evennia/typeclasses/managers.py#L247](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L247)

> Returns a dictionary with all the typeclasses active in-game
> as well as the number of such objects defined (i.e. the number
> of database object having that typeclass set on themselves).

### TypedObjectManager.typeclass_search

```python
typeclass_search(self, *args, **kwargs)
```
**Source:** [evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)

> Searches through all objects returning those which has a
> certain typeclass. If location is set, limit search to objects
> in that location.
> 
> typeclass - a typeclass class or a python path to a typeclass
> include_children - return objects with given typeclass and all
>   children inheriting from this typeclass.
> include_parents - return objects with given typeclass and all
>   parents to this typeclass
> The include_children/parents keywords are mutually exclusive.





