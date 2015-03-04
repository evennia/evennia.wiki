
----------------
|[evennia/typeclasses/tags.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L0) | **[^up](evennia.typeclasses)** |
----------------

(_**bold**_ classes are found in this module)

   - object (_builtin_)
     - _**[TagHandler](evennia.typeclasses.tags#taghandler)**_
       - _**[AliasHandler](evennia.typeclasses.tags#aliashandler)**_
       - _**[PermissionHandler](evennia.typeclasses.tags#permissionhandler)**_
   - Model
     - _**[Tag](evennia.typeclasses.tags#tag)**_

-------------------

> Tags are entities that are attached to objects like Attributes but
> which are unique to an individual object - any number of objects
> can have the same Tag attached to them.
> 
> Tags are used for tagging, obviously, but the data structure
> is also used for storing Aliases and Permissions. This module
> contains the respective handlers.

-------------------

## AliasHandler

--------
|[evennia/typeclasses/tags.py#L193](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L193)|
--------

> 

### `__init__`

```python
__init__(self, obj=None)
```
--------
|[evennia/typeclasses/tags.py#L81](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L81)|
--------

> Tags are stored internally in the TypedObject.db_tags m2m field
> with an tag.db_model based on the obj the taghandler is stored on
> and with a tagtype given by self.handlertype





### AliasHandler.add

```python
add(self, tag=None, category=None, data=None)
```
--------
|[evennia/typeclasses/tags.py#L101](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L101)|
--------

> Add a new tag to the handler. Tag is a string or a list of strings.

### AliasHandler.all

```python
all(self, category=None, return_key_and_category=False)
```
--------
|[evennia/typeclasses/tags.py#L163](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L163)|
--------

> Get all tags in this handler.
> If category is given, return only Tags with this category.  If
> return_keys_and_categories is set, return a list of tuples [(key, category), ...]

### AliasHandler.clear

```python
clear(self, category=None)
```
--------
|[evennia/typeclasses/tags.py#L152](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L152)|
--------

> Remove all tags from the handle. Optionally, only remove those within
> a certain category.

### AliasHandler.get

```python
get(self, key, category=None, return_tagobj=False)
```
--------
|[evennia/typeclasses/tags.py#L122](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L122)|
--------

> Get the tag for the given key or list of tags. If
> return_data=True, return the matching Tag objects instead.
> Returns a single tag if a unique match, otherwise a list

### AliasHandler.remove

```python
remove(self, key, category=None)
```
--------
|[evennia/typeclasses/tags.py#L137](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L137)|
--------

> Remove a tag from the handler based ond key and category.



-------------------

## PermissionHandler

--------
|[evennia/typeclasses/tags.py#L197](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L197)|
--------

> 

### `__init__`

```python
__init__(self, obj=None)
```
--------
|[evennia/typeclasses/tags.py#L81](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L81)|
--------

> Tags are stored internally in the TypedObject.db_tags m2m field
> with an tag.db_model based on the obj the taghandler is stored on
> and with a tagtype given by self.handlertype





### PermissionHandler.add

```python
add(self, tag=None, category=None, data=None)
```
--------
|[evennia/typeclasses/tags.py#L101](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L101)|
--------

> Add a new tag to the handler. Tag is a string or a list of strings.

### PermissionHandler.all

```python
all(self, category=None, return_key_and_category=False)
```
--------
|[evennia/typeclasses/tags.py#L163](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L163)|
--------

> Get all tags in this handler.
> If category is given, return only Tags with this category.  If
> return_keys_and_categories is set, return a list of tuples [(key, category), ...]

### PermissionHandler.clear

```python
clear(self, category=None)
```
--------
|[evennia/typeclasses/tags.py#L152](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L152)|
--------

> Remove all tags from the handle. Optionally, only remove those within
> a certain category.

### PermissionHandler.get

```python
get(self, key, category=None, return_tagobj=False)
```
--------
|[evennia/typeclasses/tags.py#L122](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L122)|
--------

> Get the tag for the given key or list of tags. If
> return_data=True, return the matching Tag objects instead.
> Returns a single tag if a unique match, otherwise a list

### PermissionHandler.remove

```python
remove(self, key, category=None)
```
--------
|[evennia/typeclasses/tags.py#L137](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L137)|
--------

> Remove a tag from the handler based ond key and category.



-------------------

## Tag

--------
|[evennia/typeclasses/tags.py#L25](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L25)|
--------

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
> 
> The main default use for Tags is to implement Aliases for objects.
> this uses the 'aliases' tag category, which is also checked by the
> default search functions of Evennia to allow quick searches by alias.







-------------------

## TagHandler

--------
|[evennia/typeclasses/tags.py#L74](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L74)|
--------

> Generic tag-handler. Accessed via TypedObject.tags.

### `__init__`

```python
__init__(self, obj=None)
```
--------
|[evennia/typeclasses/tags.py#L81](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L81)|
--------

> Tags are stored internally in the TypedObject.db_tags m2m field
> with an tag.db_model based on the obj the taghandler is stored on
> and with a tagtype given by self.handlertype





### TagHandler.add

```python
add(self, tag=None, category=None, data=None)
```
--------
|[evennia/typeclasses/tags.py#L101](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L101)|
--------

> Add a new tag to the handler. Tag is a string or a list of strings.

### TagHandler.all

```python
all(self, category=None, return_key_and_category=False)
```
--------
|[evennia/typeclasses/tags.py#L163](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L163)|
--------

> Get all tags in this handler.
> If category is given, return only Tags with this category.  If
> return_keys_and_categories is set, return a list of tuples [(key, category), ...]

### TagHandler.clear

```python
clear(self, category=None)
```
--------
|[evennia/typeclasses/tags.py#L152](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L152)|
--------

> Remove all tags from the handle. Optionally, only remove those within
> a certain category.

### TagHandler.get

```python
get(self, key, category=None, return_tagobj=False)
```
--------
|[evennia/typeclasses/tags.py#L122](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L122)|
--------

> Get the tag for the given key or list of tags. If
> return_data=True, return the matching Tag objects instead.
> Returns a single tag if a unique match, otherwise a list

### TagHandler.remove

```python
remove(self, key, category=None)
```
--------
|[evennia/typeclasses/tags.py#L137](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L137)|
--------

> Remove a tag from the handler based ond key and category.





