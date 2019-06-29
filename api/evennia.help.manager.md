
**Source:** [evennia/help/manager.py#L0](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L0) | **[^up](evennia.help)**

-------------------

Custom manager for HelpEntry objects.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
  - [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
    - _**[HelpEntryManager](evennia.help.manager#helpentrymanager)**_

-------------------

*No functions found.*

-------------------

## HelpEntryManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L10)]


 *This HelpEntryManager implements methods for searching*
 *and manipulating HelpEntries directly from the database.*

 *These methods will all return database objects*
 *(or QuerySets) directly.*

 *Evennia-specific:*
 *find_topicmatch*
 *find_apropos*
 *find_topicsuggestions*
 *find_topics_with_category*
 *all_to_category*
 *search_help (equivalent to evennia.search_helpentry)*


#### HelpEntryManager.db
 



### HelpEntryManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/db/models/manager.py#L26)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









