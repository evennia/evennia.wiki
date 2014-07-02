[](Give some examples on how to edit the web interface.)

<wiki:toc max_depth="3" />

Evennia uses the [Django](https://www.djangoproject.com/) web framework as the basis of both its database configuration and the website it provides. While a full understanding of Django requires reading the Django documentation, we have provided this tutorial to get you running with the basics and how they pertain to Evennia.

Evennia's website code and configuration files are located in `src/web`. Since it's not recommended to edit files in `src/` directly, we need to devise a way to allow website customization from `game/gamesrc`. To do this:

1. Copy the `urls.py` from `game/gamesrc/web/examples/` to `game/gamesrc/web/`.
1. Add the following line to your `game/settings.py` file:

    ````python
    ROOT_URLCONF = 'game.gamesrc.web.urls'
    ````

The example `urls.py` file automatically imports the default web page information but allows you to override it by changing the `patterns` list in this file. We shall do this later in the tutorial.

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

This will create a directory named `character` containing the required basic files. Move this directory into `game.gamesrc.web`. Several of those generated files we will not touch at all. Their use is outside the scope of this tutorial.

In order for Django to find our new web app, we'll need to add it to the `INSTALLED_APPS` setting. Evennia's default installed apps are already set, so in `game/settings.py`, we'll just extend them:

```python
INSTALLED_APPS += ('game.gamesrc.web.character',)
```

**Note**: That end comma is important. It makes sure that Python interprets the addition as a tuple instead of a string.

The first thing we need to do is create a view and a URL pattern to point to it. A view is a function that generates the web page that a visitor wants to see, while the URL pattern both lets Django know what URL should trigger the view and provides some context. 

Here is the `urls.py` file (**Note**: you may have to create this file if a blank one wasn't generated for you):

```python
from django.conf.urls import url
from game.gamesrc.web.character.views import sheet 

urlpatterns = [
    url(r'^sheet/(?P<object_id>\d+)/$', sheet, name="sheet")]
```

This file contains all of the URL patterns for the application. The `url` function defined in the `urlpatterns` list are given three arguments. The first argument is a pattern-string used to identify which URLs are valid. Patterns are specified as *regular expressions*. Regular expressions are used to match strings and are written in a special, very compact, syntax. A detailed description of regular expressions is beyond this tutorial but you can learn more about them [here](https://docs.python.org/2/howto/regex.html). For now, just accept that this regular expression requires that the visitor's URL looks something like this:

````
sheet/123/
````

That is, `sheet/` followed by a number, rather than some other possible URL pattern. The number we will interpret as an object ID. Thanks to how the regular expression is formulated, the pattern recognizer stores the number in a variable called `object_id`. This will be passed to the view (see below). We add the imported view function (`sheet`) in the second argument. We also add the `name` keyword to identify the URL pattern itself. You should always name your URL patterns, this makes them easy to refer to in html templates using the `{% url %}` tag (but we won't get more into that in this tutorial).

Next we create `views.py`, the view file that `urls.py` refers to.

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

As explained earlier, the URL pattern parser in `urls.py` parses the URL and passes `object_id` to our view function `sheet`. We do a database search for the object using this number. We also makes sure such an object exists and that it is actually a Character. The view function is also handed a `request` object. This gives us information about the request, such as if a logged-in user viewed it - we won't use that information here but it is good to keep in mind. 

On the last line, we call the `render` function. Apart from the `request` object, the `render` function takes a path to an html template to render and a dictionary with extra data you want to pass into said template. As extra data we pass the Character object we just found. In the template it will be available as the variable "character". 

The html template is created in your `character` app folder, as `templates/character/sheet.html`. You may have to manually create both `template` and its subfolder `character`. Here's the template to create:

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

In Django templates, `{% ... %}` denotes special in-template "functions" that Django understands. The `{{ ... }}` blocks work as "slots". They are replaced with whatever value the code inside the block returns.

The first line, `{% extends "base.html" %}`, tells Django that this template extends the base template that Evennia is using. The base template is provided by the theme. Evennia comes with the open-source third-party theme `prosimii`. You can find it and its `base.html` in `src/web/templates/prosimii`. Like other templates, these can be overwritten.

The next line is `{% block content %}`. The `base.html` file has `block`s, which are placeholders that templates can extend. The main block, and the one we use, is named `content`.

We can access the `character` variable anywhere in the template because we passed it in the `render` call at the end of `view.py`. That means we also have access to the Character's `db` attributes, much like you would in normal Python code. You don't have the ability to call functions with arguments in the template-- in fact, if you need to do any complicated logic, you should do it in `view.py` and pass the results as more variables to the template. But you still have a great deal of flexibility in how you display the data.

We can do a little bit of logic here as well. We use the `{% for %} ... {% endfor %}` and `{% if %} ... {% else %} ... {% endif %}` structures to change how the template renders depending on how many skills the user has, or if the user is approved (assuming your game has an approval system).

The last file we need to edit is the master URLs file. This is needed in order to smoothly integrate the URLs from your new `character` app with the URLs from Evennia's existing pages. Find the file `game/gamesrc/web/urls.py` and update its `patterns` list as follows:

```python
patterns = [
    url(r'^character/', include('game.gamesrc.web.character.urls',
                                namespace='character', app_name='character')),
]
```

Now, reload the server with `python evennia.py reload` and visit the page in your browser. If you haven't changed your defaults, you should be able to find the sheet for character `#1` at `http://localhost:8000/character/sheet/1/`

Try updating the stats in-game and refresh the page in your browser. The results should show immediately.

## Further Reading

Now that you've made a basic page and app with Django, you may want to read the full Django tutorial to get a better idea of what it can do. [You can find Django's tutorial here](https://docs.djangoproject.com/en/1.6/intro/tutorial01/).