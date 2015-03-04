Command Duration
================

*Note: This is an advanced tutorial, don’t try it until you well
understand how `Commands`_ work.*

| In some types of games a command should not start and finish
| immediately. Loading a crossbow might take a bit of time to do - time
| you don’t have when the enemy comes rushing at you. Crafting that
| armour will not be immediate either. For some types of games the very
| act of moving or changing pose all comes with a certain time
| associated with it.

| Below is a simple command example for adding a duration for a command
| to finish.

.. code:: python

        from evennia import default_cmds, utils
        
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
                self.caller.msg("You shout '%s' and wait for an echo ..." % self.args)
                # this waits non-blocking for 10 seconds
                utils.delay(10, callback=self.echo) # call echo after 10 seconds
        
            def echo(self):
                "Called after 10 seconds"
                shout = self.args
                string = "You hear an echo: %s ... %s ... %s"
                string = string % (shout.upper(), shout.capitalize(), shout.lower())
                self.caller.msg(string)

| Import this new echo command into the default command set and reload
| the server. You will find that it will take 10 seconds before you see
| your shout coming back. You will also find that this is a
| *non-blocking* effect; you can issue other commands in the interim and
| the game will go on as usual. The echo will come back to you in its
| own time.

About utils.delay()
-------------------

| ``utils.delay(delay, callback=None, retval=None)`` is a useful
function.
| It will wait ``delay`` seconds, then call a function you give it,
| ``callback()`` or ``callback(retval)``

*(setting ``retval`` and not ``callback`` is only of limited use; you
need
then to put the delay inside a Twisted
`inlineCallbacks`_
``yield`` call. See Twisted manuals if you want to go down that rabbit
hole).*

| Looking at it you might think that ``utils.delay(10)`` in the code
above
| is just an alternative to some more familiar thing like
| ``time.sleep(10)``. This is *not* the case. If you do
``time.sleep(10)``
| you will in fact freeze the *entire server* for ten seconds! The
| ``utils.delay()``\ is a thin wrapper around a Twisted
| `Deferred`_
| that will delay execution until 10 seconds have passed, but will do so
| asynchronously, without bothering anyone else (not even you - you can
| continue to do stuff normally while it waits to continue).

| The point to remember here is that the ``delay()`` call will not
“pause”
| at that point when it is called. The lines after the ``delay()`` call
| will actually execute right away. What you must do is to tell it which
| function to call after the time has passed (its “callback”). This may
| sound strange at first, but it is normal practice in asynchronous
| systems. You can also link such calls together as seen below:

.. code:: python

        from evennia import default_cmds, utils
        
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
                   
                self.caller.msg("You shout '%s', waiting for an echo ..." % self.args)            

                # wait 2 seconds before first return
                utils.delay(2, callback=self.echo1)
        
            # callback chain, started above
            def echo1(self):
                "First echo"
                self.caller.msg("... %s" % self.args.upper())
                # wait 2 seconds for the next one
                utils.delay(2, callback=self.echo2)
            def echo2(self):
                "Second echo"
                self.caller.msg("... %s" % self.args.capitalize())
                # wait another 2 seconds
                utils.delay(2, callback=self.echo3)
            def echo3(self):
                "Last echo"
                self.caller.msg("... %s ..." % self.args.lower())

The above version will have the echoes arrive one after another, each
separated by a few seconds delay.

::

    > echo Hello!
    ... HELLO!
    ... Hello!
    ... hello! ...

Blocking commands
-----------------

| A great thing about the delay introduced by ``utils.delay()`` is that
it
| does not block. It just goes on in the background and you are free to
| play normally in the interim. In some cases this is not what you want
| however. Some commands should simply “block” other commands while they
| are running - if you are in the process of crafting a helmet you
| shouldn’t be able to also start crafting a shield at the same time, or
| if you just completed a wide swing with your weapon you should not be
| able to do it again immediately.

| The simplest way of implementing blocking is to use a technique
| similar to that covered on the `Command Cooldown`_
| page, most of those techniques work here too.

Here is an example using an attribute on the calling character:

.. code:: python

        from evennia import utils, default_cmds
        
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
             
                self.caller.msg("You swing big! You are off balance now.")   
                
                # set the off-balance flag
                self.caller.ndb.off_balance = True
                
                # wait 8 seconds before we can recover. During this time we won't be able
                # to swing again due to the check at the top.        
                utils.delay(8, callback=self.recover)
        
            def recover(self):
                "This will be called after 8 secs"
                del self.caller.ndb.off_balance
                self.caller.msg("You regain your balance.")

| If you want a given command to block all other commands you need to
| tweak your command classes to look for flags set by such a command.
| Easiest is to just make your own commmand class, add the checks in the
| right hooks and just have all your other commands inherit from this in
| the future.

Abortable commands
------------------

| One can imagine that you will want to abort a long-running command
| before it has a time to finish. If you are in the middle of crafting
| your armour you will probably want to stop doing that when a monster
| enters your smithy.

| You can implement this in the same way as you do the “blocking”
| command above, just in reverse. Below is an example of a crafting
| command that can be aborted by starting a fight:

.. code:: python

        from evennia import utils, default_cmds
        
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
                if self.check_abort(): return True
        
                self.caller.ndb.is_already_crafting = True
                self.caller.msg("You start crafting ...")
                utils.delay(60, callback=self.step1)
        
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
                utils.delay(60, callback=self.step2)
            def step2(self):
                "second step of armour construction"
                if self.check_abort(): return True
                self.msg("You create the second part of the armour.")            
                utils.delay(60, callback=step3)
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

| The above code creates a delayed crafting command that will gradually
| create the armour. If the ``attack`` command is issued, a flag will be
| set on the caller and whenever it’s time for the crafting command to
| update next it will instead quietly abort.

Assorted Notes
--------------

| <<<<<<< HEAD
| In these examples we only used ``utils.delay()``, which is a very
simple wrapper around Twisted’s ``reactor.callLater()``. If you know
your Twisted one might imagine using more advanced features such as
callback/errback chains to more efficiently handle various command
states and conditions.
| =======
| In these examples we only used ``utils.delay()``, which is a very
simple
| wrapper around Twisted’s ``reactor.callLater()``. If you know your
| Twisted one might imagine using more advanced features such as
| callback/errback chains to more efficiently handle various command
| states and conditions.

                            master

.. _Commands: Commands.html
.. _inlineCallbacks: http://twistedmatrix.com/documents/13.2.0/api/twisted.internet.defer.html#inlineCallbacks
.. _Deferred: http://twistedmatrix.com/documents/11.0.0/core/howto/defer.html
.. _Command Cooldown: Command-Cooldown.html
