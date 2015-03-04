
**Source:** [evennia/utils/search.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L0) | **[^up](evennia.utils)**

-------------------

> This is a convenient container gathering all the main
> search methods for the various database tables.
> 
> It is intended to be used e.g. as
> 
> > from evennia.utils import search
> > match = search.objects(...)
> 
> Note that this is not intended to be a complete listing of all search
> methods! You need to refer to the respective manager to get all
> possible search methods. To get to the managers from your code, import
> the database model and call its 'objects' property.
> 
> Also remember that all commands in this file return lists (also if
> there is only one match) unless noted otherwise.
> 
> Example: To reach the search method 'get_object_with_player'
>   in evennia/objects/managers.py:
> 
> > from evennia.objects.models import ObjectDB
> > match = Object.objects.get_object_with_player(...)

-------------------

**Module functions**

- [search_channel_attribute](evennia.utils.search#search_channel_attribute)
- [search_channel_tag](evennia.utils.search#search_channel_tag)
- [search_object_attribute](evennia.utils.search#search_object_attribute)
- [search_object_tag](evennia.utils.search#search_object_tag)
- [search_player_attribute](evennia.utils.search#search_player_attribute)
- [search_player_tag](evennia.utils.search#search_player_tag)
- [search_script_attribute](evennia.utils.search#search_script_attribute)
- [search_script_tag](evennia.utils.search#search_script_tag)
- [search_tag](evennia.utils.search#search_tag)

-------------------

 **Module classes**

- AbstractUser
  - [PlayerDB](evennia.players.models#playerdb)
- Model
  - ContentType
  - [Tag](evennia.typeclasses.tags#tag)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ChannelDB](evennia.comms.models#channeldb)
  - [ObjectDB](evennia.objects.models#objectdb)
  - [PlayerDB](evennia.players.models#playerdb)
  - [ScriptDB](evennia.scripts.models#scriptdb)
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [Msg](evennia.comms.models#msg)
  - [HelpEntry](evennia.help.models#helpentry)

_(classes found in this module are **bold**)_

-------------------

### search_channel_attribute

```python
search_channel_attribute(key=None, category=None, value=None, strvalue=None)
```
**Source:** [evennia/utils/search.py#L200](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L200)

> 


### search_channel_tag

```python
search_channel_tag(key=None, category=None)
```
**Source:** [evennia/utils/search.py#L222](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L222)

> 


### search_object_attribute

```python
search_object_attribute(key=None, category=None, value=None, strvalue=None)
```
**Source:** [evennia/utils/search.py#L194](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L194)

> 


### search_object_tag

```python
search_object_tag(key=None, category=None)
```
**Source:** [evennia/utils/search.py#L215](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L215)

> 


### search_player_attribute

```python
search_player_attribute(key=None, category=None, value=None, strvalue=None)
```
**Source:** [evennia/utils/search.py#L196](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L196)

> 


### search_player_tag

```python
search_player_tag(key=None, category=None)
```
**Source:** [evennia/utils/search.py#L218](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L218)

> 


### search_script_attribute

```python
search_script_attribute(key=None, category=None, value=None, strvalue=None)
```
**Source:** [evennia/utils/search.py#L198](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L198)

> 


### search_script_tag

```python
search_script_tag(key=None, category=None)
```
**Source:** [evennia/utils/search.py#L220](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L220)

> 


### search_object_tag

```python
search_object_tag(key=None, category=None)
```
**Source:** [evennia/utils/search.py#L215](https://github.com/evennia/evennia/blob/master/evennia/utils/search.py#L215)

> 





