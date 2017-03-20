
**Source:** [evennia/players/manager.py#L0](https://github.com/evennia/evennia/blob/master/evennia/players/manager.py#L0) | **[^up](evennia.players)**

-------------------

The managers for the custom Player object and permissions.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- BaseUserManager
  - UserManager
    - _**[PlayerDBManager](evennia.players.manager#playerdbmanager)**_
      - _**[PlayerManager](evennia.players.manager#playermanager)**_
- [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
  - [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
    - _**[PlayerDBManager](evennia.players.manager#playerdbmanager)**_
      - _**[PlayerManager](evennia.players.manager#playermanager)**_
    - [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
      - _**[PlayerManager](evennia.players.manager#playermanager)**_

-------------------

*No functions found.*

-------------------

## PlayerDBManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/manager.py#L19)]


 > This PlayerManager implements methods for searching
 > and manipulating Players directly from the database.

 > Evennia-specific search methods (will return Characters if
 > possible or a Typeclass/list of Typeclassed objects, whereas
 > Django-general methods will return Querysets or database objects):

 > dbref (converter)
 > dbref_search
 > get_dbref_range
 > object_totals
 > typeclass_search
 > num_total_players
 > get_connected_players
 > get_recently_created_players
 > get_recently_connected_players
 > get_player_from_email
 > get_player_from_uid
 > get_player_from_name
 > player_search (equivalent to evennia.search_player)
 > #swap_character


#### PlayerDBManager.db
 



### PlayerDBManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/vienv/local/lib/python2.7/site-packages/django/db/models/manager.py#L65)]

```python
__init__(self)
```








### PlayerDBManager.get_connected_players
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
get_connected_players(self, *args, **kwargs)
```


 > Get all currently connected players.

#### Returns:
 - **count** (list):  Player objects with currently
  connected sessions.

### PlayerDBManager.get_player_from_email
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L41)]

```python
get_player_from_email(self, *args, **kwargs)
```


 > Search player by
 > Returns a player object based on email address.

#### Args:
 - **uemail** (str):  An email address to search for.

#### Returns:
 - **player** (Player):  A found player, if found.

### PlayerDBManager.get_player_from_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L41)]

```python
get_player_from_name(self, *args, **kwargs)
```


 > Get player object based on name.

#### Args:
 - **uname** (str):  The Player name to search for.

#### Returns:
 - **player** (Player):  The found player.

### PlayerDBManager.get_player_from_uid
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L41)]

```python
get_player_from_uid(self, *args, **kwargs)
```


 > Get a player by id.

#### Args:
 - **uid** (int):  Player database id.

#### Returns:
 - **player** (Player):  The result.

### PlayerDBManager.get_recently_connected_players
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
get_recently_connected_players(self, *args, **kwargs)
```


 > Get players recently connected to the game.

#### Args:
 - **days** (int, optional):  Number of days backwards to check

#### Returns:
 - **players** (list):  The Players connected to the game in the
  last `days` interval.

### PlayerDBManager.get_recently_created_players
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
get_recently_created_players(self, *args, **kwargs)
```


 > Get players recently created.

#### Args:
 - **days** (int, optional):  How many days in the past "recently" means.

#### Returns:
 - **players** (list):  The Players created the last `days` interval.

### PlayerDBManager.num_total_players
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/manager.py#L44)]

```python
num_total_players(self)
```


 > Get total number of players.

#### Returns:
 - **count** (int):  The total number of registered players.

### PlayerDBManager.search_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
search_player(self, *args, **kwargs)
```


 > Searches for a particular player by name or
 > database id.

#### Args:
 - **ostring** (str or int):  A key string or database id.
 - **exact** (bool, optional):  Only valid for string matches. If
  `True`, requires exact (non-case-sensitive) match,
  otherwise also match also keys containing the `ostring`
  (non-case-sensitive fuzzy match).
 - **typeclass** (str or Typeclass, optional):  Limit the search only to
  players of this typeclass.

### PlayerDBManager.search_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
search_player(self, *args, **kwargs)
```


 > Searches for a particular player by name or
 > database id.

#### Args:
 - **ostring** (str or int):  A key string or database id.
 - **exact** (bool, optional):  Only valid for string matches. If
  `True`, requires exact (non-case-sensitive) match,
  otherwise also match also keys containing the `ostring`
  (non-case-sensitive fuzzy match).
 - **typeclass** (str or Typeclass, optional):  Limit the search only to
  players of this typeclass.



-------------------

## PlayerManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/manager.py#L188)]





#### PlayerManager.db
 



### PlayerManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/vienv/local/lib/python2.7/site-packages/django/db/models/manager.py#L65)]

```python
__init__(self)
```








### PlayerManager.get_connected_players
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
get_connected_players(self, *args, **kwargs)
```


 > Get all currently connected players.

#### Returns:
 - **count** (list):  Player objects with currently
  connected sessions.

### PlayerManager.get_player_from_email
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L41)]

```python
get_player_from_email(self, *args, **kwargs)
```


 > Search player by
 > Returns a player object based on email address.

#### Args:
 - **uemail** (str):  An email address to search for.

#### Returns:
 - **player** (Player):  A found player, if found.

### PlayerManager.get_player_from_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L41)]

```python
get_player_from_name(self, *args, **kwargs)
```


 > Get player object based on name.

#### Args:
 - **uname** (str):  The Player name to search for.

#### Returns:
 - **player** (Player):  The found player.

### PlayerManager.get_player_from_uid
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L41)]

```python
get_player_from_uid(self, *args, **kwargs)
```


 > Get a player by id.

#### Args:
 - **uid** (int):  Player database id.

#### Returns:
 - **player** (Player):  The result.

### PlayerManager.get_recently_connected_players
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
get_recently_connected_players(self, *args, **kwargs)
```


 > Get players recently connected to the game.

#### Args:
 - **days** (int, optional):  Number of days backwards to check

#### Returns:
 - **players** (list):  The Players connected to the game in the
  last `days` interval.

### PlayerManager.get_recently_created_players
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
get_recently_created_players(self, *args, **kwargs)
```


 > Get players recently created.

#### Args:
 - **days** (int, optional):  How many days in the past "recently" means.

#### Returns:
 - **players** (list):  The Players created the last `days` interval.

### PlayerManager.num_total_players
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/manager.py#L44)]

```python
num_total_players(self)
```


 > Get total number of players.

#### Returns:
 - **count** (int):  The total number of registered players.

### PlayerManager.search_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
search_player(self, *args, **kwargs)
```


 > Searches for a particular player by name or
 > database id.

#### Args:
 - **ostring** (str or int):  A key string or database id.
 - **exact** (bool, optional):  Only valid for string matches. If
  `True`, requires exact (non-case-sensitive) match,
  otherwise also match also keys containing the `ostring`
  (non-case-sensitive fuzzy match).
 - **typeclass** (str or Typeclass, optional):  Limit the search only to
  players of this typeclass.

### PlayerManager.search_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L25)]

```python
search_player(self, *args, **kwargs)
```


 > Searches for a particular player by name or
 > database id.

#### Args:
 - **ostring** (str or int):  A key string or database id.
 - **exact** (bool, optional):  Only valid for string matches. If
  `True`, requires exact (non-case-sensitive) match,
  otherwise also match also keys containing the `ostring`
  (non-case-sensitive fuzzy match).
 - **typeclass** (str or Typeclass, optional):  Limit the search only to
  players of this typeclass.





