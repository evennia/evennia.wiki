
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

- object (_builtin_)
  - newobject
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


 > Inline Account Attributes.


#### AccountAttributeInline.media
 



### AccountAttributeInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L1844)]

```python
__init__(self, parent_model, admin_site)
```










-------------------

## AccountDBAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L188)]


 > This is the main creation screen for Users/accounts


#### AccountDBAdmin.media
 


#### AccountDBAdmin.urls
 



### AccountDBAdmin.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L522)]

```python
__init__(self, model, admin_site)
```








### AccountDBAdmin.response_add
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L248)]

```python
response_add(self, request, obj, post_url_continue=None)
```




### AccountDBAdmin.save_model
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L230)]

```python
save_model(self, request, obj, form, change)
```


 > Custom save actions.

#### Args:
 - **request** (Request):  Incoming request.
 - **obj** (Object):  Object to save.
 - **form** (Form):  Related form instance.
 - **change** (bool):  False if this is a new save and not an update.



-------------------

## AccountDBChangeForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L18)]


 > Modify the accountdb class.


#### AccountDBChangeForm.errors
 
 > Returns an ErrorDict for the data provided for the form

#### AccountDBChangeForm.media
 



### AccountDBChangeForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/auth/forms.py#L132)]

```python
__init__(self, *args, **kwargs)
```








### AccountDBChangeForm.clean_username
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L39)]

```python
clean_username(self)
```


 > Clean the username and check its existence.



-------------------

## AccountDBCreationForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L53)]


 > Create a new AccountDB instance.


#### AccountDBCreationForm.errors
 
 > Returns an ErrorDict for the data provided for the form

#### AccountDBCreationForm.media
 



### AccountDBCreationForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/auth/forms.py#L92)]

```python
__init__(self, *args, **kwargs)
```








### AccountDBCreationForm.clean_username
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L74)]

```python
clean_username(self)
```


 > Cleanup username.



-------------------

## AccountForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L85)]


 > Defines how to display Accounts


#### AccountForm.errors
 
 > Returns an ErrorDict for the data provided for the form

#### AccountForm.media
 



### AccountForm.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/forms/models.py#L290)]

```python
__init__(self, data=None, files=None, auto_id="id_%s", prefix=None, \
    initial=None, \
    error_class=<class 'django.forms.utils.ErrorList'>, \
    label_suffix=None, empty_permitted=False, instance=None, \
    use_required_attribute=None)
```










-------------------

## AccountInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L147)]


 > Inline creation of Account


#### AccountInline.media
 



### AccountInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L1844)]

```python
__init__(self, parent_model, admin_site)
```










-------------------

## AccountTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/accounts/admin.py#L170)]


 > Inline Account Tags.


#### AccountTagInline.media
 



### AccountTagInline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/contrib/admin/options.py#L1844)]

```python
__init__(self, parent_model, admin_site)
```












