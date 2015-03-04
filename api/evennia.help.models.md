
----------------
|[evennia/help/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/help/models.py#L0) | **[^up](evennia.help)** |
----------------

(_**bold**_ classes are found in this module)

   - object (_builtin_)
     - [LockHandler](evennia.locks.lockhandler#lockhandler)
     - [TagHandler](evennia.typeclasses.tags#taghandler)
     - [lazy_property](evennia.utils.utils#lazy_property)
   - Model
     - [Tag](evennia.typeclasses.tags#tag)
     - [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
       - _**[HelpEntry](evennia.help.models#helpentry)**_
   - Manager
     - [HelpEntryManager](evennia.help.manager#helpentrymanager)

-------------------

> Models for the help system.
> 
> The database-tied help system is only half of Evennia's help
> functionality, the other one being the auto-generated command help
> that is created on the fly from each command's __doc__ string. The
> persistent database system defined here is intended for all other
> forms of help that do not concern commands, like information about the
> game world, policy info, rules and similar.

-------------------

## HelpEntry

--------
|[evennia/help/models.py#L27](https://github.com/evennia/evennia/blob/master/evennia/help/models.py#L27)|
--------

> A generic help entry.
> 
> An HelpEntry object has the following properties defined:
>   key - main name of entry
>   help_category - which category entry belongs to (defaults to General)
>   entrytext - the actual help text
>   permissions - perm strings
> 
> Method:
>   access




#### Handler: `HelpEntry.locks`
#### Handler: `HelpEntry.tags`

### HelpEntry.access

```python
access(self, accessing_obj, access_type="read", default=False)
```
--------
|[evennia/help/models.py#L97](https://github.com/evennia/evennia/blob/master/evennia/help/models.py#L97)|
--------

> Determines if another object has permission to access.
> accessing_obj - object trying to access this one
> access_type - type of access sought
> default - what to return if no lock of access_type was found





