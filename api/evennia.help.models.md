
**Source:** [evennia/help/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/help/models.py#L0) | **[^up](evennia.help)**

-------------------

Models for the help system.

The database-tied help system is only half of Evennia's help
functionality, the other one being the auto-generated command help
that is created on the fly from each command's `__doc__` string. The
persistent database system defined here is intended for all other
forms of help that do not concern commands, like information about the
game world, policy info, rules and similar.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - newobject
    - [LockHandler](evennia.locks.lockhandler#lockhandler)
    - [TagHandler](evennia.typeclasses.tags#taghandler)
      - [AliasHandler](evennia.typeclasses.tags#aliashandler)
    - [lazy_property](evennia.utils.utils#lazy_property)
- Model
  - [Tag](evennia.typeclasses.tags#tag)
  - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
    - _**[HelpEntry](evennia.help.models#helpentry)**_
- [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
  - [HelpEntryManager](evennia.help.manager#helpentrymanager)

-------------------

*No functions found.*

-------------------

## HelpEntry
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/models.py#L29)]


 > A generic help entry.

 > An HelpEntry object has the following properties defined:
  key - main name of entry
  help_category - which category entry belongs to (defaults to General)
  entrytext - the actual help text
  permissions - perm strings

 > Method:
  access


#### HelpEntry.entrytext
 
 > A wrapper for getting database field `db_entrytext`.

#### HelpEntry.help_category
 
 > A wrapper for getting database field `db_help_category`.

#### HelpEntry.key
 
 > A wrapper for getting database field `db_key`.

#### HelpEntry.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### HelpEntry.pk
 


#### HelpEntry.staff_only
 
 > A wrapper for getting database field `db_staff_only`.


### HelpEntry.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/db/models/base.py#L472)]

```python
__init__(self, *args, **kwargs)
```







#### HelpEntry.aliases
 *Handler*
#### HelpEntry.locks
 *Handler*
#### HelpEntry.tags
 *Handler*

### HelpEntry.access
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/models.py#L102)]

```python
access(self, accessing_obj, access_type="read", default=False)
```


 > Determines if another object has permission to access.
 > accessing_obj - object trying to access this one
 > access_type - type of access sought
 > default - what to return if no lock of access_type was found





