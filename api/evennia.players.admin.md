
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L158)]





#### declared_fieldsets
 


#### media
 









-------------------

## PlayerDBAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L162)]


 > This is the main creation screen for Users/players


#### declared_fieldsets
 


#### media
 


#### urls
 







### PlayerDBAdmin.save_model
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L203)]

```python
save_model(self, request, obj, form, change)
```






-------------------

## PlayerDBChangeForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L17)]





#### changed_data
 


#### errors
 
 > Returns an ErrorDict for the data provided for the form

#### media
 







### PlayerDBChangeForm.clean_username
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L35)]

```python
clean_username(self)
```






-------------------

## PlayerDBCreationForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L45)]





#### changed_data
 


#### errors
 
 > Returns an ErrorDict for the data provided for the form

#### media
 







### PlayerDBCreationForm.clean_username
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L63)]

```python
clean_username(self)
```






-------------------

## PlayerForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L71)]


 > Defines how to display Players


#### changed_data
 


#### errors
 
 > Returns an ErrorDict for the data provided for the form

#### media
 









-------------------

## PlayerInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L132)]


 > Inline creation of Player


#### declared_fieldsets
 


#### media
 









-------------------

## PlayerTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L154)]





#### declared_fieldsets
 


#### media
 











