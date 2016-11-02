[](Describes how to expand the code with automatic testing suites.)

*This topic is mainly of interest to people interested in helping to develop Evennia itself, although game developers can use testing to strengthen their project.*

*Unit testing* means testing components of a program in isolation from each other to make sure every part works on its own before using it with others. Extensive testing helps avoid new updates causing unexpected side effects as well as alleviates general code rot (a more comprehensive wikipedia article on unit testing can be found [here](http://en.wikipedia.org/wiki/Unit_test)).

For game developers wishing to test their custom commands and game, see the section dedicated to game development.

A typical unit test calls some component of Evennia with a given input, looks at the result and makes sure that this result looks as expected. Rather than having lots of stand-alone test programs, Evennia makes use of a central *test runner*. This is a program that gathers all available tests all over the Evennia source code (called *test suites*) and runs them all in one go. Errors and tracebacks are reported. 

## Running the test suite

To run the Evennia test suite, go to the `game/` folder and issue the command

    evennia test evennia

This will run all the evennia tests. You could also run only a subset of all tests by specifying a subpackage of the library:

    evennnia test evennia.commands.default

A temporary database will be instantiated to manage the tests. If everything works out you will see how many tests were run and how long it took. If something went wrong you will get error messages.

## Writing new tests

Evennia's test suite makes use of Django unit test system, which in turn relies on Python's *unittest* module. 

> If you want to help out writing unittests, take a look at Evennia's [coveralls.io page](https://coveralls.io/github/evennia/evennia). There you see which modules have any form of test coverage and which does not.

Evennia's tests are automatically loaded from modules named `test*.py` anywhere in the library. 

A `unittest.TestCase` class is used to test a single aspect or component in various ways. Each test case contains one ore more *test methods* - these define the actual tests to run. You can name the test methods anything you want as long as  the name starts with "`test_`".  Your `TestCase` class can also have a method `SetUp()`. This is run before each test, setting up and storing whatever preparations the test methods need. 

To test the results, you use special methods of the `TestCase` class.  Many of those start with "`assert`", such as `assertEqual` or `assertTrue`.

Example of a `TestCase` class:
 
```python
    import unittest
    
    # the function we want to test
    from mypath import myfunc
    
    class TestObj(unittest.TestCase):
       "This tests a function myfunc."
    
       def test_return_value(self):
           "test method. Makes sure return value is as expected."  
           expected_return = "This is me being nice."
           actual_return = myfunc()
           # test 
           self.assertEqual(expected_return, actual_return)
       def test_alternative_call(self):
           "test method. Calls with a keyword argument."
           expected_return = "This is me being baaaad."
           actual_return = myfunc(bad=True)
           # test
           self.assertEqual(expected_return, actual_return)    
```

You might also want to read the [documentation for the unittest module](http://docs.python.org/library/unittest.html).

## Using the EvenniaTest class

Evennia offers a custom TestCase, the `evennia.utils.test_resources.EvenniaTest` class. This class initiates a range of useful properties on themselves for testing Evennia systems. Examples are `.player` and `.session` representing a mock connected Player and its Session and `.char1` and `char2` representing Characters complete with a location in the test database. These are all useful when testing Evennia system requiring any of the default Evennia typeclasses as inputs. See the full definition of the `EvenniaTest` class in [evennia/utils/test_resources.py](https://github.com/evennia/evennia/blob/master/evennia/utils/test_resources.py).

```python
# in a test module

from evennia.utils.test_resources import EvenniaTest

class TestObject(EvenniaTest):
    def test_object_search(self):
        # char1 and char2 are both created in room1
        self.assertEqual(self.char1.search(self.char2.key), self.char2)
        self.assertEqual(self.char1.search(self.char1.location.key), char1.location)
        # ...
```

## Testing in-game Commands

In-game Commands are a special case. Tests for the default commands are put in `evennia/commands/default/tests.py`. This uses a custom `CommandTest` class that inherits from `evennia.utils.test_resources.EvenniaTest` described above. `CommandTest` supplies extra convenience functions for executing commands and check that their return values (calls of `msg()` returns expected values. It uses Characters and Sessions generated on the `EvenniaTest` class to call each class). 

Each command tested should have its own `TestCase` class. Inherit this class from the `CommandTest` class in the same module to get access to the command-specific utilities mentioned.

```python
    from evennia.commands.default.tests import CommandTest
    from evennia.commands.default import general
    class TestSet(CommandTest):
        "tests the look command by simple call"
        def test_mycmd(self):
            self.call(general.CmdLook(), "here", "Room\nroom_desc")
```
 
## A note on adding new tests

Having an extensive tests suite is very important for avoiding code degradation as Evennia is developed. Only a small fraction of the Evennia codebase is covered by test suites at this point. Writing new tests is not hard, it's more a matter of finding the time to do so. So adding new tests is really an area where everyone can contribute, also with only limited Python skills. 

## Game development

Unit testing can be of paramount importance to game developers, those using the library to create their own game.  It is most advised to create unit testing as soon as possible, since an already huge game can be hard to test.  The benefits of testing a game aren't different from the ones regarding library testing.  It can become, after some time of development, somewhat hard to know whether all commands work perfectly well despite a modification in code which is supposed, for instance, to fix a bug.  Testing is there to ensure your project behaves the way it should and continue to do so.

If you have never used unit testing (with Python or another language), you might want to check the [official Python documentation about unit testing](https://docs.python.org/2/library/unittest.html), particularly the first section dedicated to a basic example.

### Basic testing using Evennia

Evennia uses a test runner to discover and launch tests in the project.  This runner can also be used to launch tests in your game directory (like 'mygame').  You will not call the unittest module directly, for Evennia's test runner does a few useful things:

* It creates and sets up an empty database, with some useful objects (players, characters and rooms, among others).
* It provides simple ways to test commands, which can be somewhat tricky at times, if not tested properly.

Therefore, you should use the evennia command-line to execute the test runner, while specifying your own game directories (not the one containing evennia).  Go to your game directory (referred as 'mygame' in this section) and execute the test runner:

    > evennia test commands

This command will execute Evennia's test runner (setting up a database for testing), but will look into the 'commands' package defined in your game directory (in mygame/commands, in this example) to find tests.  A test is a module that can be imported from the root of your project (all python names, contained in sub-directories with the ````'__init__.py'```` file).  The module's name should begin with 'test' and contain one or more TestCase.  A full example can be found below.

### A simple example

For this short introduction, we will place our unittests in the same folder created in the 'mygame' directory.  We will call it 'unit'.  It's not an obligation and might actually not be a great idea, depending on your way to organize things around.  You can place your unittest right with your other files (the 'test' prefix is enough to differentiate them).  Keeping them separated can be a good practice, however.

So to follow this simple example, you should:

* Create the 'unit' folder in 'mygame'.
* Create the empty `'__init__.py'` file in your 'unit' folder.  You can leave it empty, it's just so Python can use 'unit' as a package.
* Create a 'test_str.py' file which will contain our first test.

In this file, you can use this very simplistic code:

```python
    import unittest
    
    class TestString(unittest.TestCase):
    
        """Unittest for strings (just a basic example)."""
    
        def test_upper(self):
            """Test the upper() str method."""
            self.assertEqual('foo'.upper(), 'FOO')
```

This example, inspired from the Python documentation, is used to test the 'upper()' method of the 'str' class.  Not very useful, but it should give you a basic idea of how tests are used.

Let's execute that test to see if it works.  You should use the 'evennia test' command, while specifying the package we'd like to test ('unit' here).

    > evennia test unit
    Creating test database for alias 'default'...
    .
    ----------------------------------------------------------------------
    Ran 1 test in 0.001s
    
    OK
    Destroying test database for alias 'default'...

Our test works, which is a good thing, seeing its purpose.  You can try to have it fail and see what happens.

### Testing commands

This section will test the proper execution of the 'abilities' command, as described in the [First Steps Coding](https://github.com/evennia/evennia/wiki/First-Steps-Coding) page.  Follow this tutorial to create the 'abilities' command, we will need it to test it.

Testing commands in Evennia is a bit more complex than the simple testing example we have seen.  Hopefully, Evennia has created a class to do just that... we just need to inherit from it and use it properly.

This class is called 'CommandTest' and is defined in the 'evennia.commands.default.tests' package.  To create a test for our 'abilities' command, we just need to create a class that inherits from 'CommandTest' and add methods.

1. In 'mygame/unit', create a 'test_abilities.py' file.  Remember, we could put this file everywhere else in our directory structure, but we will keep on separating tests and functions in that example.
2. In the 'mygame/unit/test_abilities.py' file, enter:

```python
    from evennia.commands.default.tests import CommandTest
    
    from commands.command import CmdAbilities
    from typeclasses.characters import Character
    
    class TestAbilities(CommandTest):
    
        character_typeclass = Character
    
        def test_simple(self):
            self.call(CmdAbilities(), "", "STR: 5, AGI: 4, MAG: 2")
```

* Line 1-4:  we do some importing.  'CommandTest' is going to be our base class for our test, so we need it.  We also import our command ('CmdAbilities' in this case).  Finally we import the 'Character' typeclass.  We need it, since 'CommandTest' doesn't use 'Character', but 'DefaultCharacter', which means the character calling the command won't have the abilities we have written in the 'Character' typeclass.
* Line 6-8:  that's the body of our test.  Here, a single command is tested in an entire class.  Default commands are usually grouped by category in a single class.  There is no rule, as long as you know where you put your tests.  Note that we set the 'character_typeclass' class attribute to Character.  As explained above, if you didn't do that, the system would create a 'DefaultCharacter' object, not a 'Character'.  You can try to remove line 4 and 8 to see what happens when running the test.
* Line 10-11:  our unique testing method.  Note its name:  it should begin by 'test_'.  Apart from that, the method is quite simple:  it's an instance method (so it takes the 'self' argument) but no other arguments is needed.  The line 11 uses the 'call' method, which is defined in 'CommandTest'.  It's a useful method that compares a command against an expected result.  It would be like comparing two strings with 'assertEqual', but the 'call' method does more things, including testing the command in a realistic way (calling its hooks in the right order, so you don't have to worry about that).

Our line 11 could be understood as:  test the 'abilities' command (first parameter), with no argument (second parameter), and check that the character using it receives his/her abilities (third parameter).

Let's run our new test:

    > evennia test unit
    Creating test database for alias 'default'...
    ..
    ----------------------------------------------------------------------
    Ran 2 tests in 0.156s
    
    OK
    Destroying test database for alias 'default'...

Two tests were executed, since we have kept 'test_str' from last time.  In case of failure, you will get much more information to help you fix the bug.

## Unit testing contribs with custom models

A special case is if you were to create a contribution to go to the `evennia/contrib` folder that uses its [own database models](New Models). The problem with this is that Evennia (and Django) will only recognize models in `settings.INSTALLED_APPS`. If a user wants to use your contrib, they will be required to add your models to their settings file. But since contribs are optional you cannot add the model to Evennia's central `settings_default.py` file - this would always create your optional models regardless of if the user wants them. But at the same time a contribution is a part of the Evennia distribution and its unit tests should be run with all other Evennia tests using `evennia test evennia`.

The way to do this is to only temporarily add your models to the `INSTALLED_APPS` directory when the test runs. here is an example of how to do it.

> Note that this solution, derived from this [stackexchange answer](http://stackoverflow.com/questions/502916/django-how-to-create-a-model-dynamically-just-for-testing#503435) is currently untested! Please report your findings.

```python
# a file contrib/mycontrib/tests.py

from django.conf import settings
import django
from evennia.utils.test_resources import EvenniaTest

OLD_DEFAULT_SETTINGS = settings.INSTALLED_APPS
DEFAULT_SETTINGS = dict(
    INSTALLED_APPS=(
        'contrib.mycontrib.tests',
        ),
    DATABASES={
        "default": {
            "ENGINE": "django.db.backends.sqlite3"
            }
        },
    SILENCED_SYSTEM_CHECKS=["1_7.W001"],
    )

class TestMyModel(EvenniaTest):
    def setUp(self):

        if not settings.configured:
           settings.configure(**DEFAULT_SETTINGS)
        django.setup()

        from django.core.management import call_command
        from django.db.models import loading
        loading.cache.loaded = False
        call_command('syncdb', verbosity=0)
         
    def tearDown(self):
        settings.configure(**OLD_DEFAULT_SETTINGS)
        django.setup()

        from django.core.management import call_command
        from django.db.models import loading
        loading.cache.loaded = False
        call_command('syncdb', verbosity=0)

    # test cases below ...

    def test_case(self):
        # test case here
```

