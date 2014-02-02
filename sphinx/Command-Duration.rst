*Note: This is an advanced tutorial, don’t try it until you well
understand how `Commands`_ work.*

In some types of games a command should not start and finish
immediately. Loading a crossbow might take a bit of time to do - time
you don’t have when the enemy comes rushing at you. Crafting that armour
will not be immediate either. For some types of games the very act of
moving or changing pose all comes with a certain time associated with
it.

Below is a simple command example for adding a duration for a command to
finish.

.. code:: python

        from ev import default_cmds, utils
        
        class CmdEcho(default_cmds.MuxCommand):
            """
            wait for an echo
        
            Usage: 
              echo <string>
        
            Calls and waits for an echo
            """
            key = "echo"
            locks = "cmd:all()"
        
            def func(self):
                """
                 This is called at the initial shout
                 If we return a deferred from this the execution of the command
                 handler process will not happen until the deferred has fired.
                """
                self.caller.msg("You shout '%s' and wait for an echo ..." % self.args
                # this wraps a deferred that waits non-blocking for 10 seconds
                return utils.delay(10) # delay 10 seconds
        
            def at_post_cmd(self):
                """
                This is normally called directly after func(), but will now be 
                delayed until the deferred has fired, i.e. for 10 seconds.
                """
                shout = self.args
                string = "You hear an echo: %s ... %s ... %s"
                string = string % (shout.upper(), shout.capitalize(), shout.lower())
                self.caller.msg(string)

Import this new echo command into the default command set and reload the
server. You will find that it will take 10 seconds before you see your
shout coming back. You will also find that this is a *non-blocking*
effect; you can issue other commands in the interim and the game will go
on as usual. The echo will come back to you in its own time.

About utils.delay()
-------------------

To understand how to use this functionality properly, a bit of theory is
needed.

You might think that ``utils.delay(10)`` in the code above is just a
fancy alternative to some more familiar thing like ``time.sleep(10)``.
This is not the case. If you do ``time.sleep(10)`` you will in fact
freeze the *entire server* for ten seconds!

The call to ``utils.delay(10)`` is the secret. This is a thin wrapper
around a Twisted `Deferred`_ that will delay execution until 10 seconds
have passed, but will do so asynchronously, without bothering anyone
else (not even you - you can continue to do stuff normally while it
waits to continue).

A tricky thing to remember however is that you may *not* use
utils.delay() everywhere in your command body. In fact you can only use
it in *returns* from one of the hook methods. The reason for this is a
bit technical, but it has to do with the command handler yielding
execution time until the deferred returned by each function fires … And
if that sentence didn’t make sense to you, just skip it for now (you can
always read up on deferreds later). Just remember that you must *return*
the value from utils.delay(), and that the code will pause at that
point.

You may think that this makes things overly limited. If you can only
delay on a return, it means you have a limited ability to handle more
advanced commands, such as commands wanting to return multiple messages
with a delay between each. All is not lost however. This is how the
command handler calls the command hooks on the command object (if you
know your Twisted, this is technically part of a Twisted mechanism
called ``inlineCallbacks``):

.. code:: python

         # [...]
         # 'cmd' is the instantiated command object
        
         yield cmd.at_pre_cmd()
         yield cmd.parse()
         yield cmd.func()
        
         if hasattr(cmd, "func_parts"):
             for func_part in utils.make_iter(cmd.func_parts):
                 err = yield func_part()
                 # returning anything but a deferred/None will break the chain here
                 if err: break
        
         yield cmd.at_post_cmd()

You can see the full handler in ``src.commands.cmdhandler.py``.

Every row it says ``yield`` in the code above, the cmdhandler is ready
to delay execution if the command being called by the yield returns a
deferred (such as ``utils.delay()`` does).

Notice that nested loop? It looks for a list ``func_parts`` on your
command and will loop over its contents, potentially yielding after
every call. This is a great place to implement your delayed mechanism.
Note that you can also break out of the loop by returning any true
value.

Here’s a version of our echo command making use of ``func_parts``:

.. code:: python

        from ev import default_cmds, utils
        
        class CmdEcho(default_cmds.MuxCommand):
            """
            wait for an echo
        
            Usage: 
              echo <string>
        
            Calls and waits for an echo
            """
            key = "echo"
            locks = "cmd:all()"
        
            def func(self):
                "This sets off the chain of delayed calls"
                # set the echoes 
                self.func_parts = (self.echo1, self.echo2, self.echo3)
        
                self.caller.msg("You shout '%s', waiting for an echo ..." % self.args        
        
                # wait 4 seconds before first return
                return utils.delay(4)
        
            # chained methods, will be stored in self.func_parts
            def echo1(self):
                "First echo"
                self.caller.msg("... %s" % self.args.upper())
                # wait 4 seconds for the next one
                return utils.delay(4)
            def echo2(self):
                "Second echo"
                self.caller.msg("... %s" % self.args.capitalize())
                # wait another 4 seconds
                return utils.delay(4)
            def echo3(self):
                "Last echo"
                self.caller.msg("... %s ..." % self.args.lower())

The above version will have the echoes arrive one after another, each
separated by a few seconds delay.

Blocking commands
-----------------

A great thing about the delay introduced by ``utils.delay()`` is that it
does not block. It just goes on in the background and you are free to
play normally in the interim. In some cases this is not what you want
however. Some commands should simply “block” other commands while they
are running - if you are in the process of crafting a helmet you
shouldn’t be able to also start crafting a shield at the same time, or
if you just completed a wide swing with your weapon you should not be
able to do it again immediately.

The simplest way of implementing blocking is to use a technique similar
to that covered on the CommandCooldown page, most of those techniques
work here too.

Here is an example using an attribute on the calling character:

.. code:: python

        from ev import utils, default_cmds
        
        class CmdBigSwing(default_cmds.MuxCommand):
            """
            swing your weapon in a big way
        
            Usage:
              swing <target>
        
            Makes a mighty swing. Doing so will make you vulnerable
            to counter-attacks before you can recover. 
            """
            key = "bigswing"
            locks = "cmd:all()"
        
            def func(self):
                "Makes the swing" 
                   
                if self.caller.ndb.off_balance:
                    # we are still off-balance.
                    self.caller.msg("You are off balance and cannot swing again yet!")
                    return
                
                #
                # [code for finding the target, if you hit etc]
                #        
                
                # set the off-balance flag
                self.caller.ndb.off_balance = True
                self.func_parts = [self.recover]
        
                # wait 8 seconds before we can recover. During this time we won't be able
                # to swing again due to the check at the top.        
                return utils.delay(8)
        
            def recover(self):
                "This was defined in the 'func_parts' list and so will be called after 8 secs"
                del self.caller.ndb.off_balance
                self.caller.msg("You regain you balance.")

If you want a given command to block all other commands you need to
tweak your command classes to look for flags set by such a command.
Easiest is to just make your own commmand class, add the checks in the
right hooks and just have all your other commands inherit from this in
the future.

Abortable commands
------------------

One can imagine that you will want to abort a long-running command
before it has a time to finish. If you are in the middle of crafting
your armour you will probably want to stop doing that when a monster
enters your smithy.

You can implement this in the same way as you do the “blocking” command
above, just in reverse. Below is an example of a crafting command that
can be aborted by starting a fight:

.. code:: python

        from ev import utils, default_cmds
        
        class CmdCraftArmour(default_cmds.MuxCommand):
            """
            Craft armour
        
            Usage:
               craft <name of armour>
        
            This will craft a suit of armour, assuming you
            have all the components and tools. Doing some
            other action (such as attacking someone) will 
            abort the crafting process. 
            """
            key = "craft"
            locks = "cmd:all()"
        
            def func(self):
                "starts crafting"
        
                if self.caller.ndb.is_already_crafting:
                    self.caller.msg("You are already crafting!")
                    return 
                
                # [Crafting code, checking of components, skills etc]
        
                # set up the steps
                self.func_parts = [self.step1, self.step2, self.step3]
                if self.check_abort(): return True
        
                self.caller.ndb.is_already_crafting = True
                self.caller.msg("You start crafting ...")
                return utils.delay(60)
        
            def check_abort(self):
                "checks abort condition and returns True if aborting."
                if self.caller.ndb.crafting_aborted:
                    del self.caller.ndb.crafting_aborted
                    if self.caller.ndb.is_already_crafting:
                        del self.caller.ndb.is_already_crafting 
                    return True
          
            def step1(self):
                "first step of armour construction"
                if self.check_abort(): return True
                self.msg("You create the first part of the armour.")
                return utils.delay(60)
            def step2(self):
                "second step of armour construction"
                if self.check_abort(): return True
                self.msg("You create the second part of the armour.")
                return utils.delay(60)
            def step3(self):
                "last step of armour construction"
                if self.check_abort(): return True          
        
                # [code for creating the armour object etc]
                
                del self.caller.ndb.is_already_crafting
                self.msg("You finalize your armour.")
        
        
        # example of a command that aborts crafting
        
        class CmdAttack(default_cmds.MuxCommand):
            """
            attack someone
        
            Usage:
                attack <target>
        
            Try to cause harm to someone. This will abort
            eventual crafting you may be currently doing. 
            """
            key = "attack"
            aliases = ["hit", "stab"]
            locks = "cmd:all()"
        
            def func(self):
                "Implements the command"
        
                if self.caller.ndb.is_already_crafting:
                    self.caller.ndb.crafting_aborted = True
                    del self.caller.ndb.is_already_crafting
        
                # [...]

The above code creates a delayed crafting command that will gradually
create the armour. If the ``attack`` command is issued, a flag will be
set on the caller and whenever it’s time for the crafting command to
update next it will instead quietly abort.

Assorted Notes
--------------

In these examples we only used ``utils.delay()``, which is a very simple
wrapper around Twisted’s ``reactor.callLater()``. If you know your
Twisted one might imagine using more advanced features such as
callback/errback chains to more efficiently handle various command
states and conditions. The command handler runs under the
``inlineCallbacks`` scheme, meaning it will respect and yield while
waiting for any deferreds you return to fire.

.. _Commands: Commands.html
.. _Deferred: http://twistedmatrix.com/documents/11.0.0/core/howto/defer.html
