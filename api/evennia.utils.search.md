
**Source:** [evennia/utils/search.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L0) | **[^up](evennia.utils)**

-------------------

This is a convenient container gathering all the main
search methods for the various database tables.

It is intended to be used e.g. as

> from evennia.utils import search
> match = search.objects(...)

Note that this is not intended to be a complete listing of all search
methods! You need to refer to the respective manager to get all
possible search methods. To get to the managers from your code, import
the database model and call its 'objects' property.

Also remember that all commands in this file return lists (also if
there is only one match) unless noted otherwise.

Example: To reach the search method 'get_object_with_account'
         in evennia/objects/managers.py:

> from evennia.objects.models import ObjectDB
> match = Object.objects.get_object_with_account(...)

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [search_account_attribute](evennia.utils.search#search_account_attribute)
- [search_account_tag](evennia.utils.search#search_account_tag)
- [search_channel_attribute](evennia.utils.search#search_channel_attribute)
- [search_channel_tag](evennia.utils.search#search_channel_tag)
- [search_object_attribute](evennia.utils.search#search_object_attribute)
- [search_object_by_tag](evennia.utils.search#search_object_by_tag)
- [search_script_attribute](evennia.utils.search#search_script_attribute)
- [search_script_tag](evennia.utils.search#search_script_tag)
- [search_tag](evennia.utils.search#search_tag)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- AbstractUser
  - [AccountDB](evennia.accounts.models#accountdb)
- Model
  - ContentType
  - [Tag](evennia.typeclasses.tags#tag)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [AccountDB](evennia.accounts.models#accountdb)
  - [ChannelDB](evennia.comms.models#channeldb)
  - [ObjectDB](evennia.objects.models#objectdb)
  - [ScriptDB](evennia.scripts.models#scriptdb)
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [Msg](evennia.comms.models#msg)
  - [HelpEntry](evennia.help.models#helpentry)

-------------------

### search_account_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L214)]

```python
search_account_attribute(key=None, category=None, value=None, \
    strvalue=None)
```





### search_account_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L268)]

```python
search_account_tag(key=None, category=None)
```


 *Find account based on tag or category.*

#### Args:
 - **key** (str, optional):  The tag key to search for.
 - **category** (str, optional):  The category of tag
  to search for. If not set, uncategorized
  tags will be searched.

#### Returns:
 - **matches** (list):  List of Accounts with tags matching
  the search criteria, or an empty list if no
  matches were found.


### search_channel_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L226)]

```python
search_channel_attribute(key=None, category=None, value=None, \
    strvalue=None)
```





### search_channel_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L306)]

```python
search_channel_tag(key=None, category=None)
```


 *Find channel based on tag or category.*

#### Args:
 - **key** (str, optional):  The tag key to search for.
 - **category** (str, optional):  The category of tag
  to search for. If not set, uncategorized
  tags will be searched.

#### Returns:
 - **matches** (list):  List of Channels with tags matching
  the search criteria, or an empty list if no
  matches were found.


### search_object_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L208)]

```python
search_object_attribute(key=None, category=None, value=None, \
    strvalue=None)
```





### search_object_by_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L246)]

```python
search_object_by_tag(key=None, category=None)
```


 *Find object based on tag or category.*

#### Args:
 - **key** (str, optional):  The tag key to search for.
 - **category** (str, optional):  The category of tag
  to search for. If not set, uncategorized
  tags will be searched.

#### Returns:
 - **matches** (list):  List of Objects with tags matching
  the search criteria, or an empty list if no
  matches were found.


### search_script_attribute
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L220)]

```python
search_script_attribute(key=None, category=None, value=None, \
    strvalue=None)
```





### search_script_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L287)]

```python
search_script_tag(key=None, category=None)
```


 *Find script based on tag or category.*

#### Args:
 - **key** (str, optional):  The tag key to search for.
 - **category** (str, optional):  The category of tag
  to search for. If not set, uncategorized
  tags will be searched.

#### Returns:
 - **matches** (list):  List of Scripts with tags matching
  the search criteria, or an empty list if no
  matches were found.


### search_object_by_tag
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L246)]

```python
search_object_by_tag(key=None, category=None)
```


 *Find object based on tag or category.*

#### Args:
 - **key** (str, optional):  The tag key to search for.
 - **category** (str, optional):  The category of tag
  to search for. If not set, uncategorized
  tags will be searched.

#### Returns:
 - **matches** (list):  List of Objects with tags matching
  the search criteria, or an empty list if no
  matches were found.



*No classes found*

