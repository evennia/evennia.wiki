[](A-tutorial-on-customizing-channel-commands.)

# Channel commands in Evennia

By default, Evennia has a rather strange set of commands to handle channels.  They all begin with "c" followed by the action to perform (like "ccreate" or "cdesc").  If this default seems strange to you compared to other Evennia commands that rely on switches, you might want to check this tutorial out.

## What will we play to?

Our mission: change the default channel commands to have a more aligned or logical syntax.

> Of course, what is aligned and logical depends on you, don't hesitate to use a different system than the one I'm going to show here.

I suggest a few changes:

- Remove all the default commands to handle channels.
- Add a `+` and `-` command to join and leave a channel.  So, assuming there is a `public` channel on your game (most often the case), you could type `+public` to join it and `-public` to leave it.
- Group the commands to manipulate channels under the channel name, after a switch.  For instance, instead of writing `cdesc public = My public channel`, you would write `public/desc My public channel`.

While doing this, you will review how channel works and how to extend their behavior, so you can definitely use this tutorial, even if you want a different design in the end.

> I listed removing the default Evennia commands as a first step in the process.  Actually, we'll move it at the very bottom of the list, since we still want to use them, we might get it wrong and rely on Evennia commands for a while longer.

## A command to join, another to leave

We'll do the most simple task at first: create two commands, one to join a channel, one to leave.

> Why not have them as switches? `public/join` and `public/leave` for instance?

That's a rather good question.  For security reasons, I will hide channels to which the caller is not connected.  It means that if the caller is not connected to the "public" channel, he won't be able to use the "public" command.  This is somewhat standard: if we create an administrator-only channel, we don't want players to try (or even know) the channel command.  Again, you could design it a different way should you want to.

I suggest you create a file named `comms.py` in your `commands` package.  It's a rather logical place, since we'll write different commands to handle communication.

Okay, let's add the first command to join a channel:

```python
# in commands/comms.py
from evennia.commands.default.comms import find_channel
from commands.command import Command

class CmdConnect(Command):
    """
    Connect to a channel.
    """

    key = "+"
    help_category = "Comms"
    locks = "cmd:not pperm(channel_banned)"
    auto_help = False

    def func(self):
        """Implement the command"""
        caller = self.caller
        args = self.args
        if not args:
            self.msg("Which channel do you want to connect to?")
            return

        channelname = self.args
        channel = find_channel(caller, channelname)
        if not channel:
            return

        # check permissions
        if not channel.access(caller, 'listen'):
            self.msg("%s: You are not allowed to listen to this channel." % channel.key)
            return

        # If not connected to the channel, try to connect
        if not channel.has_connection(caller):
            if not channel.connect(caller):
                self.msg("%s: You are not allowed to join this channel." % channel.key)
                return
            else:
                self.msg("You now are connected to the %s channel. " % channel.key.lower())
        else:
            self.msg("You already are connected to the %s channel. " % channel.key.lower())
```

Okay, let's review this code, but if you're used to Evennia commands, it shouldn't be too strange:

1. We import `find_channel`.  This is a little helper function that we will use to search for channels by name and aliases.  It's just more convenient.
2. Our class `CmdConnect` contains the body of our command to join a channel.
3. Notice the key of this command is simply `"+"`.  When you enter `+something` in the game, it will try to find a command key `+something`.  Failing that, it will look at other potential matches.  Evennia is smart enough to understand that when we type `+something`, `+` is the command key and `something` is the command argument.  This will, of course, fail if you have a command beginning by `+` conflicting with the `CmdConnect` key.
4. We have altered some class attributes, like `auto_help`.  If you want to know what they do and why they have changed here, you can check the documentation on commands.
5. In the command body, we begin by extracting the channel name.  Remember that this name should be in the command arguments (that is, in `self.args`).  Following the same example, if a player enters `+something`, `self.args` should contain `"something"`.  We use `find_channel` to see if this channel exists... and if the caller can access it.
6. We then check the access level of the channel, to see if the caller can listen to it (not necessarily use it to speak, mind you, just listen to others speak, as these are two different locks on Evennia).
7. Finally, we connect the caller if he's not already connected to the channel.  We use the channel's `connect` method to do this.  Pretty straightforward eh?

Now we'll add a command to leave a channel.  It's almost the same, turned upside down:

```python
class CmdDisconnect(Command):
    """
    Disconnect from a channel.
    """

    key = "-"
    help_category = "Comms"
    locks = "cmd:not pperm(channel_banned)"
    auto_help = False

    def func(self):
        """Implement the command"""
        caller = self.caller
        args = self.args
        if not args:
            self.msg("Which channel do you want to disconnect from?")
            return

        channelname = self.args
        channel = find_channel(caller, channelname)
        if not channel:
            return

        # If connected to the channel, try to disconnect
        if channel.has_connection(caller):
            if not channel.disconnect(caller):
                self.msg("%s: You are not allowed to disconnect from this channel." % channel.key)
                return
            else:
                self.msg("You stop listening to the %s channel. " % channel.key.lower())
        else:
            self.msg("You are not connected to the %s channel. " % channel.key.lower())
```

So far, you shouldn't have trouble following what this command does: it's pretty much the same as the `CmdConnect` class in logic, though it accomplishes the opposite.  If you are connected to the channel `public` you could disconnect from it using `-public`.  Remember, you can use channel aliases too (`+pub` and `-pub` will also work, assuming you have the alias `pub` on the `public` channel).

It's time to test this code, and to do so, you will need to add these two commands.  Here is a good time to say it: by default, Evennia connects accounts to channels.  Some other games (usually with a higher multisession mode)  will want to connect characters instead of accounts, so that several characters in the same account can be connected to various channels.  You can definitely add these commands either in the `AccountCmdSet` or `CharacterCmdSet`, the caller will be different and the command will add or remove accounts of characters.  If you decide to install these commands on the `CharacterCmdSet`, you might have to disconnect your superuser account (account #1) from the channel before joining it with your characters, as Evennia tends to subscribe all accounts automatically if you don't tell it otherwise.

## A generic channel command with switches

To add...