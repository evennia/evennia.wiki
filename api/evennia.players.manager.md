
----------------
|[evennia/players/manager.py#L0](https://github.com/evennia/evennia/blob/master/evennia/players/manager.py#L0) | **[^up](evennia.players)** |
----------------

(_**bold**_ classes are found in this module)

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

> The managers for the custom Player object and permissions.

-------------------

## PlayerDBManager

--------
|[evennia/players/manager.py#L18](https://github.com/evennia/evennia/blob/master/evennia/players/manager.py#L18)|
--------

> This PlayerManager implements methods for searching
> and manipulating Players directly from the database.
> 
> Evennia-specific search methods (will return Characters if
> possible or a Typeclass/list of Typeclassed objects, whereas
> Django-general methods will return Querysets or database objects):
> 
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





### PlayerDBManager.get_connected_players

```python
get_connected_players(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Returns a list of player objects with currently connected users/players.

### PlayerDBManager.get_player_from_email

```python
get_player_from_email(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L34](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L34)|
--------

> Returns a player object when given an email address.

### PlayerDBManager.get_player_from_name

```python
get_player_from_name(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L34](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L34)|
--------

> Get player object based on name

### PlayerDBManager.get_player_from_uid

```python
get_player_from_uid(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L34](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L34)|
--------

> Returns a player object based on User id.

### PlayerDBManager.get_recently_connected_players

```python
get_recently_connected_players(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Returns a QuerySet containing the player accounts that have been
> connected within the last <days> days.
> 
> days - number of days backwards to check

### PlayerDBManager.get_recently_created_players

```python
get_recently_created_players(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Returns a QuerySet containing the player User accounts that have been
> connected within the last <days> days.

### PlayerDBManager.num_total_players

```python
num_total_players(self)
```
--------
|[evennia/players/manager.py#L43](https://github.com/evennia/evennia/blob/master/evennia/players/manager.py#L43)|
--------

> Returns the total number of registered players.

### PlayerDBManager.player_search

```python
player_search(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Searches for a particular player by name or
> database id.
> 
> ostring - a string or database id.
> exact - allow for a partial match



-------------------

## PlayerManager

--------
|[evennia/players/manager.py#L154](https://github.com/evennia/evennia/blob/master/evennia/players/manager.py#L154)|
--------

> 





### PlayerManager.get_connected_players

```python
get_connected_players(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Returns a list of player objects with currently connected users/players.

### PlayerManager.get_player_from_email

```python
get_player_from_email(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L34](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L34)|
--------

> Returns a player object when given an email address.

### PlayerManager.get_player_from_name

```python
get_player_from_name(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L34](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L34)|
--------

> Get player object based on name

### PlayerManager.get_player_from_uid

```python
get_player_from_uid(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L34](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L34)|
--------

> Returns a player object based on User id.

### PlayerManager.get_recently_connected_players

```python
get_recently_connected_players(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Returns a QuerySet containing the player accounts that have been
> connected within the last <days> days.
> 
> days - number of days backwards to check

### PlayerManager.get_recently_created_players

```python
get_recently_created_players(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Returns a QuerySet containing the player User accounts that have been
> connected within the last <days> days.

### PlayerManager.num_total_players

```python
num_total_players(self)
```
--------
|[evennia/players/manager.py#L43](https://github.com/evennia/evennia/blob/master/evennia/players/manager.py#L43)|
--------

> Returns the total number of registered players.

### PlayerManager.player_search

```python
player_search(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/managers.py#L24](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/managers.py#L24)|
--------

> Searches for a particular player by name or
> database id.
> 
> ostring - a string or database id.
> exact - allow for a partial match





