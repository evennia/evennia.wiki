
**Source:** [evennia/typeclasses/tags.py#L0](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L0) | **[^up](evennia.typeclasses)**

-------------------

Tags are entities that are attached to objects in the same way as
Attributes. But contrary to Attributes, which are unique to an
individual object, a single Tag can be attached to any number of
objects at the same time.

Tags are used for tagging, obviously, but the data structure is also
used for storing Aliases and Permissions. This module contains the
respective handlers.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict (_builtin_)
  - defaultdict
- object (_builtin_)
  - newobject
    - _**[TagHandler](evennia.typeclasses.tags#taghandler)**_
      - _**[AliasHandler](evennia.typeclasses.tags#aliashandler)**_
      - _**[PermissionHandler](evennia.typeclasses.tags#permissionhandler)**_
- Model
  - _**[Tag](evennia.typeclasses.tags#tag)**_

-------------------

*No functions found.*

-------------------

## AliasHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L411)]


 > A handler for the Alias Tag type.



### AliasHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L88)]

```python
__init__(self, obj)
```


 > Tags are stored internally in the TypedObject.db_tags m2m
 > field with an tag.db_model based on the obj the taghandler is
 > stored on and with a tagtype given by self.handlertype

#### Args:
 - **obj** (object):  The object on which the handler is set.





### AliasHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L234)]

```python
add(self, tag=None, category=None, data=None)
```


 > Add a new tag to the handler.

#### Args:
 - **tag** (str or list):  The name of the tag to add. If a list,
  add several Tags.
 - **category** (str, optional):  Category of Tag. `None` is the default category.
 - **data** (str, optional):  Info text about the tag(s) added.
  This can not be used to store object-unique info but only
  eventual info about the tag itself.

#### Notes:
If the tag + category combination matches an already
existing Tag object, this will be re-used and no new Tag
will be created.

### AliasHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L348)]

```python
all(self, return_key_and_category=False, return_objs=False)
```


 > Get all tags in this handler, regardless of category.

#### Args:
 - **return_key_and_category** (bool, optional):  Return a list of
  tuples `[(key, category), ...]`.
 - **return_objs** (bool, optional):  Return tag objects.

#### Returns:
 - **tags** (list):  A list of tag keys `[tagkey, tagkey, ...]` or
  a list of tuples `[(key, category), ...]` if
  `return_key_and_category` is set.

### AliasHandler.batch_add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L374)]

```python
batch_add(self, *args)
```


 > Batch-add tags from a list of tuples.

#### Args:
 - **tuples** (tuple or str):  Any number of `tagstr` keys, `(keystr, category)` or
  `(keystr, category, data)` tuples.

#### Notes:
This will generate a mimimal number of self.add calls,
based on the number of categories involved (including
`None`) (data is not unique and may be overwritten by the content
of a latter tuple with the same category).

### AliasHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L328)]

```python
clear(self, category=None)
```


 > Remove all tags from the handler.

#### Args:
 - **category** (str, optional):  The Tag category to limit the
  request to. Note that `None` is the valid, default
  category.

### AliasHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L270)]

```python
get(self, key=None, default=None, category=None, return_tagobj=False, \
    return_list=False)
```


 > Get the tag for the given key, category or combination of the two.

#### Args:
 - **key** (str or list, optional):  The tag or tags to retrieve.
 - **default** (any, optional):  The value to return in case of no match.
 - **category** (str, optional):  The Tag category to limit the
  request to. Note that `None` is the valid, default
  category. If no `key` is given, all tags of this category will be
  returned.
 - **return_tagobj** (bool, optional):  Return the Tag object itself
  instead of a string representation of the Tag.
 - **return_list** (bool, optional):  Always return a list, regardless
  of number of matches.

#### Returns:
 - **tags** (list):  The matches, either string
  representations of the tags or the Tag objects themselves
  depending on `return_tagobj`. If 'default' is set, this
  will be a list with the default value as its only element.

### AliasHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L302)]

```python
remove(self, key, category=None)
```


 > Remove a tag from the handler based ond key and category.

#### Args:
 - **key** (str or list):  The tag or tags to retrieve.
 - **category** (str, optional):  The Tag category to limit the
  request to. Note that `None` is the valid, default
  category.

### AliasHandler.reset_cache
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L226)]

```python
reset_cache(self)
```


 > Reset the cache from the outside.



-------------------

## PermissionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L419)]


 > A handler for the Permission Tag type.



### PermissionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L88)]

```python
__init__(self, obj)
```


 > Tags are stored internally in the TypedObject.db_tags m2m
 > field with an tag.db_model based on the obj the taghandler is
 > stored on and with a tagtype given by self.handlertype

#### Args:
 - **obj** (object):  The object on which the handler is set.





### PermissionHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L234)]

```python
add(self, tag=None, category=None, data=None)
```


 > Add a new tag to the handler.

#### Args:
 - **tag** (str or list):  The name of the tag to add. If a list,
  add several Tags.
 - **category** (str, optional):  Category of Tag. `None` is the default category.
 - **data** (str, optional):  Info text about the tag(s) added.
  This can not be used to store object-unique info but only
  eventual info about the tag itself.

#### Notes:
If the tag + category combination matches an already
existing Tag object, this will be re-used and no new Tag
will be created.

### PermissionHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L348)]

```python
all(self, return_key_and_category=False, return_objs=False)
```


 > Get all tags in this handler, regardless of category.

#### Args:
 - **return_key_and_category** (bool, optional):  Return a list of
  tuples `[(key, category), ...]`.
 - **return_objs** (bool, optional):  Return tag objects.

#### Returns:
 - **tags** (list):  A list of tag keys `[tagkey, tagkey, ...]` or
  a list of tuples `[(key, category), ...]` if
  `return_key_and_category` is set.

### PermissionHandler.batch_add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L374)]

```python
batch_add(self, *args)
```


 > Batch-add tags from a list of tuples.

#### Args:
 - **tuples** (tuple or str):  Any number of `tagstr` keys, `(keystr, category)` or
  `(keystr, category, data)` tuples.

#### Notes:
This will generate a mimimal number of self.add calls,
based on the number of categories involved (including
`None`) (data is not unique and may be overwritten by the content
of a latter tuple with the same category).

### PermissionHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L328)]

```python
clear(self, category=None)
```


 > Remove all tags from the handler.

#### Args:
 - **category** (str, optional):  The Tag category to limit the
  request to. Note that `None` is the valid, default
  category.

### PermissionHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L270)]

```python
get(self, key=None, default=None, category=None, return_tagobj=False, \
    return_list=False)
```


 > Get the tag for the given key, category or combination of the two.

#### Args:
 - **key** (str or list, optional):  The tag or tags to retrieve.
 - **default** (any, optional):  The value to return in case of no match.
 - **category** (str, optional):  The Tag category to limit the
  request to. Note that `None` is the valid, default
  category. If no `key` is given, all tags of this category will be
  returned.
 - **return_tagobj** (bool, optional):  Return the Tag object itself
  instead of a string representation of the Tag.
 - **return_list** (bool, optional):  Always return a list, regardless
  of number of matches.

#### Returns:
 - **tags** (list):  The matches, either string
  representations of the tags or the Tag objects themselves
  depending on `return_tagobj`. If 'default' is set, this
  will be a list with the default value as its only element.

### PermissionHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L302)]

```python
remove(self, key, category=None)
```


 > Remove a tag from the handler based ond key and category.

#### Args:
 - **key** (str or list):  The tag or tags to retrieve.
 - **category** (str, optional):  The Tag category to limit the
  request to. Note that `None` is the valid, default
  category.

### PermissionHandler.reset_cache
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L226)]

```python
reset_cache(self)
```


 > Reset the cache from the outside.



-------------------

## Tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L29)]


 > Tags are quick markers for objects in-game. An typeobject can have
 > any number of tags, stored via its db_tags property.  Tagging
 > similar objects will make it easier to quickly locate the group
 > later (such as when implementing zones). The main advantage of
 > tagging as opposed to using tags is speed; a tag is very
 > limited in what data it can hold, and the tag key+category is
 > indexed for efficient lookup in the database. Tags are shared
 > between objects - a new tag is only created if the key+category
 > combination did not previously exist, making them unsuitable for
 > storing object-related data (for this a full tag should be
 > used).

 > The 'db_data' field is intended as a documentation field for the
 > tag itself, such as to document what this tag+category stands for
 > and display that in a web interface or similar.

 > The main default use for Tags is to implement Aliases for objects.
 > this uses the 'aliases' tag category, which is also checked by the
 > default search functions of Evennia to allow quick searches by alias.


#### Tag.pk
 



### Tag.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2.7/local/lib/python2.7/site-packages/django/db/models/base.py#L473)]

```python
__init__(self, *args, **kwargs)
```










-------------------

## TagHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L80)]


 > Generic tag-handler. Accessed via TypedObject.tags.



### TagHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L88)]

```python
__init__(self, obj)
```


 > Tags are stored internally in the TypedObject.db_tags m2m
 > field with an tag.db_model based on the obj the taghandler is
 > stored on and with a tagtype given by self.handlertype

#### Args:
 - **obj** (object):  The object on which the handler is set.





### TagHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L234)]

```python
add(self, tag=None, category=None, data=None)
```


 > Add a new tag to the handler.

#### Args:
 - **tag** (str or list):  The name of the tag to add. If a list,
  add several Tags.
 - **category** (str, optional):  Category of Tag. `None` is the default category.
 - **data** (str, optional):  Info text about the tag(s) added.
  This can not be used to store object-unique info but only
  eventual info about the tag itself.

#### Notes:
If the tag + category combination matches an already
existing Tag object, this will be re-used and no new Tag
will be created.

### TagHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L348)]

```python
all(self, return_key_and_category=False, return_objs=False)
```


 > Get all tags in this handler, regardless of category.

#### Args:
 - **return_key_and_category** (bool, optional):  Return a list of
  tuples `[(key, category), ...]`.
 - **return_objs** (bool, optional):  Return tag objects.

#### Returns:
 - **tags** (list):  A list of tag keys `[tagkey, tagkey, ...]` or
  a list of tuples `[(key, category), ...]` if
  `return_key_and_category` is set.

### TagHandler.batch_add
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L374)]

```python
batch_add(self, *args)
```


 > Batch-add tags from a list of tuples.

#### Args:
 - **tuples** (tuple or str):  Any number of `tagstr` keys, `(keystr, category)` or
  `(keystr, category, data)` tuples.

#### Notes:
This will generate a mimimal number of self.add calls,
based on the number of categories involved (including
`None`) (data is not unique and may be overwritten by the content
of a latter tuple with the same category).

### TagHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L328)]

```python
clear(self, category=None)
```


 > Remove all tags from the handler.

#### Args:
 - **category** (str, optional):  The Tag category to limit the
  request to. Note that `None` is the valid, default
  category.

### TagHandler.get
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L270)]

```python
get(self, key=None, default=None, category=None, return_tagobj=False, \
    return_list=False)
```


 > Get the tag for the given key, category or combination of the two.

#### Args:
 - **key** (str or list, optional):  The tag or tags to retrieve.
 - **default** (any, optional):  The value to return in case of no match.
 - **category** (str, optional):  The Tag category to limit the
  request to. Note that `None` is the valid, default
  category. If no `key` is given, all tags of this category will be
  returned.
 - **return_tagobj** (bool, optional):  Return the Tag object itself
  instead of a string representation of the Tag.
 - **return_list** (bool, optional):  Always return a list, regardless
  of number of matches.

#### Returns:
 - **tags** (list):  The matches, either string
  representations of the tags or the Tag objects themselves
  depending on `return_tagobj`. If 'default' is set, this
  will be a list with the default value as its only element.

### TagHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L302)]

```python
remove(self, key, category=None)
```


 > Remove a tag from the handler based ond key and category.

#### Args:
 - **key** (str or list):  The tag or tags to retrieve.
 - **category** (str, optional):  The Tag category to limit the
  request to. Note that `None` is the valid, default
  category.

### TagHandler.reset_cache
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/tags.py#L226)]

```python
reset_cache(self)
```


 > Reset the cache from the outside.





