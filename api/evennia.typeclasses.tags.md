
**Source:** [evennia/typeclasses/tags.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L0) | **[^up](evennia.typeclasses)**

-------------------

Tags are entities that are attached to objects like Attributes but
which are unique to an individual object - any number of objects
can have the same Tag attached to them.

Tags are used for tagging, obviously, but the data structure
is also used for storing Aliases and Permissions. This module
contains the respective handlers.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - _**[TagHandler](evennia.typeclasses.tags#taghandler)**_
    - _**[AliasHandler](evennia.typeclasses.tags#aliashandler)**_
    - _**[PermissionHandler](evennia.typeclasses.tags#permissionhandler)**_
- Model
  - _**[Tag](evennia.typeclasses.tags#tag)**_

-------------------

*No functions found.*

-------------------

## AliasHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L193)]




### AliasHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L81)]

```python
__init__(self, obj)
```


 > Tags are stored internally in the TypedObject.db_tags m2m field
 > with an tag.db_model based on the obj the taghandler is stored on
 > and with a tagtype given by self.handlertype







### AliasHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L101)]

```python
add(self, tag=None, category=None, data=None)
```


 > Add a new tag to the handler. Tag is a string or a list of strings.

### AliasHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L163)]

```python
all(self, category=None, return_key_and_category=False)
```


 > Get all tags in this handler.
 > If category is given, return only Tags with this category.  If
 > return_keys_and_categories is set, return a list of tuples [(key, category), ...]

### AliasHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L152)]

```python
clear(self, category=None)
```


 > Remove all tags from the handle. Optionally, only remove those within
 > a certain category.

### AliasHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L122)]

```python
get(self, key, category=None, return_tagobj=False)
```


 > Get the tag for the given key or list of tags. If
 > return_data=True, return the matching Tag objects instead.
 > Returns a single tag if a unique match, otherwise a list

### AliasHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L137)]

```python
remove(self, key, category=None)
```


 > Remove a tag from the handler based ond key and category.



-------------------

## PermissionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L197)]




### PermissionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L81)]

```python
__init__(self, obj)
```


 > Tags are stored internally in the TypedObject.db_tags m2m field
 > with an tag.db_model based on the obj the taghandler is stored on
 > and with a tagtype given by self.handlertype







### PermissionHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L101)]

```python
add(self, tag=None, category=None, data=None)
```


 > Add a new tag to the handler. Tag is a string or a list of strings.

### PermissionHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L163)]

```python
all(self, category=None, return_key_and_category=False)
```


 > Get all tags in this handler.
 > If category is given, return only Tags with this category.  If
 > return_keys_and_categories is set, return a list of tuples [(key, category), ...]

### PermissionHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L152)]

```python
clear(self, category=None)
```


 > Remove all tags from the handle. Optionally, only remove those within
 > a certain category.

### PermissionHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L122)]

```python
get(self, key, category=None, return_tagobj=False)
```


 > Get the tag for the given key or list of tags. If
 > return_data=True, return the matching Tag objects instead.
 > Returns a single tag if a unique match, otherwise a list

### PermissionHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L137)]

```python
remove(self, key, category=None)
```


 > Remove a tag from the handler based ond key and category.



-------------------

## Tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L25)]


 > Tags are quick markers for objects in-game. An typeobject
 > can have any number of tags, stored via its db_tags property.
 > Tagging similar objects will make it easier to quickly locate the
 > group later (such as when implementing zones). The main advantage
 > of tagging as opposed to using Attributes is speed; a tag is very
 > limited in what data it can hold, and the tag key+category is
 > indexed for efficient lookup in the database. Tags are shared between
 > objects - a new tag is only created if the key+category combination
 > did not previously exist, making them unsuitable for storing
 > object-related data (for this a full Attribute
 > should be used).
 > The 'db_data' field is intended as a documentation
 > field for the tag itself, such as to document what this tag+category
 > stands for and display that in a web interface or similar.

 > The main default use for Tags is to implement Aliases for objects.
 > this uses the 'aliases' tag category, which is also checked by the
 > default search functions of Evennia to allow quick searches by alias.




 - **channeldb_set**
 - **helpentry_set**
 - **objectdb_set**
 - **pk**
 - **playerdb_set**
 - **scriptdb_set**





-------------------

## TagHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L74)]


 > Generic tag-handler. Accessed via TypedObject.tags.

### TagHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L81)]

```python
__init__(self, obj)
```


 > Tags are stored internally in the TypedObject.db_tags m2m field
 > with an tag.db_model based on the obj the taghandler is stored on
 > and with a tagtype given by self.handlertype







### TagHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L101)]

```python
add(self, tag=None, category=None, data=None)
```


 > Add a new tag to the handler. Tag is a string or a list of strings.

### TagHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L163)]

```python
all(self, category=None, return_key_and_category=False)
```


 > Get all tags in this handler.
 > If category is given, return only Tags with this category.  If
 > return_keys_and_categories is set, return a list of tuples [(key, category), ...]

### TagHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L152)]

```python
clear(self, category=None)
```


 > Remove all tags from the handle. Optionally, only remove those within
 > a certain category.

### TagHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L122)]

```python
get(self, key, category=None, return_tagobj=False)
```


 > Get the tag for the given key or list of tags. If
 > return_data=True, return the matching Tag objects instead.
 > Returns a single tag if a unique match, otherwise a list

### TagHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L137)]

```python
remove(self, key, category=None)
```


 > Remove a tag from the handler based ond key and category.





