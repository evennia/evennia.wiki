
**Source:** [evennia/comms/channelhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L0) | **[^up](evennia.comms)**

-------------------

The channel handler handles the stored set of channels
and how they are represented against the cmdhandler.

If there is a channel named 'newbie', we want to be able
to just write

> newbie Hello!

For this to work, 'newbie', the name of the channel, must
be identified by the cmdhandler as a command name. The
channelhandler stores all channels as custom 'commands'
that the cmdhandler can import and look through.

Warning - channel names take precedence over command names,
so make sure to not pick clashing channel names.

Unless deleting a channel you normally don't need to bother about
the channelhandler at all - the create_channel method handles the update.

To delete a channel cleanly, delete the channel object, then call
update() on the channelhandler. Or use Channel.objects.delete() which
does this for you.

-------------------

**Module global variables**

- **CHANNELHANDLER**
- **CHANNEL_HANDLER**

-------------------

**Module functions**



-------------------

 **Module classes**

- object (_builtin_)
  - _**[ChannelHandler](evennia.comms.channelhandler#channelhandler)**_
- [Command](evennia.commands.command#command)
  - _**[ChannelCommand](evennia.comms.channelhandler#channelcommand)**_
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ChannelDB](evennia.comms.models#channeldb)

_(classes found in this module are **bold**)_

-------------------



-------------------

## ChannelCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L30)]


 > Channel

 > Usage:
  <channel name or alias>  <message>

 > This is a channel. If you have subscribed to it, you can send to
 > it by entering its name or alias, followed by the text you want to
 > send.

('ChannelCommand', '### ChannelCommand.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### ChannelCommand.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L57)]

```python
func(self)
```


 > Create a new message and send it to channel, using
 > the already formatted input.

### ChannelCommand.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L49)]

```python
parse(self)
```


 > Simple parser



-------------------

## ChannelHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L83)]


 > The ChannelHandler manages all active in-game channels and
 > dynamically creates channel commands for users so that they can
 > just give the channek's key or alias to write to it. Whenever a
 > new channel is created in the database, the update() method on
 > this handler must be called to sync it with the database (this is
 > done automatically if creating the channel with
 > evennia.create_channel())

('ChannelHandler', "### ChannelHandler.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L94)]\n\n```python\n`__init__`(self)\n```\n\n\n > Initializes the channel handler's internal state.\n\n")





### ChannelHandler.add_channel
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L129)]

```python
add_channel(self, channel=None)
```


 > Add an individual channel to the handler. This should be
 > called whenever a new channel is created. To
 > remove a channel, simply delete the channel object
 > and run self.update on the handler.

### ChannelHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L106)]

```python
clear(self)
```


 > Reset the cache storage.

### ChannelHandler.get_cmdset
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L156)]

```python
get_cmdset(self, source_object=None)
```


 > Retrieve cmdset for channels this source_object has
 > access to send to.

### ChannelHandler.update
[[src](https://github.com/evennia/evennia/blob/master/evennia/comms/channelhandler.py#L147)]

```python
update(self)
```


 > Updates the handler completely.





