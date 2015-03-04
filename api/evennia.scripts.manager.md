
----------------
|[evennia/scripts/manager.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L0) | **[^up](evennia.scripts)** |
----------------

(_**bold**_ classes are found in this module)

   - Node
     - Q
   - [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
     - [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
       - _**[ScriptDBManager](evennia.scripts.manager#scriptdbmanager)**_
         - _**[ScriptManager](evennia.scripts.manager#scriptmanager)**_
       - [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
         - _**[ScriptManager](evennia.scripts.manager#scriptmanager)**_

-------------------

> The custom manager for Scripts.

-------------------

## ScriptDBManager

--------
|[evennia/scripts/manager.py#L15](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L15)|
--------

> This Scriptmanager implements methods for searching
> and manipulating Scripts directly from the database.
> 
> Evennia-specific search methods (will return Typeclasses or
> lists of Typeclasses, whereas Django-general methods will return
> Querysets or database objects).
> 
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





### ScriptDBManager.copy_script

```python
copy_script(self, original_script, new_key=None, new_obj=None, new_locks=None)
```
--------
|[evennia/scripts/manager.py#L219](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L219)|
--------

> Make an identical copy of the original_script

### ScriptDBManager.delete_script

```python
delete_script(self, dbref=None)
```
--------
|[evennia/scripts/manager.py#L80](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L80)|
--------

> This stops and deletes a specific script directly
> from the script database. This might be
> needed for global scripts not tied to
> a specific game object.

### ScriptDBManager.get_all_scripts

```python
get_all_scripts(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Return all scripts, alternative only
> scripts with a certain key/dbref

### ScriptDBManager.get_all_scripts_on_obj

```python
get_all_scripts_on_obj(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Returns as result all the Scripts related to a particular object.
> key can be given as a dbref or name string. If given, only scripts
> matching the key on the object will be returned.

### ScriptDBManager.remove_non_persistent

```python
remove_non_persistent(self, obj=None)
```
--------
|[evennia/scripts/manager.py#L91](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L91)|
--------

> This cleans up the script database of all non-persistent
> scripts, or only those on obj. It is called every time the server
> restarts.

### ScriptDBManager.script_search

```python
script_search(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Search for a particular script.
> 
> ostring - search criterion - a script ID or key
> obj - limit search to scripts defined on this object
> only_timed - limit search only to scripts that run
>   on a timer.

### ScriptDBManager.validate

```python
validate(self, scripts=None, obj=None, key=None, dbref=None, init_mode=False)
```
--------
|[evennia/scripts/manager.py#L110](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L110)|
--------

> This will step through the script database and make sure
> all objects run scripts that are still valid in the context
> they are in. This is called by the game engine at regular
> intervals but can also be initiated by player scripts.
> If key and/or obj is given, only update the related
> script/object.
> 
> Only one of the arguments are supposed to be supplied
> at a time, since they are exclusive to each other.
> 
> scripts = a list of scripts objects obtained somewhere.
> obj = validate only scripts defined on a special object.
> key = validate only scripts with a particular key
> dbref = validate only the single script with this particular id.
> 
> init_mode - This is used during server upstart and can have
>   three values:
>   False (no init mode). Called during run.
>   "reset" - server reboot. Kill non-persistent scripts
>   "reload" - server reload. Keep non-persistent scripts.
> 
> This method also makes sure start any scripts it validates,
> this should be harmless, since already-active scripts
> have the property 'is_running' set and will be skipped.



-------------------

## ScriptManager

--------
|[evennia/scripts/manager.py#L233](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L233)|
--------

> 





### ScriptManager.copy_script

```python
copy_script(self, original_script, new_key=None, new_obj=None, new_locks=None)
```
--------
|[evennia/scripts/manager.py#L219](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L219)|
--------

> Make an identical copy of the original_script

### ScriptManager.delete_script

```python
delete_script(self, dbref=None)
```
--------
|[evennia/scripts/manager.py#L80](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L80)|
--------

> This stops and deletes a specific script directly
> from the script database. This might be
> needed for global scripts not tied to
> a specific game object.

### ScriptManager.get_all_scripts

```python
get_all_scripts(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Return all scripts, alternative only
> scripts with a certain key/dbref

### ScriptManager.get_all_scripts_on_obj

```python
get_all_scripts_on_obj(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Returns as result all the Scripts related to a particular object.
> key can be given as a dbref or name string. If given, only scripts
> matching the key on the object will be returned.

### ScriptManager.remove_non_persistent

```python
remove_non_persistent(self, obj=None)
```
--------
|[evennia/scripts/manager.py#L91](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L91)|
--------

> This cleans up the script database of all non-persistent
> scripts, or only those on obj. It is called every time the server
> restarts.

### ScriptManager.script_search

```python
script_search(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Search for a particular script.
> 
> ostring - search criterion - a script ID or key
> obj - limit search to scripts defined on this object
> only_timed - limit search only to scripts that run
>   on a timer.

### ScriptManager.validate

```python
validate(self, scripts=None, obj=None, key=None, dbref=None, init_mode=False)
```
--------
|[evennia/scripts/manager.py#L110](https://github.com/evennia/evennia/blob/master/evennia/scripts/manager.py#L110)|
--------

> This will step through the script database and make sure
> all objects run scripts that are still valid in the context
> they are in. This is called by the game engine at regular
> intervals but can also be initiated by player scripts.
> If key and/or obj is given, only update the related
> script/object.
> 
> Only one of the arguments are supposed to be supplied
> at a time, since they are exclusive to each other.
> 
> scripts = a list of scripts objects obtained somewhere.
> obj = validate only scripts defined on a special object.
> key = validate only scripts with a particular key
> dbref = validate only the single script with this particular id.
> 
> init_mode - This is used during server upstart and can have
>   three values:
>   False (no init mode). Called during run.
>   "reset" - server reboot. Kill non-persistent scripts
>   "reload" - server reload. Keep non-persistent scripts.
> 
> This method also makes sure start any scripts it validates,
> this should be harmless, since already-active scripts
> have the property 'is_running' set and will be skipped.





