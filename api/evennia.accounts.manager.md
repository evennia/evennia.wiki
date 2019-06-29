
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


 *This AccountManager implements methods for searching*
 *and manipulating Accounts directly from the database.*

 *Evennia-specific search methods (will return Characters if*
 *possible or a Typeclass/list of Typeclassed objects, whereas*
 *Django-general methods will return Querysets or database objects):*

 *dbref (converter)*
 *dbref_search*
 *get_dbref_range*
 *object_totals*
 *typeclass_search*
 *num_total_accounts*
 *get_connected_accounts*
 *get_recently_created_accounts*
 *get_recently_connected_accounts*
 *get_account_from_email*
 *get_account_from_uid*
 *get_account_from_name*
 *account_search (equivalent to evennia.search_account)*


#### AccountDBManager.db
 



### AccountDBManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/db/models/manager.py#L26)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## AccountManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/manager.py#L179)]


 *This AccountManager implements methods for searching*
 *and manipulating Accounts directly from the database.*

 *Evennia-specific search methods (will return Characters if*
 *possible or a Typeclass/list of Typeclassed objects, whereas*
 *Django-general methods will return Querysets or database objects):*

 *dbref (converter)*
 *dbref_search*
 *get_dbref_range*
 *object_totals*
 *typeclass_search*
 *num_total_accounts*
 *get_connected_accounts*
 *get_recently_created_accounts*
 *get_recently_connected_accounts*
 *get_account_from_email*
 *get_account_from_uid*
 *get_account_from_name*
 *account_search (equivalent to evennia.search_account)*


#### AccountManager.db
 



### AccountManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/db/models/manager.py#L26)]

```python
__init__(self)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









