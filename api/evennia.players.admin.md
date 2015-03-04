
**Source:** [evennia/players/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L0) | **[^up](evennia.players)**

-------------------

> 

-------------------

**Module functions**



-------------------

 **Module classes**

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

_(classes found in this module are **bold**)_

-------------------



-------------------

## PlayerAttributeInline

**Source:** [evennia/players/admin.py#L158](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L158)

> 







-------------------

## PlayerDBAdmin

**Source:** [evennia/players/admin.py#L162](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L162)

> This is the main creation screen for Users/players





### PlayerDBAdmin.save_model

```python
save_model(self, request, obj, form, change=None)
```
**Source:** [evennia/players/admin.py#L203](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L203)

> 



-------------------

## PlayerDBChangeForm

**Source:** [evennia/players/admin.py#L17](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L17)

> 





### PlayerDBChangeForm.clean_username

```python
clean_username(self)
```
**Source:** [evennia/players/admin.py#L35](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L35)

> 



-------------------

## PlayerDBCreationForm

**Source:** [evennia/players/admin.py#L45](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L45)

> 





### PlayerDBCreationForm.clean_username

```python
clean_username(self)
```
**Source:** [evennia/players/admin.py#L63](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L63)

> 



-------------------

## PlayerForm

**Source:** [evennia/players/admin.py#L71](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L71)

> Defines how to display Players







-------------------

## PlayerInline

**Source:** [evennia/players/admin.py#L132](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L132)

> Inline creation of Player







-------------------

## PlayerTagInline

**Source:** [evennia/players/admin.py#L154](https://github.com/evennia/evennia/blob/master/evennia/players/admin.py#L154)

> 









