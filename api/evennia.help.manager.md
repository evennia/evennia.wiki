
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


 > This HelpEntryManager implements methods for searching
 > and manipulating HelpEntries directly from the database.

 > These methods will all return database objects
 > (or QuerySets) directly.

 > Evennia-specific:
 > find_topicmatch
 > find_apropos
 > find_topicsuggestions
 > find_topics_with_category
 > all_to_category
 > search_help (equivalent to evennia.search_helpentry)


#### HelpEntryManager.db
 



### HelpEntryManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/db/models/manager.py#L29)]

```python
__init__(self)
```








### HelpEntryManager.all_to_category
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L118)]

```python
all_to_category(self, default_category)
```


 > Shifts all help entries in database to default_category.  This
 > action cannot be reverted. It is used primarily by the engine
 > when importing a default help database, making sure this ends
 > up in one easily separated category.

#### Args:
 - **default_category** (str):  Category to move entries to.

### HelpEntryManager.find_apropos
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L55)]

```python
find_apropos(self, topicstr)
```


 > Do a very loose search, returning all help entries containing
 > the search criterion in their titles.

#### Args:
 - **topicstr** (str):  Search criterion.

#### Returns:
 - **matches** (HelpEntries):  Query results.

### HelpEntryManager.find_topicmatch
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L28)]

```python
find_topicmatch(self, topicstr, exact=False)
```


 > Searches for matching topics or aliases based on player's
 > input.

#### Args:
 - **topcistr** (str):  Help topic to search for.
 - **exact** (bool, optional):  Require exact match
  (non-case-sensitive).  If `False` (default), match
  sub-parts of the string.

#### Returns:
 - **matches** (HelpEntries):  Query results.

### HelpEntryManager.find_topics_with_category
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L83)]

```python
find_topics_with_category(self, help_category)
```


 > Search topics having a particular category.

#### Args:
 - **help_category** (str):  Category query criterion.

#### Returns:
 - **matches** (HelpEntries):  Query results.

### HelpEntryManager.find_topicsuggestions
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L69)]

```python
find_topicsuggestions(self, topicstr)
```


 > Do a fuzzy match, preferably within the category of the
 > current topic.

#### Args:
 - **topicstr** (str):  Search criterion.

#### Returns:
 - **matches** (Helpentries):  Query results.

### HelpEntryManager.get_all_categories
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L106)]

```python
get_all_categories(self)
```


 > Return all defined category names with at least one topic in
 > them.

#### Returns:
 - **matches** (list):  Unique list of category names across all
  topics.

### HelpEntryManager.get_all_topics
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L96)]

```python
get_all_topics(self)
```


 > Get all topics.

#### Returns:
 - **all** (HelpEntries):  All topics.

### HelpEntryManager.search_help
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L136)]

```python
search_help(self, ostring, help_category=None)
```


 > Retrieve a search entry object.

#### Args:
 - **ostring** (str):  The help topic to look for.
 - **category** (str):  Limit the search to a particular help topic





