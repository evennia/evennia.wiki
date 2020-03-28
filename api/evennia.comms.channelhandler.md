
**Source:** [evennia/comms/channelhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L0) | **[^up](evennia.comms)**

-------------------

The channel handler, accessed from this module as CHANNEL_HANDLER is a
singleton that handles the stored set of channels and how they are
represented against the cmdhandler.

If there is a channel named 'newbie', we want to be able to just write

    newbie Hello!

For this to work, 'newbie', the name of the channel, must be
identified by the cmdhandler as a command name. The channelhandler
stores all channels as custom 'commands' that the cmdhandler can
import and look through.

> Warning - channel names take precedence over command names, so make
sure to not pick clashing channel names.

Unless deleting a channel you normally don't need to bother about the
channelhandler at all - the create_channel method handles the update.

To delete a channel cleanly, delete the channel object, then call
update() on the channelhandler. Or use Channel.objects.delete() which
does this for you.

-------------------

**Module global variables**

- **CHANNEL_HANDLER**
- **CHANNELHANDLER**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object
  - _**[ChannelHandler](evennia.comms.channelhandler#channelhandler)**_
- [Command](evennia.commands.command#command)
  - _**[ChannelCommand](evennia.comms.channelhandler#channelcommand)**_

-------------------

*No functions found.*

-------------------

## ChannelCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L40)]


 *{channelkey} channel*

 *{channeldesc}*

 *Usage:*
  {lower_channelkey}  <message>
  {lower_channelkey}/history [start]
  {lower_channelkey} off - mutes the channel
  {lower_channelkey} on  - unmutes the channel

 *Switch:*
 - **history**:  View 20 previous messages, either from the end or
  from <start> number of messages from the end.

#### Example:
{lower_channelkey} Hello World!
{lower_channelkey}/history
{lower_channelkey}/history 30



### ChannelCommand.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## ChannelHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L164)]


 *The ChannelHandler manages all active in-game channels and*
 *dynamically creates channel commands for users so that they can*
 *just give the channel's key or alias to write to it. Whenever a*
 *new channel is created in the database, the update() method on*
 *this handler must be called to sync it with the database (this is*
 *done automatically if creating the channel with*
 *evennia.create_channel())*



### ChannelHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L176)]

```python
__init__(self)
```


 *Initializes the channel handler's internal state.*









