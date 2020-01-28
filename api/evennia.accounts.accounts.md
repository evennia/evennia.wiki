
**Source:** [evennia/accounts/accounts.py#L0](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L0) | **[^up](evennia.accounts)**

-------------------

Typeclass for Account objects

Note that this object is primarily intended to
store OOC information, not game info! This
object represents the actual user (not their
character) and has NO actual precence in the
game world (this is handled by the associated
character object, so you should customize that
instead for most things).

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Exception
  - ImproperlyConfigured
  - ValidationError
- object
  - _**[AccountSessionHandler](evennia.accounts.accounts#accountsessionhandler)**_
  - [CmdSetHandler](evennia.commands.cmdsethandler#cmdsethandler)
  - [ScriptHandler](evennia.scripts.scripthandler#scripthandler)
  - [Throttle](evennia.server.throttle#throttle)
  - [OptionHandler](evennia.utils.optionhandler#optionhandler)
  - [lazy_property](evennia.utils.utils#lazy_property)
- AbstractUser
  - [AccountDB](evennia.accounts.models#accountdb)
    - _**[DefaultAccount](evennia.accounts.accounts#defaultaccount)**_
      - _**[DefaultGuest](evennia.accounts.accounts#defaultguest)**_
- [AccountDBManager](evennia.accounts.manager#accountdbmanager)
  - [AccountManager](evennia.accounts.manager#accountmanager)
- [AttributeHandler](evennia.typeclasses.attributes#attributehandler)
  - [NickHandler](evennia.typeclasses.attributes#nickhandler)
- [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
  - [AccountManager](evennia.accounts.manager#accountmanager)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [AccountDB](evennia.accounts.models#accountdb)
    - _**[DefaultAccount](evennia.accounts.accounts#defaultaccount)**_
      - _**[DefaultGuest](evennia.accounts.accounts#defaultguest)**_
  - [ChannelDB](evennia.comms.models#channeldb)
  - [ObjectDB](evennia.objects.models#objectdb)
- [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
  - [TypeclassBase](evennia.typeclasses.models#typeclassbase)
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

-------------------

*No functions found.*

-------------------

## AccountSessionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L62)]


 *Manages the session(s) attached to an account.*



### AccountSessionHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L68)]

```python
__init__(self, account)
```


 *Initializes the handler.*

#### Args:
 - **account** (Account):  The Account on which this handler is defined.







-------------------

## DefaultAccount
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L120)]


 *This is the base Typeclass for all Accounts. Accounts represent*
 *the person playing the game and tracks account info, password*
 *etc. They are OOC entities without presence in-game. An Account*
 *can connect to a Character Object in order to "enter" the*
 *game.*

 *Account Typeclass API:*

 ** Available properties (only available on initiated typeclass objects)*

- key (string) - name of account
- name (string)- wrapper for user.username
- aliases (list of strings) - aliases to the object. Will be saved to
  database as AliasDB entries but returned as strings.
- dbref (int, read-only) - unique #id-number. Also "id" can be used.
- date_created (string) - time stamp of object creation
- permissions (list of strings) - list of permission strings
- user (User, read-only) - django User authorization object
- obj (Object) - game object controlled by account. 'character' can also
  be used.
- sessions (list of Sessions) - sessions connected to this account
- is_superuser (bool, read-only) - if the connected user is a superuser

 ** Handlers*

- locks - lock-handler: use locks.add() to add new lock strings
- db - attribute-handler: store/retrieve database attributes on this
  self.db.myattr=val, val=self.db.myattr
- ndb - non-persistent attribute handler: same as db but does not
  create a database entry when storing data
- scripts - script-handler. Add new scripts to object with scripts.add()
- cmdset - cmdset-handler. Use cmdset.add() to add new cmdsets to object
- nicks - nick-handler. New nicks with nicks.add().

 ** Helper methods*

- msg(text=None, from_obj=None, session=None, options=None, **kwargs)
- execute_cmd(raw_string)
- search(ostring, global_search=False, attribute_name=None,
  use_nicks=False, location=None,
  ignore_errors=False, account=False)
- is_typeclass(typeclass, exact=False)
- swap_typeclass(new_typeclass, clean_attributes=False, no_default=True)
- access(accessing_obj, access_type='read', default=False, no_superuser_bypass=False)
- check_permstring(permstring)

 ** Hook methods*

basetype_setup()
at_account_creation()

> note that the following hooks are also found on Objects and are
  usually handled on the character level:

- at_init()
- at_access()
- at_cmdset_get(**kwargs)
- at_first_login()
- at_post_login(session=None)
- at_disconnect()
- at_message_receive()
- at_message_send()
- at_server_reload()
- at_server_shutdown()




#### DefaultAccount.character
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### DefaultAccount.characters
 


#### DefaultAccount.cmdset_storage
 
 *Getter. Allows for value = self.name. Returns a list of cmdset_storage.*

#### DefaultAccount.connection_time
 
 *Returns the maximum connection time of all connected sessions*
 *in seconds. Returns nothing if there are no sessions.*

#### DefaultAccount.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DefaultAccount.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultAccount.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DefaultAccount.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DefaultAccount.idle_time
 
 *Returns the idle time of the least idle session in seconds. If*
 *no sessions are connected it returns nothing.*

#### DefaultAccount.is_anonymous
 
 *Always return False. This is a way of comparing User objects to*
 *anonymous users.*

#### DefaultAccount.is_authenticated
 
 *Always return True. This is a way to tell if the user has been*
 *authenticated in templates.*

#### DefaultAccount.is_bot
 
 *A wrapper for getting database field `db_is_bot`.*

#### DefaultAccount.is_connected
 
 *A wrapper for getting database field `db_is_connected`.*

#### DefaultAccount.key
 


#### DefaultAccount.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DefaultAccount.name
 


#### DefaultAccount.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DefaultAccount.pk
 


#### DefaultAccount.puppet
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### DefaultAccount.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*

#### DefaultAccount.uid
 
 *Getter. Retrieves the user id*


### DefaultAccount.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L266)]

```python
__init__(self, *args, **kwargs)
```


 *The `__init__` method of typeclasses is the core operational*
 *code of the typeclass system, where it dynamically re-applies*
 *a class based on the db_typeclass_path database field rather*
 *than use the one in the model.*

#### Args:
  Passed through to parent.

#### Kwargs:
  Passed through to parent.

#### Notes:
  The loading mechanism will attempt the following steps:

  1. Attempt to load typeclass given on command line
  2. Attempt to load typeclass stored in db_typeclass_path
  3. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  4. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  5. If everything else fails, use the database model.

  Normal operation is to load successfully at either step 1
  or 2 depending on how the class was called. Tracebacks
  will be logged for every step the loader must take beyond
  2.




#### DefaultAccount.cmdset
 *Handler*
#### DefaultAccount.nicks
 *Handler*
#### DefaultAccount.options
 *Handler*
#### DefaultAccount.scripts
 *Handler*
#### DefaultAccount.sessions
 *Handler*

### DefaultAccount.authenticate
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L463)]

```python
authenticate(cls, username, password, ip="", **kwargs)
```


 *Checks the given username/password against the database to see if the*
 *credentials are valid.*

 *Note that this simply checks credentials and returns a valid reference*
 *to the user-- it does not log them in!*

 *To finish the job:*
 *After calling this from a Command, associate the account with a Session:*
 *- session.sessionhandler.login(session, account)*

 *...or after calling this from a View, associate it with an HttpRequest:*
 *- django.contrib.auth.login(account, request)*

#### Args:
 - **username** (str):  Username of account
 - **password** (str):  Password of account
 - **ip** (str, optional):  IP address of client

#### Kwargs:
 - **session** (Session, optional):  Session requesting authentication

#### Returns:
 - **account** (DefaultAccount, None):  Account whose credentials were
  provided if not banned.
 - **errors** (list):  Error messages of any failures.

### DefaultAccount.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L652)]

```python
create(cls, *args, **kwargs)
```


 *Creates an Account (or Account/Character pair for MULTISESSION_MODE<2)*
 *with default (or overridden) permissions and having joined them to the*
 *appropriate default channels.*

#### Kwargs:
 - **username** (str):  Username of Account owner
 - **password** (str):  Password of Account owner
 - **email** (str, optional):  Email address of Account owner
 - **ip** (str, optional):  IP address of requesting connection
 - **guest** (bool, optional):  Whether or not this is to be a Guest account

 - **permissions** (str, optional):  Default permissions for the Account
 - **typeclass** (str, optional):  Typeclass to use for new Account
 - **character_typeclass** (str, optional):  Typeclass to use for new char
  when applicable.

#### Returns:
 - **account** (Account):  Account if successfully created; None if not
 - **errors** (list):  List of error messages in string form

### DefaultAccount.get_username_validators
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L435)]

```python
get_username_validators(cls, validator_config=[{'NAME': 'django.contrib.auth.validators.ASCIIUsernameValidator'}, \
    {'NAME': 'django.core.validators.MinLengthValidator', \
    'OPTIONS': {'limit_value': 3}}, \
    {'NAME': 'django.core.validators.MaxLengthValidator', \
    'OPTIONS': {'limit_value': 30}}, {'NAME': 'evennia.server.validators.EvenniaUsernameAvailabilityValidator'}])
```


 *Retrieves and instantiates validators for usernames.*

#### Args:
 - **validator_config** (list):  List of dicts comprising the battery of
  validators to apply to a username.

#### Returns:
 - **validators** (list):  List of instantiated Validator objects.

### DefaultAccount.is_banned
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L408)]

```python
is_banned(cls, **kwargs)
```


 *Checks if a given username or IP is banned.*

#### Kwargs:
 - **ip** (str, optional):  IP address.
 - **username** (str, optional):  Username.

#### Returns:
 - **is_banned** (bool):  Whether either is banned or not.

### DefaultAccount.normalize_username
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L544)]

```python
normalize_username(cls, username)
```


 *Django: Applies NFKC Unicode normalization to usernames so that visually*
 *identical characters with different Unicode code points are considered*
 *identical.*

 *(This deals with the Turkish "i" problem and similar*
 *annoyances. Only relevant if you go out of your way to allow Unicode*
 *usernames though-- Evennia accepts ASCII by default.)*

 *In this case we're simply piggybacking on this feature to apply*
 *additional normalization per Evennia's standards.*

### DefaultAccount.validate_password
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L603)]

```python
validate_password(cls, password, account=None)
```


 *Checks the given password against the list of Django validators enabled*
 *in the server.conf file.*

#### Args:
 - **password** (str):  Password to validate

#### Kwargs:
 - **account** (DefaultAccount, optional):  Account object to validate the
  password for. Optional, but Django includes some validators to
  do things like making sure users aren't setting passwords to the
  same value as their username. If left blank, these user-specific
  checks are skipped.

#### Returns:
 - **valid** (bool):  Whether or not the password passed validation
 - **error** (ValidationError, None):  Any validation error(s) raised. Multiple
  errors can be nested within a single object.

### DefaultAccount.validate_username
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L565)]

```python
validate_username(cls, username)
```


 *Checks the given username against the username validator associated with*
 *Account objects, and also checks the database to make sure it is unique.*

#### Args:
 - **username** (str):  Username to validate

#### Returns:
 - **valid** (bool):  Whether or not the password passed validation
 - **errors** (list):  Error messages of any failures



-------------------

## DefaultGuest
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L1493)]


 *This class is used for guest logins. Unlike Accounts, Guests and*
 *their characters are deleted after disconnection.*


#### DefaultGuest.character
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### DefaultGuest.characters
 


#### DefaultGuest.cmdset_storage
 
 *Getter. Allows for value = self.name. Returns a list of cmdset_storage.*

#### DefaultGuest.connection_time
 
 *Returns the maximum connection time of all connected sessions*
 *in seconds. Returns nothing if there are no sessions.*

#### DefaultGuest.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DefaultGuest.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultGuest.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DefaultGuest.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DefaultGuest.idle_time
 
 *Returns the idle time of the least idle session in seconds. If*
 *no sessions are connected it returns nothing.*

#### DefaultGuest.is_anonymous
 
 *Always return False. This is a way of comparing User objects to*
 *anonymous users.*

#### DefaultGuest.is_authenticated
 
 *Always return True. This is a way to tell if the user has been*
 *authenticated in templates.*

#### DefaultGuest.is_bot
 
 *A wrapper for getting database field `db_is_bot`.*

#### DefaultGuest.is_connected
 
 *A wrapper for getting database field `db_is_connected`.*

#### DefaultGuest.key
 


#### DefaultGuest.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DefaultGuest.name
 


#### DefaultGuest.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DefaultGuest.pk
 


#### DefaultGuest.puppet
 
 *This is a legacy convenience link for use with `MULTISESSION_MODE`.*

##### Returns:
 - **puppets** (Object or list):  Users of `MULTISESSION_MODE` 0 or 1 will
  always get the first puppet back. Users of higher `MULTISESSION_MODE`s will
  get a list of all puppeted objects.

#### DefaultGuest.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*

#### DefaultGuest.uid
 
 *Getter. Retrieves the user id*


### DefaultGuest.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L266)]

```python
__init__(self, *args, **kwargs)
```


 *The `__init__` method of typeclasses is the core operational*
 *code of the typeclass system, where it dynamically re-applies*
 *a class based on the db_typeclass_path database field rather*
 *than use the one in the model.*

#### Args:
  Passed through to parent.

#### Kwargs:
  Passed through to parent.

#### Notes:
  The loading mechanism will attempt the following steps:

  1. Attempt to load typeclass given on command line
  2. Attempt to load typeclass stored in db_typeclass_path
  3. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  4. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  5. If everything else fails, use the database model.

  Normal operation is to load successfully at either step 1
  or 2 depending on how the class was called. Tracebacks
  will be logged for every step the loader must take beyond
  2.




#### DefaultGuest.cmdset
 *Handler*
#### DefaultGuest.nicks
 *Handler*
#### DefaultGuest.options
 *Handler*
#### DefaultGuest.scripts
 *Handler*
#### DefaultGuest.sessions
 *Handler*

### DefaultGuest.authenticate
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L1507)]

```python
authenticate(cls, **kwargs)
```


 *Gets or creates a Guest account object.*

#### Kwargs:
 - **ip** (str, optional):  IP address of requestor; used for ban checking,
  throttling and logging

#### Returns:
 - **account** (Object):  Guest account object, if available
 - **errors** (list):  List of error messages accrued during this request.

### DefaultGuest.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L1499)]

```python
create(cls, **kwargs)
```


 *Forwards request to cls.authenticate(); returns a DefaultGuest object*
 *if one is available for use.*

### DefaultGuest.get_username_validators
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L435)]

```python
get_username_validators(cls, validator_config=[{'NAME': 'django.contrib.auth.validators.ASCIIUsernameValidator'}, \
    {'NAME': 'django.core.validators.MinLengthValidator', \
    'OPTIONS': {'limit_value': 3}}, \
    {'NAME': 'django.core.validators.MaxLengthValidator', \
    'OPTIONS': {'limit_value': 30}}, {'NAME': 'evennia.server.validators.EvenniaUsernameAvailabilityValidator'}])
```


 *Retrieves and instantiates validators for usernames.*

#### Args:
 - **validator_config** (list):  List of dicts comprising the battery of
  validators to apply to a username.

#### Returns:
 - **validators** (list):  List of instantiated Validator objects.

### DefaultGuest.is_banned
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L408)]

```python
is_banned(cls, **kwargs)
```


 *Checks if a given username or IP is banned.*

#### Kwargs:
 - **ip** (str, optional):  IP address.
 - **username** (str, optional):  Username.

#### Returns:
 - **is_banned** (bool):  Whether either is banned or not.

### DefaultGuest.normalize_username
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L544)]

```python
normalize_username(cls, username)
```


 *Django: Applies NFKC Unicode normalization to usernames so that visually*
 *identical characters with different Unicode code points are considered*
 *identical.*

 *(This deals with the Turkish "i" problem and similar*
 *annoyances. Only relevant if you go out of your way to allow Unicode*
 *usernames though-- Evennia accepts ASCII by default.)*

 *In this case we're simply piggybacking on this feature to apply*
 *additional normalization per Evennia's standards.*

### DefaultGuest.validate_password
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L603)]

```python
validate_password(cls, password, account=None)
```


 *Checks the given password against the list of Django validators enabled*
 *in the server.conf file.*

#### Args:
 - **password** (str):  Password to validate

#### Kwargs:
 - **account** (DefaultAccount, optional):  Account object to validate the
  password for. Optional, but Django includes some validators to
  do things like making sure users aren't setting passwords to the
  same value as their username. If left blank, these user-specific
  checks are skipped.

#### Returns:
 - **valid** (bool):  Whether or not the password passed validation
 - **error** (ValidationError, None):  Any validation error(s) raised. Multiple
  errors can be nested within a single object.

### DefaultGuest.validate_username
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/accounts.py#L565)]

```python
validate_username(cls, username)
```


 *Checks the given username against the username validator associated with*
 *Account objects, and also checks the database to make sure it is unique.*

#### Args:
 - **username** (str):  Username to validate

#### Returns:
 - **valid** (bool):  Whether or not the password passed validation
 - **errors** (list):  Error messages of any failures





