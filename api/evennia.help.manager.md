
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

- Manager
  - _**[HelpEntryManager](evennia.help.manager#helpentrymanager)**_

-------------------

*No functions found.*

-------------------

## HelpEntryManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L9)]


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
 







### HelpEntryManager.all_to_category
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L73)]

```python
all_to_category(self, default_category)
```


 > Shifts all help entries in database to default_category.
 > This action cannot be reverted. It is used primarily by
 > the engine when importing a default help database, making
 > sure this ends up in one easily separated category.

### HelpEntryManager.find_apropos
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L40)]

```python
find_apropos(self, topicstr)
```


 > Do a very loose search, returning all help entries containing
 > the search criterion in their titles.

### HelpEntryManager.find_topicmatch
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L26)]

```python
find_topicmatch(self, topicstr, exact=False)
```


 > Searches for matching topics based on player's input.

### HelpEntryManager.find_topics_with_category
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L54)]

```python
find_topics_with_category(self, help_category)
```


 > Search topics having a particular category

### HelpEntryManager.find_topicsuggestions
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L47)]

```python
find_topicsuggestions(self, topicstr)
```


 > Do a fuzzy match, preferably within the category of the
 > current topic.

### HelpEntryManager.get_all_categories
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L66)]

```python
get_all_categories(self, pobject)
```


 > Return all defined category names with at least one
 > topic in them.

### HelpEntryManager.get_all_topics
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L60)]

```python
get_all_topics(self)
```


 > Return all topics.

### HelpEntryManager.search_help
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L87)]

```python
search_help(self, ostring, help_category=None)
```


 > Retrieve a search entry object.

 > ostring - the help topic to look for
 > category - limit the search to a particular help topic





