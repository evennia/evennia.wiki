*OBS Not complete - work in progress!*

This a quick guide to the basics of Python for use with Evennia. It is by necessity very brief. There are countless Python guides and tutorials, books and videos out there for learning more in-depth - use them!

This quickstart assumes you have [gotten Evennia started](Getting-Started). You should make sure that you are able to see the output from the server in your console. Log into the game either with a mud client on `localhost:4000` or by pointing a web browser to `localhost:8000/webclient`. Log in as your superuser (the user you created during install). 

### Hello world

From the game's input line, enter the following:

```
@py print("Hello World!")
```

The `@py` command allows you as a superuser to run raw Python from in-game (`!` is an alias). The `print` is the basic way to output text in Python. The quotes `" ... "` means you inputing a *string* (i.e. text). You could also have used single-quotes `' ... '`, Python accepts both. 

You won't see any return in Evennia though, instead you will just see:

```
>>> print('Hello world!)'
  Done (use self.msg() if you want to catch output)
```

In Evennia, `print` does not print in-game. Instead it prints to the console you ran Evennia from. If you look at that window you will see

```
2017-05-07T20:20:16+0000 [stdout#info] Hello world!
```

That is, your 'Hello world!' message appears along with the time stamp in the server log. It is important to look at the console output when working in Evennia - many errors will only appear with full details here. You may sometimes have to scroll up in the history if you miss it.

To show the greeting in-game, try the following instead:

```
@py self.msg("Hello world!")
```

This will return

```
>>> self.msg("Hello World")
Hello world!
None
```

The first line is just `@py` echoing your input (we won't include that henceforth). Also ignore the last `None` for now. The point is the text appeared in-game. The `self` represents "us", the ones calling the `@py` command. The `self` thingie is an *Object*. Objects are fundamental in Python. The `self` object not only represents the Character we play in the game, it also contains a lot of useful resources for doing things with that Object. One such resource is `msg`. `msg` works like `print` except it sends the text to the object it is attached to in-game instead of to the console log. 

You access an Object's resources by using the period `.`. So `self.msg` accesses the `msg` resource and then we call it like we did print, with our "Hello World!" greeting. 

> Note: `print(...)` is referred to as a *function*, while a function like `msg(...)` which sits on an object is called a *method*. 

### More things in @py

It's important to remember that `self` is *not* standard Python! It is only available because that's how the `@py` command is designed (It is very convenient though). 

### Greeting the room


### Understanding Errors

Python is very good at creating informative error messages, called *tracebacks*. 