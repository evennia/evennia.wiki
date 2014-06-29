[](Give some examples on how to edit the web interface.)

<wiki:toc max_depth="3" />

Evennia uses the [Django](https://www.djangoproject.com/) web framework as the basis of both its database configuration and the website it provides. While a full understanding of Django requires reading the Django documentation, we have provided this tutorial to get you running with the basics and how they pertain to Evennia.

Evennia's website code and configuration files are located in `src/web`. Since it's not recommended to edit files in `src/` directly, we need to devise a way to allow website customization from `game/gamesrc`. To do this:

1. Copy the `urls.py` from `game/gamesrc/web/examples/` to `game/gamesrc/web/`.
1. Add the following line to your `game/settings.py` file:

```ROOT_URLCONF = 'game.gamesrc.web.urls'```

The example urls.py file automatically imports the default web page information but allows you to override it by changing the `patterns` list in this file. We shall do this later in the tutorial.

## A Basic Overview

Django is a web framework. It gives you a set of development tools for building a website quickly and easily.

Django projects are split up into apps, and these apps all contribute to one project. For instance, you might have an app for conducting polls, or an app for showing news posts, or, like us, one for creating a web client.

Each of these applications has a `urls.py` file, which specifies what URLs are used by the app, a `views.py` file for the code that the URLs activate, a `templates` directory for displaying the results of that code in `html` for the user, and a `static` folder that holds assets like CSS, Javascript, and Image files. Django applications may also have a `models.py` file for storing information in the database, however we will not go into models for this tutorial.

## Changing the logo on the front page

Evennia's default logo is a fun little googly-eyed snake wrapped around a gear globe. As cute as it is, it probably doesn't represent your game, and so one of the first things you may wish to do is replace it with a logo of your own.

Django web apps all have static assets: CSS files, Javascript files, and Image files. In order to make sure the final project has all the static files it needs, it collects the files from every app's `static` folder and places it in the `STATIC_ROOT` defined in `settings.py`. By default, the Evennia `STATIC_ROOT` is `game/gamesrc/web/static`.

Because it pulls files from all of those separate place and puts them in one folder, it's possible for one file to overwrite another. Django projects usually make the folder inside of their `static` folder unique to prevent doing this accidentally. But since we're looking to overwrite the logo, we shall do it on purpose.

By default, Evennia is configured to pull files from `game/gamesrc/web/static_overrides` after all other static files so that they will overwrite any other files that were collected with the same name. To figure out what we should name our logo file, we need to look at the default web application.

The default web application is in `src/web/`. We can see that there is a `static` folder here, which contains a folder named `evennia_general`. If we browse down, we'll eventually find the full path to the logo file: `src/web/static/evennia_general/images/evennia_logo.png`.

Since our `static_overrides` folder is treated like a `static` folder, we only have to worry about the back end of that path: `evennia_general/images/evennia_logo.png`.

So, to change the logo, we need to create the folder path `evennia_general/images/` in `static_overrides` and place a file named `evennia_logo.png` in it. The final path for this file would be: `game/gamesrc/web/static_overrides/evennia_general/images/evennia_logo.png`.

To get this file pulled in, change to the `game` directory and run:

`python evennia.py reload`

This will reload the configuration and bring in the new file. For the Django saavy, you could also run:

`python manage.py collectstatic`

...to make sure only to copy the new static files, and not reload the website configuration.

## Changing the Front Page's Text

The default front page for Evennia contains information about the Evennia project. You'll probably want to replace this information with information about your own project. Changing a template is done very similarly to how you change a file, like in the logo section above.

Like static files, Django looks through a series of template folders to find the file it wants. The difference is that Django does not copy all of the template files into one place, it just searches through the template folders until it finds a template that matches what it's looking for. This means that when you edit a template, the changes are instant. You don't have to reload the server or run any extra commands to see these changes.

To replace the index page's text, we'll need to find the template for it. We'll go into more detail about how to determine which template is used for rendering a page when we create our own page later. For now, you should know that the template is stored in `src/web/templates/evennia_general/index.html`.

To replace this template file, you will want to find the `game/gamesrc/web/templates/` directory. Much like with replacing the logo, you'll want the final file to be: `game/gamesrc/web/templates/evennia_general/index.html`. **HINT**: It's usually easier to just copy the template over, and edit it in place. You'll find the text for the index page in that file waiting to be edited with all the proper markup and tags around it.

## Creating Your Own Web App and Pages

Let's say you want to do something a little more complicated. You want to create a page that displays the stats of a character. For this, and all other pages we want to make specific to our game, we'll need to create our own Django app. To do this, we'll create a folder with several sub-files in the `game/gamesrc/web` folder. To generate the basic files we need, go into the `game` directory. We'll call our app `character`, since it will be dealing with character information.

    python manage.py startapp character

This will create a directory named `character` with the required basic files. Move this directory into `game.gamesrc.web`. We'll be leaving several of these files blank, as their use is outside the scope of this tutorial.

The first thing we need to do is create a view. A view is a function that generates the web page that a visitor wants to see. Here's the view we'll make:

