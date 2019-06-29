
**Source:** [evennia/accounts/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L0) | **[^up](evennia.accounts)**

-------------------

*No documentation found for this module.*

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object
- ModelAdmin
  - UserAdmin
    - _**[AccountDBAdmin](evennia.accounts.admin#accountdbadmin)**_
- StackedInline
  - _**[AccountInline](evennia.accounts.admin#accountinline)**_
- TabularInline
  - [AttributeInline](evennia.typeclasses.admin#attributeinline)
    - _**[AccountAttributeInline](evennia.accounts.admin#accountattributeinline)**_
  - [TagInline](evennia.typeclasses.admin#taginline)
    - _**[AccountTagInline](evennia.accounts.admin#accounttaginline)**_
- AbstractUser
  - [AccountDB](evennia.accounts.models#accountdb)
- ModelForm
  - UserChangeForm
    - _**[AccountDBChangeForm](evennia.accounts.admin#accountdbchangeform)**_
  - UserCreationForm
    - _**[AccountDBCreationForm](evennia.accounts.admin#accountdbcreationform)**_
  - _**[AccountForm](evennia.accounts.admin#accountform)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [AccountDB](evennia.accounts.models#accountdb)

-------------------

*No functions found.*

-------------------

## AccountAttributeInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L179)]


 *Inline Account Attributes.*


#### AccountAttributeInline.media
 



### AccountAttributeInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/admin/options.py#L1995)]

```python
__init__(self, parent_model, admin_site)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## AccountDBAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L188)]


 *This is the main creation screen for Users/accounts*


#### AccountDBAdmin.media
 


#### AccountDBAdmin.urls
 



### AccountDBAdmin.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/admin/options.py#L574)]

```python
__init__(self, model, admin_site)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## AccountDBChangeForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L18)]


 *Modify the accountdb class.*


#### AccountDBChangeForm.errors
 
 *Return an ErrorDict for the data provided for the form.*

#### AccountDBChangeForm.media
 



### AccountDBChangeForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/auth/forms.py#L140)]

```python
__init__(self, *args, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## AccountDBCreationForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L53)]


 *Create a new AccountDB instance.*


#### AccountDBCreationForm.errors
 
 *Return an ErrorDict for the data provided for the form.*

#### AccountDBCreationForm.media
 



### AccountDBCreationForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/auth/forms.py#L91)]

```python
__init__(self, *args, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## AccountForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L85)]


 *Defines how to display Accounts*


#### AccountForm.errors
 
 *Return an ErrorDict for the data provided for the form.*

#### AccountForm.media
 



### AccountForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/forms/models.py#L279)]

```python
__init__(self, data=None, files=None, auto_id="id_%s", prefix=None, \
    initial=None, \
    error_class=<class 'django.forms.utils.ErrorList'>, \
    label_suffix=None, empty_permitted=False, instance=None, \
    use_required_attribute=None, renderer=None)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## AccountInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L147)]


 *Inline creation of Account*


#### AccountInline.media
 



### AccountInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/admin/options.py#L1995)]

```python
__init__(self, parent_model, admin_site)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## AccountTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L170)]


 *Inline Account Tags.*


#### AccountTagInline.media
 



### AccountTagInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/contrib/admin/options.py#L1995)]

```python
__init__(self, parent_model, admin_site)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









