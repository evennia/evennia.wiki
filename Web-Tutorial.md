[](Give some examples on how to edit the web interface.)

<wiki:toc max_depth="3" />

Evennia uses the [Django](https://www.djangoproject.com/) web framework as the basis of both its database configuration and the website it provides. While a full understanding of Django requires reading the Django documentation, we have provided this tutorial to get you running with the basics and how they pertain to Evennia.

Evennia's website code and configuration files are located in `src/web`. Since it's not recommended to edit files in `src/` directly, we need to devise a way to allow website customization from `game/gamesrc`. To do this:

1. Copy the `urls.py` from `game/gamesrc/web/examples/` to `game/gamesrc/web/`.
1. Add the following line to your `game/settings.py` file:

    ````python
    ROOT_URLCONF = 'game.gamesrc.web.urls'
    ````

The example urls.py file automatically imports the default web page information but allows you to override it by changing the `patterns` list in this file. We shall do this later in the tutorial.

## A Basic Overview

Django is a web framework. It gives you a set of development tools for building a website quickly and easily.

Django projects are split up into apps, and these apps all contribute to one project. For instance, you might have an app for conducting polls, or an app for showing news posts, or, like us, one for creating a web client.

Each of these applications has a `urls.py` file, which specifies what [URL](http://en.wikipedia.org/wiki/Uniform_resource_locator)s are used by the app, a `views.py` file for the code that the URLs activate, a `templates` directory for displaying the results of that code in [HTML](http://en.wikipedia.org/wiki/Html) for the user, and a `static` folder that holds assets like [CSS](http://en.wikipedia.org/wiki/CSS), [Javascript](http://en.wikipedia.org/wiki/Javascript), and Image files. Django applications may also have a `models.py` file for storing information in the database, however we will not go into models for this tutorial.

## Changing the logo on the front page

Evennia's default logo is a fun little googly-eyed snake wrapped around a gear globe. As cute as it is, it probably doesn't represent your game, and so one of the first things you may wish to do is replace it with a logo of your own.

Django web apps all have static assets: CSS files, Javascript files, and Image files. In order to make sure the final project has all the static files it needs, it collects the files from every app's `static` folder and places it in the `STATIC_ROOT` defined in `settings.py`. By default, the Evennia `STATIC_ROOT` is `game/gamesrc/web/static`.

Because it pulls files from all of those separate place and puts them in one folder, it's possible for one file to overwrite another. We will use this to plug in our own files without having to change anything in `src/`. 

By default, Evennia is configured to pull files from `game/gamesrc/web/static_overrides` *after* all other static files. That means that files in `static_overrides` folder will overwrite any previously loaded files *having the same path within its static folder*.

The default web application is in `src/web/`. We can see that there is a `static` folder here. If we browse down, we'll eventually find the full path to the logo file: `src/web/static/evennia_general/images/evennia_logo.png`.

Since our `static_overrides` folder is treated like a `static` folder, we only have to worry about the part of the path inside the `static` folder: `evennia_general/images/evennia_logo.png`.

So, to change the logo, we need to create the folder path `evennia_general/images/` in `static_overrides`. We then rename our own logo file to `evennia_logo.png` and copy it there. The final path for this file would thus be: `game/gamesrc/web/static_overrides/evennia_general/images/evennia_logo.png`.

To get this file pulled in, change to the `game` directory and run:

````
python evennia.py reload
````

This will reload the configuration and bring in the new static file(s). If you didn't want to reload the server you could instead use

````
python manage.py collectstatic
````

to only update the static files without any other changes.

## Changing the Front Page's Text

The default front page for Evennia contains information about the Evennia project. You'll probably want to replace this information with information about your own project. Changing a template is done very similarly to how you change a file, like in the logo section above.

Like static files, Django looks through a series of template folders to find the file it wants. The difference is that Django does not copy all of the template files into one place, it just searches through the template folders until it finds a template that matches what it's looking for. This means that when you edit a template, the changes are instant. You don't have to reload the server or run any extra commands to see these changes - reloading the web page in your browser is enough.

To replace the index page's text, we'll need to find the template for it. We'll go into more detail about how to determine which template is used for rendering a page when we create our own page later. For now, you should know that the template is stored in `src/web/templates/evennia_general/index.html`.

To replace this template file, you will want to find the `game/gamesrc/web/template_overrides/` directory. Much like with replacing the logo, you'll want the final file to be: `game/gamesrc/web/template_overrides/evennia_general/index.html`. 

**HINT**: It's usually easier to just copy the original template over and edit it in place. The original file already has all the markup and tags, ready for editing.

## Creating Your Own Web App and Pages

Let's say you want to do something a little more complicated. You want to create a page that displays the stats of a character. For this, and all other pages we want to make specific to our game, we'll need to create our own Django app. To do this, we'll create a folder with several sub-files in the `game/gamesrc/web` folder. To generate the basic files we need, go into the `game` directory. We'll call our app `character`, since it will be dealing with character information.

    python manage.py startapp character

This will create a directory named `character` with the required basic files. Move this directory into `game.gamesrc.web`. We'll be leaving several of these files blank, as their use is outside the scope of this tutorial.

In order for Django to find our new web app, we'll need to add it to the `INSTALLED_APPS` setting. Evennia's default installed apps are already set, so in `game/settings.py`, we'll just extend them:

```python
INSTALLED_APPS += ('game.gamesrc.web.character',)
```

**Note**: That comma is important. It makes sure that Python interprets the addition as a tuple instead of a string.

The first thing we need to do is create a view and a URL pattern to point to it. A view is a function that generates the web page that a visitor wants to see, while the URL pattern both lets Django know what URL should trigger the view and provides some context. Here's the `views.py` we'll make:

```python
from django.http import Http404
from django.shortcuts import render
from django.conf import settings

from src.utils.search import object_search
from src.utils.utils import inherits_from

def sheet(request, object_id):
    object_id = '#' + object_id
    try:
        character = object_search(object_id)[0]
    except IndexError:
        raise Http404("I couldn't find a character with that ID.")
    if not inherits_from(character, settings.BASE_CHARACTER_TYPECLASS):
        raise Http404("I couldn't find a character with that ID. "
                      "Found something else instead.")
    return render(request, 'character/sheet.html', {'character': character})
```

...And here's the `urls.py` (**Note**: you may have to create this file if a blank one wasn't generated for you):

```python
from django.conf.urls import url
from game.gamesrc.web.character.views import sheet

urlpatterns = [
    url(r'^sheet/(?P<object_id>\d+)/$', sheet, name="sheet")]
```

First, let's look at `urls.py`. This file contains all of the URL patterns for the application. Patterns are specified as *regular expressions*, which are outside of the scope of this tutorial. However, briefly, regular expressions are a mini-language for specifying patterns that strings may be matched against. [You can learn more about Python's regular expressions here](https://docs.python.org/2/howto/regex.html). For now, just know that this regular expression requires that the visitor's URL look something like:

````
sheet/123/
````

...in order to view the page, and not:

````
sheet/stuff/
````

...or something completely unrelated. It stores the ID number in a variable called `object_id`, which is passed to the view. The view function is the second argument of the URL pattern. The third argument is the `name` argument. You should always name your URL patterns, so that they can be easily referred to in templates later using the `{% url %}` tag, though the `{% url %}` tag's use will not be covered in this tutorial.

In the view function, `sheet`, we look up the character by the object_id that the URL passes us. We make sure that such an object exists, and is a character. The view function is also handed a request object, which gives us information about the request, such as if a logged in user viewed it, but we won't be using it for this tutorial.

On the last line, we call the `render` function. The render function takes the request for a bit of context, a path to a template it will use to render, and any extra information you want to pass the template. You'll notice that we have not yet made the template. We shall do so now.

You will create this file at `game/gamesrc/web/character/templates/character/sheet.html`. You may have to create `template` and its subfolder `character`. Here's the template we shall make:

````html
{% extends "base.html" %}
{% block content %}

    <h1>{{ character.name }}</h1>

    <p>{{ character.db.desc }}</p>

    <h2>Stats</h2>
    <table>
      <thead>
        <tr>
          <th>Stat</th>
          <th>Value</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>Strength</td>
          <td>{{ character.db.str }}</td>
        </tr>
        <tr>
          <td>Intelligence</td>
          <td>{{ character.db.int }}</td>
        </tr>
        <tr>
          <td>Speed</td>
          <td>{{ character.db.spd }}</td>
        </tr>
      </tbody>
    </table>

    <h2>Skills</h2>
    <ul>
      {% for skill in character.db.skills %}
        <li>{{ skill }}</li>
      {% empty %}
        <li>This character has no skills yet.</li>
      {% endfor %}
    </ul>

    {% if character.db.approved %}
      <p class="success">This character has been approved!</p>
    {% else %}
      <p class="warning">This character has not yet been approved!</p>
    {% endif %}
{% endblock %}
````

The first line, `{% extends "base.html" %}`, tells Django that this template extends the base template that Evennia is using. The base template is provided by the theme. Evennia comes with the the theme `prosimii`, and you can find it, and `base.html` in `src/web/templates/prosimii`. Like other templates, these can be overwritten.

The next line is `{% block content %}`. The `base.html` file has `block`s, which are placeholders that templates which extend it can fill. The main block is named `content`, which we fill here with the following code.

We can access the `character` variable anywhere in the template because we passed it in the `render` call at the end of the view. That means we also have access to its db attributes, much like you would in normal Python code. You don't have the ability to call functions with arguments in the template-- in fact, if you need to do any complicated logic, you should do it in the view and pass more variables to the template, but you have a great deal of flexibility in how you display that data.

We can do a little bit of logic here as well. We use the `{% for %}` and `{% if %}` tags to change how the template renders depending on how many skills the user has, or if the user is approved.

The last file we need to edit is the master URLs file to include the URLs from our new app. Find the file `game/gamesrc/web/urls.py`, which you should have set up at the very beginning of this tutorial page, and update `patterns` to:

```python
patterns = [
    url(r'^character/', include('game.gamesrc.web.character.urls',
                                namespace='character', app_name='character')),
]
```

Now, reload the server with `python evennia.py reload`, and visit the page in your browser. If you haven't changed your defaults, you should be able to find the sheet for character `#1` at `http://localhost:8000/character/sheet/1/`

Try updating the stats in-game and refreshing the page. The result should be instantaneous.

## Further Reading

Now that you've made a basic page and app with Django, you may want to read the full Django tutorial to get a better idea of what it can do. [You can find Django's tutorial here](https://docs.djangoproject.com/en/1.6/intro/tutorial01/).