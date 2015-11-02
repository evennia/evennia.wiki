
**Source:** [evennia/utils/batchprocessors.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/batchprocessors.py#L0) | **[^up](evennia.utils)**

-------------------

This module contains the core methods for the Batch-command- and
Batch-code-processors respectively. In short, these are two different
ways to build a game world using a normal text-editor without having
to do so 'on the fly' in-game. They also serve as an automatic backup
so you can quickly recreate a world also after a server reset. The
functions in this module is meant to form the backbone of a system
called and accessed through game commands.

The Batch-command processor is the simplest. It simply runs a list of
in-game commands in sequence by reading them from a text file. The
advantage of this is that the builder only need to remember the normal
in-game commands. They are also executing with full permission checks
etc, making it relatively safe for builders to use. The drawback is
that in-game there is really a builder-character walking around
building things, and it can be important to create rooms and objects
in the right order, so the character can move between them. Also
objects that affects players (such as mobs, dark rooms etc) will
affect the building character too, requiring extra care to turn
off/on.

The Batch-code processor is a more advanced system that accepts full
Python code, executing in chunks. The advantage of this is much more
power; practically anything imaginable can be coded and handled using
the batch-code processor. There is no in-game character that moves and
that can be affected by what is being built - the database is
populated on the fly. The drawback is safety and entry threshold - the
code is executed as would any server code, without mud-specific
permission-checks, and you have full access to modifying objects
etc. You also need to know Python and Evennia's API. Hence it's
recommended that the batch-code processor is limited only to
superusers or highly trusted staff.

Batch-command processor file syntax

The batch-command processor accepts 'batchcommand files' e.g
`batch.ev`, containing a sequence of valid Evennia commands in a
simple format. The engine runs each command in sequence, as if they
had been run at the game prompt.

Each Evennia command must be delimited by a line comment to mark its
end.

```
#INSERT path.batchcmdfile - this as the first entry on a line will
      import and run a batch.ev file in this position, as if it was
      written in this file.
```

This way entire game worlds can be created and planned offline; it is
especially useful in order to create long room descriptions where a
real offline text editor is often much better than any online text
editor or prompt.

Example of batch.ev file:
----------------------------

```
# batch file
# all lines starting with # are comments; they also indicate
# that a command definition is over.

@create box

# this comment ends the @create command.

@set box/desc = A large box.

Inside are some scattered piles of clothing.


It seems the bottom of the box is a bit loose.

# Again, this comment indicates the @set command is over. Note how
# the description could be freely added. Excess whitespace on a line
# is ignored.  An empty line in the command definition is parsed as a 

# (so two empty lines becomes a new paragraph).

@teleport #221

# (Assuming #221 is a warehouse or something.)
# (remember, this comment ends the @teleport command! Don'f forget it)

# Example of importing another file at this point.
#IMPORT examples.batch

@drop box

# Done, the box is in the warehouse! (this last comment is not necessary to
# close the @drop command since it's the end of the file)
```

-------------------------

An example batch file is `contrib/examples/batch_example.ev`.


==========================================================================


Batch-code processor file syntax

The Batch-code processor accepts full python modules (e.g. `batch.py`)
that looks identical to normal Python files with a few exceptions that
allows them to the executed in blocks. This way of working assures a
sequential execution of the file and allows for features like stepping
from block to block (without executing those coming before), as well
as automatic deletion of created objects etc. You can however also run
a batch-code Python file directly using Python.

Code blocks are separated by python comments starting with special
code words:

HEADER - this denotes commands global to the entire file, such as
          import statements and global variables. They will
          automatically be pasted at the top of all code
          blocks. Observe that changes to these variables made in one
          block is not preserved between blocks!
CODE
CODE (info)
CODE (info) objname1, objname1, ... -
           This designates a code block that will be executed like a
           stand-alone piece of code together with any #HEADER
           defined. (info) text is used by the interactive mode to
           display info about the node to run.  <objname>s mark the
           (variable-)names of objects created in the code, and which
           may be auto-deleted by the processor if desired (such as
           when debugging the script). E.g., if the code contains the
           command myobj = create.create_object(...), you could put
           'myobj' in the #CODE header regardless of what the created
           object is actually called in-game.
INSERT path.filename - This imports another batch_code.py file and
          runs it in the given position.  paths are given as python
          path. The inserted file will retain its own HEADERs which
          will not be mixed with the HEADERs of the file importing
          this file.

The following variables are automatically made available for the script:

caller - the object executing the script

Example batch.py file
-----------------------------------

```
#HEADER

import traceback
from django.config import settings
from evennia.utils import create
from types import basetypes

GOLD = 10

#CODE obj, obj2

obj = create.create_object(basetypes.Object)
obj2 = create.create_object(basetypes.Object)
obj.location = caller.location
obj.db.gold = GOLD
caller.msg("The object was created!")

#INSERT another_batch_file

#CODE

script = create.create_script()
```

-------------------

**Module global variables**

- **RE_CLEANBLOCK**
- **CODE_INFO_HEADER**
- **RE_CMD_SPLIT**
- **ENCODINGS**
- **RE_INSERT**
- **BATCHCODE**
- **BATCHCMD**
- **RE_CODE_SPLIT**

-------------------

**Module functions**

- [read_batchfile](evennia.utils.batchprocessors#read_batchfile)
- [tb_filename](evennia.utils.batchprocessors#tb_filename)
- [tb_iter](evennia.utils.batchprocessors#tb_iter)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - newobject
    - _**[BatchCodeProcessor](evennia.utils.batchprocessors#batchcodeprocessor)**_
    - _**[BatchCommandProcessor](evennia.utils.batchprocessors#batchcommandprocessor)**_

-------------------

### read_batchfile
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/batchprocessors.py#L194)]

```python
read_batchfile(pythonpath, file_ending=".py")
```


 > This reads the contents of a batch-file.  Filename is considered
 > to be a python path to a batch file relative the directory
 > specified in `settings.py`.

 > file_ending specify which batchfile ending should be assumed (.ev
 > or .py). The ending should not be included in the python path.

#### Args:
 - **pythonpath** (str):  A dot-python path to a file.
 - **file_ending** (str):  The file ending of this file (.ev or .py)

#### Returns:
 - **text** (str):  The text content of the batch file.

#### Raises:
 - **IOError**:  If problems reading file.


### tb_filename
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/batchprocessors.py#L301)]

```python
tb_filename(tb)
```


 > Helper to get filename from traceback


### tb_iter
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/batchprocessors.py#L306)]

```python
tb_iter(tb)
```


 > Traceback iterator.



-------------------

## BatchCodeProcessor
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/batchprocessors.py#L313)]


 > This implements a batch-code processor







### BatchCodeProcessor.code_exec
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/batchprocessors.py#L395)]

```python
code_exec(self, code, extra_environ=None, debug=False)
```


 > Execute a single code block, including imports and appending
 > global vars.

#### Args:
 - **code** (str):  Code to run.
 - **extra_environ** (dict):  Environment variables to run with code.
 - **debug** (bool, optional):  Insert delete statements for objects.

#### Returns:
 - **err** (str or None):  An error code or None (ok).

### BatchCodeProcessor.parse_file
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/batchprocessors.py#L319)]

```python
parse_file(self, pythonpath, debug=False)
```


 > This parses the lines of a batchfile according to the following
 > rules:

#### Args:
 - **pythonpath** (str):  The dot-python path to the file.
 - **debug** (bool, optional):  Insert delete-commands for
  deleting created objects.

#### Returns:
 - **codeblocks** (list):  A list of all #CODE blocks.

#### Notes:
1. Lines starting with #HEADER starts a header block (ends other blocks)
2. Lines starting with #CODE begins a code block (ends other blocks)
3. #CODE headers may be of the following form:
  #CODE (info) objname, objname2, ...
4. Lines starting with #INSERT are on form #INSERT filename.
5. All lines outside blocks are stripped.
6. All excess whitespace beginning/ending a block is stripped.



-------------------

## BatchCommandProcessor
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/batchprocessors.py#L251)]


 > This class implements a batch-command processor.







### BatchCommandProcessor.parse_file
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/batchprocessors.py#L256)]

```python
parse_file(self, pythonpath)
```


 > This parses the lines of a batchfile according to the following
 > rules:
  1) # at the beginning of a line marks the end of the command before
  it. It is also a comment and any number of # can exist on
  subsequent lines (but not inside comments).
  2) #INSERT at the beginning of a line imports another
  batch-cmd file file and pastes it into the batch file as if
  it was written there.
  3) Commands are placed alone at the beginning of a line and their
  arguments are considered to be everything following (on any
  number of lines) until the next comment line beginning with #.
  4) Newlines are ignored in command definitions
  5) A completely empty line in a command line definition is condered
  a newline (so two empty lines is a paragraph).
  6) Excess spaces and indents inside arguments are stripped.





