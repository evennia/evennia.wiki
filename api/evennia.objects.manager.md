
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

- object
  - int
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/manager.py#L24)]


 *This ObjectManager implements methods for searching*
 *and manipulating Objects directly from the database.*

 *Evennia-specific search methods (will return Typeclasses or*
 *lists of Typeclasses, whereas Django-general methods will return*
 *Querysets or database objects).*

 *dbref (converter)*
 *get_id (alias: dbref_search)*
 *get_dbref_range*
 *object_totals*
 *typeclass_search*
 *get_object_with_account*
 *get_objs_with_key_and_typeclass*
 *get_objs_with_attr*
 *get_objs_with_attr_match*
 *get_objs_with_db_property*
 *get_objs_with_db_property_match*
 *get_objs_with_key_or_alias*
 *get_contents*
 *object_search (interface to many of the above methods,*
  equivalent to evennia.search_object)
 *copy_object*


#### ObjectDBManager.db
 



### ObjectDBManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/db/models/manager.py#L26)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## ObjectManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/objects/manager.py#L522)]


 *This ObjectManager implements methods for searching*
 *and manipulating Objects directly from the database.*

 *Evennia-specific search methods (will return Typeclasses or*
 *lists of Typeclasses, whereas Django-general methods will return*
 *Querysets or database objects).*

 *dbref (converter)*
 *get_id (alias: dbref_search)*
 *get_dbref_range*
 *object_totals*
 *typeclass_search*
 *get_object_with_account*
 *get_objs_with_key_and_typeclass*
 *get_objs_with_attr*
 *get_objs_with_attr_match*
 *get_objs_with_db_property*
 *get_objs_with_db_property_match*
 *get_objs_with_key_or_alias*
 *get_contents*
 *object_search (interface to many of the above methods,*
  equivalent to evennia.search_object)
 *copy_object*


#### ObjectManager.db
 



### ObjectManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/db/models/manager.py#L26)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









