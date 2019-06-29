
**Source:** [evennia/scripts/manager.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L0) | **[^up](evennia.scripts)**

-------------------

The custom manager for Scripts.

-------------------

**Module global variables**

- **VALIDATE_ITERATION**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Node
  - Q
- [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
  - [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
    - _**[ScriptDBManager](evennia.scripts.manager#scriptdbmanager)**_
      - _**[ScriptManager](evennia.scripts.manager#scriptmanager)**_
    - [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
      - _**[ScriptManager](evennia.scripts.manager#scriptmanager)**_

-------------------

*No functions found.*

-------------------

## ScriptDBManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L14)]


 *This Scriptmanager implements methods for searching*
 *and manipulating Scripts directly from the database.*

 *Evennia-specific search methods (will return Typeclasses or*
 *lists of Typeclasses, whereas Django-general methods will return*
 *Querysets or database objects).*

 *dbref (converter)*
 *get_id  (or dbref_search)*
 *get_dbref_range*
 *object_totals*
 *typeclass_search*
 *get_all_scripts_on_obj*
 *get_all_scripts*
 *delete_script*
 *remove_non_persistent*
 *validate*
 *script_search (equivalent to evennia.search_script)*
 *copy_script*


#### ScriptDBManager.db
 



### ScriptDBManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/db/models/manager.py#L26)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## ScriptManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L282)]


 *This Scriptmanager implements methods for searching*
 *and manipulating Scripts directly from the database.*

 *Evennia-specific search methods (will return Typeclasses or*
 *lists of Typeclasses, whereas Django-general methods will return*
 *Querysets or database objects).*

 *dbref (converter)*
 *get_id  (or dbref_search)*
 *get_dbref_range*
 *object_totals*
 *typeclass_search*
 *get_all_scripts_on_obj*
 *get_all_scripts*
 *delete_script*
 *remove_non_persistent*
 *validate*
 *script_search (equivalent to evennia.search_script)*
 *copy_script*


#### ScriptManager.db
 



### ScriptManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/db/models/manager.py#L26)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









