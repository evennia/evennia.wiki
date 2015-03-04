
([evennia/comms/admin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L0))



## module inheritance tree
(_**bold**_ classes are found in this module)

   - [ModelAdmin](django.contrib.admin.options#ModelAdmin)
     - _**[ChannelAdmin](evennia.comms.admin#ChannelAdmin)**_
     - _**[MsgAdmin](evennia.comms.admin#MsgAdmin)**_
   - [TabularInline](django.contrib.admin.options#TabularInline)
     - [AttributeInline](evennia.typeclasses.admin#AttributeInline)
       - _**[ChannelAttributeInline](evennia.comms.admin#ChannelAttributeInline)**_
     - [TagInline](evennia.typeclasses.admin#TagInline)
       - _**[ChannelTagInline](evennia.comms.admin#ChannelTagInline)**_
   - [TypedObject](evennia.typeclasses.models#TypedObject)
     - [ChannelDB](evennia.comms.models#ChannelDB)


## ChannelAdmin

([evennia/comms/admin.py#L32](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L32))








### ChannelAdmin.subscriptions

```python
subscriptions(self, obj=None)
```

([evennia/comms/admin.py#L45](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L45))

Helper method to get subs from a channel



## ChannelAttributeInline

([evennia/comms/admin.py#L11](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L11))










## ChannelTagInline

([evennia/comms/admin.py#L15](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L15))










## MsgAdmin

([evennia/comms/admin.py#L19](https://github.com/evennia/evennia/blob/master/evennia/comms/admin.py#L19))











