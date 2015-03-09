
**Source:** [evennia/objects/manager.py#L0](https://github.com/evennia/evennia/blob/master/evennia/objects/manager.py#L0) | **[^up](evennia.objects)**

-------------------

Custom manager for Objects.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - chain
- Node
  - Q
- [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
  - [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
    - _**[ObjectDBManager](evennia.objects.manager#objectdbmanager)**_
      - _**[ObjectManager](evennia.objects.manager#objectmanager)**_
    - [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
      - _**[ObjectManager](evennia.objects.manager#objectmanager)**_

-------------------

*No functions found.*

-------------------

## ObjectDBManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/manager.py#L25)]


 > This ObjectManager implements methods for searching
 > and manipulating Objects directly from the database.

 > Evennia-specific search methods (will return Typeclasses or
 > lists of Typeclasses, whereas Django-general methods will return
 > Querysets or database objects).

 > dbref (converter)
 > get_id (alias: dbref_search)
 > get_dbref_range
 > object_totals
 > typeclass_search
 > get_object_with_player
 > get_objs_with_key_and_typeclass
 > get_objs_with_attr
 > get_objs_with_attr_match
 > get_objs_with_db_property
 > get_objs_with_db_property_match
 > get_objs_with_key_or_alias
 > get_contents
 > object_search (interface to many of the above methods,
  equivalent to evennia.search_object)
 > copy_object


#### ObjectDBManager.db
 







### ObjectDBManager.clear_all_sessids
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/manager.py#L405)]

```python
clear_all_sessids(self)
```


 > Clear the db_sessid field of all objects having also the db_player field
 > set.

### ObjectDBManager.copy_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/manager.py#L340)]

```python
copy_object(self, original_object, new_key=None, new_location=None, \
    new_home=None, new_permissions=None, new_locks=None, \
    new_aliases=None, new_destination=None)
```


 > Create and return a new object as a copy of the original object. All
 > will be identical to the original except for the arguments given
 > specifically to this method.

 > original_object (obj) - the object to make a copy from.
 > new_key (str) - name the copy differently from the original.
 > new_location (obj) - if not `None`, change the location.
 > new_home (obj) - if not `None`, change the Home.
 > new_aliases (list of strings) - if not `None`, change object aliases.
 > new_destination (obj) - if not `None`, change destination.

### ObjectDBManager.get_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_contents(self, *args, **kwargs)
```


 > Get all objects that has a location set to this one.

 > excludeobj - one or more object keys to exclude from the match

### ObjectDBManager.get_object_with_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L34)]

```python
get_object_with_player(self, *args, **kwargs)
```


 > Search for an object based on its player's name or dbref.
 > This search is sometimes initiated by appending an `*` to the
 > beginning of the search criterion (e.g. in local_and_global_search).
 > search_string:  (string) The name or dbref to search for.

### ObjectDBManager.get_objs_with_attr
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_objs_with_attr(self, *args, **kwargs)
```


 > Returns all objects having the given attribute_name defined at all.
 > Location should be a valid location object.

### ObjectDBManager.get_objs_with_attr_value
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_objs_with_attr_value(self, *args, **kwargs)
```


 > Returns all objects having the valid attrname set to the given value.

 > candidates - list of candidate objects to search
 > typeclasses - list of typeclass-path strings to restrict matches with

 > This uses the Attribute's PickledField to transparently search the database by matching
 > the internal representation. This is reasonably effective but since Attribute values
 > cannot be indexed, searching by Attribute key is to be preferred whenever possible.

### ObjectDBManager.get_objs_with_db_property
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_objs_with_db_property(self, *args, **kwargs)
```


 > Returns all objects having a given db field property.
 > property_name = search string
 > candidates - list of candidate objects to search

### ObjectDBManager.get_objs_with_db_property_value
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_objs_with_db_property_value(self, *args, **kwargs)
```


 > Returns all objects having a given db field property.
 > candidates - list of objects to search
 > typeclasses - list of typeclass-path strings to restrict matches with

### ObjectDBManager.get_objs_with_key_and_typeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_objs_with_key_and_typeclass(self, *args, **kwargs)
```


 > Returns objects based on simultaneous key and typeclass match.

### ObjectDBManager.get_objs_with_key_or_alias
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_objs_with_key_or_alias(self, *args, **kwargs)
```


 > Returns objects based on key or alias match. Will also do fuzzy
 > matching based on the `utils.string_partial_matching` function.
 > candidates - list of candidate objects to restrict on
 > typeclasses - list of typeclass path strings to restrict on

### ObjectDBManager.object_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
object_search(self, *args, **kwargs)
```


 > Search as an object globally or in a list of candidates and return
 > results. The result is always an Object. Always returns a list.

 > Arguments:
 > searchdata: (str or obj) The entity to match for. This is usually a
  key string but may also be an object itself. By default (if
  no `attribute_name` is set), this will search `object.key` and
  `object.aliases` in order. Can also be on the form #dbref,
  which will (if `exact=True`) be matched against primary key.
 > attribute_name: (str): Use this named ObjectAttribute to match
  searchdata against, instead of the defaults. If this is
  the name of a database field (with or without the `db_` prefix),
  that will be matched too.
 > typeclass (str or TypeClass): restrict matches to objects having this
  typeclass. This will help speed up global searches.
 > candidates (list obj ObjectDBs): If supplied, search will only be
  performed among the candidates in this list. A common list
  of candidates is the contents of the current location
  searched.
 > exact (bool): Match names/aliases exactly or partially. Partial
  matching matches the beginning of words in the names/aliases,
  using a matching routine to separate multiple matches in
  names with multiple components (so "bi sw" will match
  "Big sword"). Since this is more expensive than exact
  matching, it is recommended to be used together with the
  `objlist` keyword to limit the number of possibilities. This
  value has no meaning if searching for attributes/properties.

#### Returns:
 > A list of matching objects (or a list with one unique match)



-------------------

## ObjectManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/manager.py#L413)]





#### ObjectManager.db
 







### ObjectManager.clear_all_sessids
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/manager.py#L405)]

```python
clear_all_sessids(self)
```


 > Clear the db_sessid field of all objects having also the db_player field
 > set.

### ObjectManager.copy_object
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/manager.py#L340)]

```python
copy_object(self, original_object, new_key=None, new_location=None, \
    new_home=None, new_permissions=None, new_locks=None, \
    new_aliases=None, new_destination=None)
```


 > Create and return a new object as a copy of the original object. All
 > will be identical to the original except for the arguments given
 > specifically to this method.

 > original_object (obj) - the object to make a copy from.
 > new_key (str) - name the copy differently from the original.
 > new_location (obj) - if not `None`, change the location.
 > new_home (obj) - if not `None`, change the Home.
 > new_aliases (list of strings) - if not `None`, change object aliases.
 > new_destination (obj) - if not `None`, change destination.

### ObjectManager.get_contents
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_contents(self, *args, **kwargs)
```


 > Get all objects that has a location set to this one.

 > excludeobj - one or more object keys to exclude from the match

### ObjectManager.get_object_with_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L34)]

```python
get_object_with_player(self, *args, **kwargs)
```


 > Search for an object based on its player's name or dbref.
 > This search is sometimes initiated by appending an `*` to the
 > beginning of the search criterion (e.g. in local_and_global_search).
 > search_string:  (string) The name or dbref to search for.

### ObjectManager.get_objs_with_attr
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_objs_with_attr(self, *args, **kwargs)
```


 > Returns all objects having the given attribute_name defined at all.
 > Location should be a valid location object.

### ObjectManager.get_objs_with_attr_value
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_objs_with_attr_value(self, *args, **kwargs)
```


 > Returns all objects having the valid attrname set to the given value.

 > candidates - list of candidate objects to search
 > typeclasses - list of typeclass-path strings to restrict matches with

 > This uses the Attribute's PickledField to transparently search the database by matching
 > the internal representation. This is reasonably effective but since Attribute values
 > cannot be indexed, searching by Attribute key is to be preferred whenever possible.

### ObjectManager.get_objs_with_db_property
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_objs_with_db_property(self, *args, **kwargs)
```


 > Returns all objects having a given db field property.
 > property_name = search string
 > candidates - list of candidate objects to search

### ObjectManager.get_objs_with_db_property_value
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_objs_with_db_property_value(self, *args, **kwargs)
```


 > Returns all objects having a given db field property.
 > candidates - list of objects to search
 > typeclasses - list of typeclass-path strings to restrict matches with

### ObjectManager.get_objs_with_key_and_typeclass
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_objs_with_key_and_typeclass(self, *args, **kwargs)
```


 > Returns objects based on simultaneous key and typeclass match.

### ObjectManager.get_objs_with_key_or_alias
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
get_objs_with_key_or_alias(self, *args, **kwargs)
```


 > Returns objects based on key or alias match. Will also do fuzzy
 > matching based on the `utils.string_partial_matching` function.
 > candidates - list of candidate objects to restrict on
 > typeclasses - list of typeclass path strings to restrict on

### ObjectManager.object_search
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)]

```python
object_search(self, *args, **kwargs)
```


 > Search as an object globally or in a list of candidates and return
 > results. The result is always an Object. Always returns a list.

 > Arguments:
 > searchdata: (str or obj) The entity to match for. This is usually a
  key string but may also be an object itself. By default (if
  no `attribute_name` is set), this will search `object.key` and
  `object.aliases` in order. Can also be on the form #dbref,
  which will (if `exact=True`) be matched against primary key.
 > attribute_name: (str): Use this named ObjectAttribute to match
  searchdata against, instead of the defaults. If this is
  the name of a database field (with or without the `db_` prefix),
  that will be matched too.
 > typeclass (str or TypeClass): restrict matches to objects having this
  typeclass. This will help speed up global searches.
 > candidates (list obj ObjectDBs): If supplied, search will only be
  performed among the candidates in this list. A common list
  of candidates is the contents of the current location
  searched.
 > exact (bool): Match names/aliases exactly or partially. Partial
  matching matches the beginning of words in the names/aliases,
  using a matching routine to separate multiple matches in
  names with multiple components (so "bi sw" will match
  "Big sword"). Since this is more expensive than exact
  matching, it is recommended to be used together with the
  `objlist` keyword to limit the number of possibilities. This
  value has no meaning if searching for attributes/properties.

#### Returns:
 > A list of matching objects (or a list with one unique match)





