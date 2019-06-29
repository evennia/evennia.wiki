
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

- object
  - [LockHandler](evennia.locks.lockhandler#lockhandler)
  - [TagHandler](evennia.typeclasses.tags#taghandler)
    - [AliasHandler](evennia.typeclasses.tags#aliashandler)
  - [lazy_property](evennia.utils.utils#lazy_property)
- Model
  - ContentType
  - [Tag](evennia.typeclasses.tags#tag)
  - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
    - _**[HelpEntry](evennia.help.models#helpentry)**_
- [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
  - [HelpEntryManager](evennia.help.manager#helpentrymanager)

-------------------

*No functions found.*

-------------------

## HelpEntry
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/models.py#L33)]


 *A generic help entry.*

 *An HelpEntry object has the following properties defined:*
  key - main name of entry
  help_category - which category entry belongs to (defaults to General)
  entrytext - the actual help text
  permissions - perm strings

 *Method:*
  access


#### HelpEntry.entrytext
 
 *A wrapper for getting database field `db_entrytext`.*

#### HelpEntry.help_category
 
 *A wrapper for getting database field `db_help_category`.*

#### HelpEntry.key
 
 *A wrapper for getting database field `db_key`.*

#### HelpEntry.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### HelpEntry.pk
 


#### HelpEntry.staff_only
 
 *A wrapper for getting database field `db_staff_only`.*


### HelpEntry.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/db/models/base.py#L385)]

```python
__init__(self, *args, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*




#### HelpEntry.aliases
 *Handler*
#### HelpEntry.locks
 *Handler*
#### HelpEntry.tags
 *Handler*

### HelpEntry.web_get_create_url
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/models.py#L133)]

```python
web_get_create_url(cls)
```


 *Returns the URI path for a View that allows users to create new*
 *instances of this object.*

 *ex. Chargen = '/characters/create/'*

 *For this to work, the developer must have defined a named view somewhere*
 *in urls.py that follows the format 'modelname-action', so in this case*
 *a named view of 'character-create' would be referenced by this method.*

 *ex.*
 *url(r'characters/create/', ChargenView.as_view(), name='character-create')*

 *If no View has been created and defined in urls.py, returns an*
 *HTML anchor.*

 *This method is naive and simply returns a path. Securing access to*
 *the actual view and limiting who can create new objects is the*
 *developer's responsibility.*

#### Returns:
 - **path** (str):  URI path to object creation page, if defined.





