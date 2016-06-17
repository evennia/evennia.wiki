Coding FAQ
==========

This FAQ page is for users to share their solutions to coding problems
and present a solution. Keep it brief and link to the docs if you can
rather than too lengthy explanations. Don’t forget to check if an answer
already exists before answering - maybe you can clarify that answer
rather than to make a new Q&A section.

Removing default commands
-------------------------

Q: How does one *remove* (not replace) e.g. the default ``get``
`Command`_ from the Character `Command Set`_?

A: Go to ``mygame/commands/default_cmdsets.py``. Find the
``CharacterCmdSet`` class. It has one method named
``at_cmdset_creation``. At the end of that method, add the following
line: ``self.remove(default_cmds.CmdGet())``. See the `Adding Commands
Tutorial`_ for more info.

Preventing use of exits based on a condition
--------------------------------------------

Q: How does one keep a character from using any exit, if they meet a
certain condition? (I.E. in combat, immobilized, etc.)

A: Go to ``mygame/typclasses/characters.py``. Add the following code to
the ``Character`` class:

.. code:: python

    def at_before_move(self, destination):

            if self.db.cantmove: # replace with condition you want to test
                # tell the player why they can't move
                self.msg("Something is preventing you from moving!")
                return False
            return True

The ``at_before_move()`` hook is defined on the default character - if
it returns ``False``, it keeps the player from moving.

.. _Command: Commands.html
.. _Command Set: CmdSets
.. _Adding Commands Tutorial: Adding%20Commands%20Tutorial
