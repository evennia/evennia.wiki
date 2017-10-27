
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


 > This Scriptmanager implements methods for searching
 > and manipulating Scripts directly from the database.

 > Evennia-specific search methods (will return Typeclasses or
 > lists of Typeclasses, whereas Django-general methods will return
 > Querysets or database objects).

 > dbref (converter)
 > get_id  (or dbref_search)
 > get_dbref_range
 > object_totals
 > typeclass_search
 > get_all_scripts_on_obj
 > get_all_scripts
 > delete_script
 > remove_non_persistent
 > validate
 > script_search (equivalent to evennia.search_script)
 > copy_script


#### ScriptDBManager.db
 



### ScriptDBManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/db/models/manager.py#L29)]

```python
__init__(self)
```








### ScriptDBManager.copy_script
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L256)]

```python
copy_script(self, original_script, new_key=None, new_obj=None, \
    new_locks=None)
```


 > Make an identical copy of the original_script.

#### Args:
 - **original_script** (Script):  The Script to copy.
 - **new_key** (str, optional):  Rename the copy.
 - **new_obj** (Object, optional):  Place copy on different Object.
 - **new_locks** (str, optional):  Give copy different locks from
  the original.

#### Returns:
 - **script_copy** (Script):  A new Script instance, copied from
  the original.

### ScriptDBManager.delete_script
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L93)]

```python
delete_script(self, dbref)
```


 > This stops and deletes a specific script directly from the
 > script database.

#### Args:
 - **dbref** (int):  Database unique id.

#### Notes:
This might be needed for global scripts not tied to a
specific game object

### ScriptDBManager.get_all_scripts
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L70)]

```python
get_all_scripts(self, key=None)
```


 > Get all scripts in the database.

#### Args:
 - **key** (str, optional):  Restrict result to only those
  with matching key or dbref.

#### Returns:
 - **scripts** (list):  All scripts found, or those matching `key`.

### ScriptDBManager.get_all_scripts_on_obj
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L38)]

```python
get_all_scripts_on_obj(self, obj, key=None)
```


 > Find all Scripts related to a particular object.

#### Args:
 - **obj** (Object):  Object whose Scripts we are looking for.
 - **key** (str, optional):  Script identifier - can be given as a
  dbref or name string. If given, only scripts matching the
  key on the object will be returned.
#### Returns:
 - **matches** (list):  Matching scripts.

### ScriptDBManager.remove_non_persistent
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L110)]

```python
remove_non_persistent(self, obj=None)
```


 > This cleans up the script database of all non-persistent
 > scripts. It is called every time the server restarts.

#### Args:
 - **obj** (Object, optional):  Only remove non-persistent scripts
  assigned to this object.

### ScriptDBManager.search_script
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L217)]

```python
search_script(self, ostring, obj=None, only_timed=False, typeclass=None)
```


 > Search for a particular script.

#### Args:
 - **ostring** (str):  Search criterion - a script dbef or key.
 - **obj** (Object, optional):  Limit search to scripts defined on
  this object
 - **only_timed** (bool):  Limit search only to scripts that run
  on a timer.
 - **typeclass** (class or str):  Typeclass or path to typeclass.

### ScriptDBManager.search_script
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L217)]

```python
search_script(self, ostring, obj=None, only_timed=False, typeclass=None)
```


 > Search for a particular script.

#### Args:
 - **ostring** (str):  Search criterion - a script dbef or key.
 - **obj** (Object, optional):  Limit search to scripts defined on
  this object
 - **only_timed** (bool):  Limit search only to scripts that run
  on a timer.
 - **typeclass** (class or str):  Typeclass or path to typeclass.

### ScriptDBManager.validate
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L133)]

```python
validate(self, scripts=None, obj=None, key=None, dbref=None, \
    init_mode=None)
```


 > This will step through the script database and make sure
 > all objects run scripts that are still valid in the context
 > they are in. This is called by the game engine at regular
 > intervals but can also be initiated by player scripts.

 > Only one of the arguments are supposed to be supplied
 > at a time, since they are exclusive to each other.

#### Args:
 - **scripts** (list, optional):  A list of script objects to
  validate.
 - **obj** (Object, optional):  Validate only scripts defined on
  this object.
 - **key** (str):  Validate only scripts with this key.
 - **dbref** (int):  Validate only the single script with this
  particular id.
 - **init_mode** (str, optional):  This is used during server
  upstart and can have three values:
  - `None` (no init mode). Called during run.
  - `"reset"` - server reboot. Kill non-persistent scripts
  - `"reload"` - server reload. Keep non-persistent scripts.
#### Returns:
nr_started, nr_stopped (tuple): Statistics on how many objects
  where started and stopped.

#### Notes:
This method also makes sure start any scripts it validates
which should be harmless, since already-active scripts have
the property 'is_running' set and will be skipped.



-------------------

## ScriptManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L282)]





#### ScriptManager.db
 



### ScriptManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/db/models/manager.py#L29)]

```python
__init__(self)
```








### ScriptManager.copy_script
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L256)]

```python
copy_script(self, original_script, new_key=None, new_obj=None, \
    new_locks=None)
```


 > Make an identical copy of the original_script.

#### Args:
 - **original_script** (Script):  The Script to copy.
 - **new_key** (str, optional):  Rename the copy.
 - **new_obj** (Object, optional):  Place copy on different Object.
 - **new_locks** (str, optional):  Give copy different locks from
  the original.

#### Returns:
 - **script_copy** (Script):  A new Script instance, copied from
  the original.

### ScriptManager.delete_script
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L93)]

```python
delete_script(self, dbref)
```


 > This stops and deletes a specific script directly from the
 > script database.

#### Args:
 - **dbref** (int):  Database unique id.

#### Notes:
This might be needed for global scripts not tied to a
specific game object

### ScriptManager.get_all_scripts
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L70)]

```python
get_all_scripts(self, key=None)
```


 > Get all scripts in the database.

#### Args:
 - **key** (str, optional):  Restrict result to only those
  with matching key or dbref.

#### Returns:
 - **scripts** (list):  All scripts found, or those matching `key`.

### ScriptManager.get_all_scripts_on_obj
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L38)]

```python
get_all_scripts_on_obj(self, obj, key=None)
```


 > Find all Scripts related to a particular object.

#### Args:
 - **obj** (Object):  Object whose Scripts we are looking for.
 - **key** (str, optional):  Script identifier - can be given as a
  dbref or name string. If given, only scripts matching the
  key on the object will be returned.
#### Returns:
 - **matches** (list):  Matching scripts.

### ScriptManager.remove_non_persistent
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L110)]

```python
remove_non_persistent(self, obj=None)
```


 > This cleans up the script database of all non-persistent
 > scripts. It is called every time the server restarts.

#### Args:
 - **obj** (Object, optional):  Only remove non-persistent scripts
  assigned to this object.

### ScriptManager.search_script
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L217)]

```python
search_script(self, ostring, obj=None, only_timed=False, typeclass=None)
```


 > Search for a particular script.

#### Args:
 - **ostring** (str):  Search criterion - a script dbef or key.
 - **obj** (Object, optional):  Limit search to scripts defined on
  this object
 - **only_timed** (bool):  Limit search only to scripts that run
  on a timer.
 - **typeclass** (class or str):  Typeclass or path to typeclass.

### ScriptManager.search_script
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L217)]

```python
search_script(self, ostring, obj=None, only_timed=False, typeclass=None)
```


 > Search for a particular script.

#### Args:
 - **ostring** (str):  Search criterion - a script dbef or key.
 - **obj** (Object, optional):  Limit search to scripts defined on
  this object
 - **only_timed** (bool):  Limit search only to scripts that run
  on a timer.
 - **typeclass** (class or str):  Typeclass or path to typeclass.

### ScriptManager.validate
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L133)]

```python
validate(self, scripts=None, obj=None, key=None, dbref=None, \
    init_mode=None)
```


 > This will step through the script database and make sure
 > all objects run scripts that are still valid in the context
 > they are in. This is called by the game engine at regular
 > intervals but can also be initiated by player scripts.

 > Only one of the arguments are supposed to be supplied
 > at a time, since they are exclusive to each other.

#### Args:
 - **scripts** (list, optional):  A list of script objects to
  validate.
 - **obj** (Object, optional):  Validate only scripts defined on
  this object.
 - **key** (str):  Validate only scripts with this key.
 - **dbref** (int):  Validate only the single script with this
  particular id.
 - **init_mode** (str, optional):  This is used during server
  upstart and can have three values:
  - `None` (no init mode). Called during run.
  - `"reset"` - server reboot. Kill non-persistent scripts
  - `"reload"` - server reload. Keep non-persistent scripts.
#### Returns:
nr_started, nr_stopped (tuple): Statistics on how many objects
  where started and stopped.

#### Notes:
This method also makes sure start any scripts it validates
which should be harmless, since already-active scripts have
the property 'is_running' set and will be skipped.





