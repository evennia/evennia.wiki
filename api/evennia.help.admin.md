
**Source:** [evennia/help/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/help/admin.py#L0) | **[^up](evennia.help)**

-------------------

This defines how to edit help entries in Admin.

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
  - _**[HelpEntryAdmin](evennia.help.admin#helpentryadmin)**_
- TabularInline
  - [TagInline](evennia.typeclasses.admin#taginline)
    - _**[HelpTagInline](evennia.help.admin#helptaginline)**_
- ModelForm
  - _**[HelpEntryForm](evennia.help.admin#helpentryform)**_
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [HelpEntry](evennia.help.models#helpentry)

-------------------

*No functions found.*

-------------------

## HelpEntryAdmin
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/admin.py#L28)]


 > Sets up the admin manaager for help entries


#### HelpEntryAdmin.media
 


#### HelpEntryAdmin.urls
 









-------------------

## HelpEntryForm
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/admin.py#L17)]


 > Defines how to display the help entry


#### HelpEntryForm.errors
 
 > Returns an ErrorDict for the data provided for the form

#### HelpEntryForm.media
 









-------------------

## HelpTagInline
[[src](https://github.com/evennia/evennia/blob/master/evennia/help/admin.py#L11)]





#### HelpTagInline.media
 











