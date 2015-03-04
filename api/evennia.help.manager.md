
**Source:** [evennia/help/manager.py#L0](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L0) | **[^up](evennia.help)**

-------------------

> Custom manager for HelpEntry objects.

-------------------

**Module functions**



-------------------

 **Module classes**

- Manager
  - _**[HelpEntryManager](evennia.help.manager#helpentrymanager)**_

_(classes found in this module are **bold**)_

-------------------



-------------------

## HelpEntryManager

**Source:** [evennia/help/manager.py#L9](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L9)

> This HelpEntryManager implements methods for searching
> and manipulating HelpEntries directly from the database.
> 
> These methods will all return database objects
> (or QuerySets) directly.
> 
> Evennia-specific:
> find_topicmatch
> find_apropos
> find_topicsuggestions
> find_topics_with_category
> all_to_category
> search_help (equivalent to evennia.search_helpentry)





### HelpEntryManager.all_to_category

```python
all_to_category(self, default_category=None)
```
**Source:** [evennia/help/manager.py#L73](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L73)

> Shifts all help entries in database to default_category.
> This action cannot be reverted. It is used primarily by
> the engine when importing a default help database, making
> sure this ends up in one easily separated category.

### HelpEntryManager.find_apropos

```python
find_apropos(self, topicstr=None)
```
**Source:** [evennia/help/manager.py#L40](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L40)

> Do a very loose search, returning all help entries containing
> the search criterion in their titles.

### HelpEntryManager.find_topicmatch

```python
find_topicmatch(self, topicstr, exact=False)
```
**Source:** [evennia/help/manager.py#L26](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L26)

> Searches for matching topics based on player's input.

### HelpEntryManager.find_topics_with_category

```python
find_topics_with_category(self, help_category=None)
```
**Source:** [evennia/help/manager.py#L54](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L54)

> Search topics having a particular category

### HelpEntryManager.find_topicsuggestions

```python
find_topicsuggestions(self, topicstr=None)
```
**Source:** [evennia/help/manager.py#L47](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L47)

> Do a fuzzy match, preferably within the category of the
> current topic.

### HelpEntryManager.get_all_categories

```python
get_all_categories(self, pobject=None)
```
**Source:** [evennia/help/manager.py#L66](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L66)

> Return all defined category names with at least one
> topic in them.

### HelpEntryManager.get_all_topics

```python
get_all_topics(self)
```
**Source:** [evennia/help/manager.py#L60](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L60)

> Return all topics.

### HelpEntryManager.search_help

```python
search_help(self, ostring, help_category=None)
```
**Source:** [evennia/help/manager.py#L87](https://github.com/evennia/evennia/blob/master/evennia/help/manager.py#L87)

> Retrieve a search entry object.
> 
> ostring - the help topic to look for
> category - limit the search to a particular help topic





