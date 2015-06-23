
**Source:** [evennia/players/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L0) | **[^up](evennia.players)**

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

- ModelAdmin
  - UserAdmin
    - _**[PlayerDBAdmin](evennia.players.admin#playerdbadmin)**_
- StackedInline
  - _**[PlayerInline](evennia.players.admin#playerinline)**_
- TabularInline
  - [AttributeInline](evennia.typeclasses.admin#attributeinline)
    - _**[PlayerAttributeInline](evennia.players.admin#playerattributeinline)**_
  - [TagInline](evennia.typeclasses.admin#taginline)
    - _**[PlayerTagInline](evennia.players.admin#playertaginline)**_
- AbstractUser
  - [PlayerDB](evennia.players.models#playerdb)
- ModelForm
  - UserChangeForm
    - _**[PlayerDBChangeForm](evennia.players.admin#playerdbchangeform)**_
  - UserCreationForm
    - _**[PlayerDBCreationForm](evennia.players.admin#playerdbcreationform)**_
  - _**[PlayerForm](evennia.players.admin#playerform)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [PlayerDB](evennia.players.models#playerdb)

-------------------

*No functions found.*

-------------------

## PlayerAttributeInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L177)]


 > Inline Player Attributes.


#### PlayerAttributeInline.declared_fieldsets
 


#### PlayerAttributeInline.media
 









-------------------

## PlayerDBAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L185)]


 > This is the main creation screen for Users/players


#### PlayerDBAdmin.declared_fieldsets
 


#### PlayerDBAdmin.media
 


#### PlayerDBAdmin.urls
 







### PlayerDBAdmin.save_model
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L227)]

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

## PlayerDBChangeForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L17)]


 > Modify the playerdb class.


#### PlayerDBChangeForm.changed_data
 


#### PlayerDBChangeForm.errors
 
 > Returns an ErrorDict for the data provided for the form

#### PlayerDBChangeForm.media
 







### PlayerDBChangeForm.clean_username
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L38)]

```python
clean_username(self)
```


 > Clean the username and check its existence.



-------------------

## PlayerDBCreationForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L52)]


 > Create a new PlayerDB instance.


#### PlayerDBCreationForm.changed_data
 


#### PlayerDBCreationForm.errors
 
 > Returns an ErrorDict for the data provided for the form

#### PlayerDBCreationForm.media
 







### PlayerDBCreationForm.clean_username
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L73)]

```python
clean_username(self)
```


 > Cleanup username.



-------------------

## PlayerForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L84)]


 > Defines how to display Players


#### PlayerForm.changed_data
 


#### PlayerForm.errors
 
 > Returns an ErrorDict for the data provided for the form

#### PlayerForm.media
 









-------------------

## PlayerInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L146)]


 > Inline creation of Player


#### PlayerInline.declared_fieldsets
 


#### PlayerInline.media
 









-------------------

## PlayerTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L169)]


 > Inline Player Tags.


#### PlayerTagInline.declared_fieldsets
 


#### PlayerTagInline.media
 











