
**Source:** [evennia/accounts/manager.py#L0](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L0) | **[^up](evennia.accounts)**

-------------------

The managers for the custom Account object and permissions.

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
    - _**[AccountDBManager](evennia.accounts.manager#accountdbmanager)**_
      - _**[AccountManager](evennia.accounts.manager#accountmanager)**_
- [SharedMemoryManager](evennia.utils.idmapper.manager#sharedmemorymanager)
  - [TypedObjectManager](evennia.typeclasses.managers#typedobjectmanager)
    - _**[AccountDBManager](evennia.accounts.manager#accountdbmanager)**_
      - _**[AccountManager](evennia.accounts.manager#accountmanager)**_
    - [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
      - _**[AccountManager](evennia.accounts.manager#accountmanager)**_

-------------------

*No functions found.*

-------------------

## AccountDBManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L16)]


 > This AccountManager implements methods for searching
 > and manipulating Accounts directly from the database.

 > Evennia-specific search methods (will return Characters if
 > possible or a Typeclass/list of Typeclassed objects, whereas
 > Django-general methods will return Querysets or database objects):

 > dbref (converter)
 > dbref_search
 > get_dbref_range
 > object_totals
 > typeclass_search
 > num_total_accounts
 > get_connected_accounts
 > get_recently_created_accounts
 > get_recently_connected_accounts
 > get_account_from_email
 > get_account_from_uid
 > get_account_from_name
 > account_search (equivalent to evennia.search_account)
 > #swap_character


#### AccountDBManager.db
 



### AccountDBManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/db/models/manager.py#L29)]

```python
__init__(self)
```








### AccountDBManager.search_account
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L143)]

```python
search_account(self, ostring, exact=True, typeclass=None)
```


 > Searches for a particular account by name or
 > database id.

#### Args:
 - **ostring** (str or int):  A key string or database id.
 - **exact** (bool, optional):  Only valid for string matches. If
  `True`, requires exact (non-case-sensitive) match,
  otherwise also match also keys containing the `ostring`
  (non-case-sensitive fuzzy match).
 - **typeclass** (str or Typeclass, optional):  Limit the search only to
  accounts of this typeclass.

### AccountDBManager.get_account_from_email
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L97)]

```python
get_account_from_email(self, uemail)
```


 > Search account by
 > Returns an account object based on email address.

#### Args:
 - **uemail** (str):  An email address to search for.

#### Returns:
 - **account** (Account):  A found account, if found.

### AccountDBManager.get_account_from_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L127)]

```python
get_account_from_name(self, uname)
```


 > Get account object based on name.

#### Args:
 - **uname** (str):  The Account name to search for.

#### Returns:
 - **account** (Account):  The found account.

### AccountDBManager.get_account_from_uid
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L111)]

```python
get_account_from_uid(self, uid)
```


 > Get an account by id.

#### Args:
 - **uid** (int):  Account database id.

#### Returns:
 - **account** (Account):  The result.

### AccountDBManager.get_connected_accounts
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L52)]

```python
get_connected_accounts(self)
```


 > Get all currently connected accounts.

#### Returns:
 - **count** (list):  Account objects with currently
  connected sessions.

### AccountDBManager.get_recently_connected_accounts
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L79)]

```python
get_recently_connected_accounts(self, days=7)
```


 > Get accounts recently connected to the game.

#### Args:
 - **days** (int, optional):  Number of days backwards to check

#### Returns:
 - **accounts** (list):  The Accounts connected to the game in the
  last `days` interval.

### AccountDBManager.get_recently_created_accounts
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L63)]

```python
get_recently_created_accounts(self, days=7)
```


 > Get accounts recently created.

#### Args:
 - **days** (int, optional):  How many days in the past "recently" means.

#### Returns:
 - **accounts** (list):  The Accounts created the last `days` interval.

### AccountDBManager.num_total_accounts
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L42)]

```python
num_total_accounts(self)
```


 > Get total number of accounts.

#### Returns:
 - **count** (int):  The total number of registered accounts.

### AccountDBManager.search_account
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L143)]

```python
search_account(self, ostring, exact=True, typeclass=None)
```


 > Searches for a particular account by name or
 > database id.

#### Args:
 - **ostring** (str or int):  A key string or database id.
 - **exact** (bool, optional):  Only valid for string matches. If
  `True`, requires exact (non-case-sensitive) match,
  otherwise also match also keys containing the `ostring`
  (non-case-sensitive fuzzy match).
 - **typeclass** (str or Typeclass, optional):  Limit the search only to
  accounts of this typeclass.



-------------------

## AccountManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L180)]





#### AccountManager.db
 



### AccountManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/db/models/manager.py#L29)]

```python
__init__(self)
```








### AccountManager.search_account
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L143)]

```python
search_account(self, ostring, exact=True, typeclass=None)
```


 > Searches for a particular account by name or
 > database id.

#### Args:
 - **ostring** (str or int):  A key string or database id.
 - **exact** (bool, optional):  Only valid for string matches. If
  `True`, requires exact (non-case-sensitive) match,
  otherwise also match also keys containing the `ostring`
  (non-case-sensitive fuzzy match).
 - **typeclass** (str or Typeclass, optional):  Limit the search only to
  accounts of this typeclass.

### AccountManager.get_account_from_email
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L97)]

```python
get_account_from_email(self, uemail)
```


 > Search account by
 > Returns an account object based on email address.

#### Args:
 - **uemail** (str):  An email address to search for.

#### Returns:
 - **account** (Account):  A found account, if found.

### AccountManager.get_account_from_name
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L127)]

```python
get_account_from_name(self, uname)
```


 > Get account object based on name.

#### Args:
 - **uname** (str):  The Account name to search for.

#### Returns:
 - **account** (Account):  The found account.

### AccountManager.get_account_from_uid
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L111)]

```python
get_account_from_uid(self, uid)
```


 > Get an account by id.

#### Args:
 - **uid** (int):  Account database id.

#### Returns:
 - **account** (Account):  The result.

### AccountManager.get_connected_accounts
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L52)]

```python
get_connected_accounts(self)
```


 > Get all currently connected accounts.

#### Returns:
 - **count** (list):  Account objects with currently
  connected sessions.

### AccountManager.get_recently_connected_accounts
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L79)]

```python
get_recently_connected_accounts(self, days=7)
```


 > Get accounts recently connected to the game.

#### Args:
 - **days** (int, optional):  Number of days backwards to check

#### Returns:
 - **accounts** (list):  The Accounts connected to the game in the
  last `days` interval.

### AccountManager.get_recently_created_accounts
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L63)]

```python
get_recently_created_accounts(self, days=7)
```


 > Get accounts recently created.

#### Args:
 - **days** (int, optional):  How many days in the past "recently" means.

#### Returns:
 - **accounts** (list):  The Accounts created the last `days` interval.

### AccountManager.num_total_accounts
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L42)]

```python
num_total_accounts(self)
```


 > Get total number of accounts.

#### Returns:
 - **count** (int):  The total number of registered accounts.

### AccountManager.search_account
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L143)]

```python
search_account(self, ostring, exact=True, typeclass=None)
```


 > Searches for a particular account by name or
 > database id.

#### Args:
 - **ostring** (str or int):  A key string or database id.
 - **exact** (bool, optional):  Only valid for string matches. If
  `True`, requires exact (non-case-sensitive) match,
  otherwise also match also keys containing the `ostring`
  (non-case-sensitive fuzzy match).
 - **typeclass** (str or Typeclass, optional):  Limit the search only to
  accounts of this typeclass.





