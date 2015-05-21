# Setting Up Web Chargen

## Introduction
This tutorial assumes you have familiarity with how Django sets up its Model Template View framework, and understand what is happening in the Web Character View tutorial (https://github.com/evennia/evennia/wiki/Web-Character-View-Tutorial). If you don’t understand the listed tutorial or have a grasp of Django basics, please look at the Django tutorial (https://docs.djangoproject.com/en/1.8/intro/) to get a taste of what Django does, before throwing Evennia into the mix.

For the sake of demonstration, we will not go over the authentication bit for approving applications here, if your game requires it, as the main meat of the app will be to create a character object. Players that use this application as described in this guide will create a character as soon as they submit. You should likely change this to whatever needs your game has. This also assumes the player has already logged into the website (with their PlayerDB player record). This guide does not go over how to create a player on the website that has the right permissions to transfer to their web-created characters.

This will probably be of most use to developers that use MULTISESSION_MODE = 2, but can be used for other modes with some adaptation. This guide should give you a starting point to build a character web generation for your game using Django, taking advantage of the fact that Evennia is a Django project, which can share its API and attributes with the website interface.

This guide will go over the necessary steps in order to create a basic chargen app, outlining the format of the models, views, urls, and html templates that will allow the player to interact with your website and create a character.

## Installing an App

To install a Django app, navigate to your Evennia’s web directory, and type:

`evennia startapp chargen`

Or choose another suitable name for your chargen. This will create a directory of most, if not all, the things Django needs to recognize it and install it as an app. Next, navigate to your settings.py in your game directory and edit this line to include:

`INSTALLED_APPS += ('web.chargen',)`

After this, we will get into defining our models, views, urls, and templates.

### Checkpoint:
* you should have a folder named chargen or whatever you chose in your mygame/web/ directory
* you should have your application name added to your INSTALLED_APPS in settings.py

## Create Models

Now we need to define what a character application actually is. This will differ from game to game. Maybe you don’t actually need an actual review process, which means that once a player creates a character, they can login and play! We will assume that players can just create a character and play for the sake of demonstration. Without further ado, let’s look into creating our character application model.

For example, these are fields you can put:

id - primary key, **AutoField**
char_name - character name, **CharField**
date_applied - date that the application was received, **DateTimeField**
background - character story background, **TextField**
player_id - which player ID does this application belong to? PlayerID from PlayerDBObj, **IntegerField**
submitted - boolean on if the application has been submitted yet, **BooleanField**

_Note: You can add any fields you want the player to fill out in order to generate a proper character. In a full-fledged game, you’d likely want them to be able to select races, skills, attributes, and whatever you imagine is necessary._

Our models file looks something like the following now:

    from django.db import models

    class CharApp(models.Model):
        app_id = models.AutoField(primary_key=True)
        char_name = models.CharField(max_length=80, verbose_name='Character Name')
        date_applied = models.DateTimeField(verbose_name='Date Applied')
        background = models.TextField(verbose_name='Background')
        player_id = models.IntegerField(default=1, verbose_name='Player ID')
        submitted = models.BooleanField(default=False)

You should consider how you are going to link your application to your player. For this tutorial, we are using the player_id attribute on our character application model in order to keep track of which characters are owned by which players. Since the player id is a primary key in Evennia, it is a good candidate, as you will never have two of the same IDs in Evennia. You can feel free to use anything else, but for the purposes of this guide, we are going to use player ID to join the character applications with the proper player.

**Checkpoint:**
* you should have filled out models.py with a class named CharApp or a name of your choosing, with your required fields to create a character on your game
* models.py should be in the game/web/chargen directory

## Create Views
While you will likely differ in how you structure your own web character generation, for our purposes we are going to have three basic views:

* the index (what you see when you navigate to yoursite.com/chargen
* application sheet (your detailed application sheet for a character)
* character creation sheet (where you’ll create your character)
### Index
Let’s get started with index first.

We’ll want characters to be able to see their submitted applications and pending applications, so let’s write what our index would look like for views.py:

    from .models import CharApp

    def index(request):
        current_user = request.user # current user logged in
        p_id = current_user.id # the player id
        # submitted apps under this player
        sub_apps = CharApp.objects.filter(player_id=p_id, submitted=True)
        context = {'sub_apps': sub_apps}
        return render(request, 'chargen/index.html', context)

_Note: We are using the player ID in order to fetch all applications they’ve either submitted or saved._

### Detail
Our detail page will have pertinent character application information our users can see. Since this is a basic demonstration, our detail page will only show two fields:

* character name
* character background

We will use the player ID again just to double-check that whoever tries to check our character page is actually the player who owns the application.

    def detail(request, app_id):
        app = CharApp.objects.get(app_id=app_id)
        name = app.char_name
        background = app.background
        submitted = app.submitted
        p_id = request.user.id
        context = {'name': name, 'background': background, 
            'p_id': p_id, 'submitted': submitted}
        return render(request, 'chargen/detail.html', context)`

## Creating

Predictably, our create function will be the most complicated of all of them, as it needs to accept information from the user, validate the information, and send the information to the server. Afterwards, if it is valid, the game will actually create a character that can be used. This views function will carry the meat of our character creation.

    def creating(request):
        user = request.user
        if request.method == 'POST':
            form = AppForm(request.POST)
            if form.is_valid():
                name = form.cleaned_data['name']
                background = form.cleaned_data['background']
                applied_date = datetime.now()
                submitted = True
                if 'save' in request.POST:
                    submitted = False
                app = CharApp(char_name=name, background=background, 
                date_applied=applied_date, player_id=user.id, 
                submitted=submitted)
                app.save()
                if submitted:
                    # Create the actual character object
                    typeclass = settings.BASE_CHARACTER_TYPECLASS
                    home = ObjectDB.objects.get_id(settings.GUEST_HOME)
                    # turn the permissionhandler to a string
                    perms = str(user.permissions)  
                    # create the character
                    char = create.create_object(typeclass=typeclass, key=name, 
                        home=home, permissions=perms)
                    user.db._playable_characters.append(char)
                    # add the right locks for the character so the player can
                    #  puppet it
                    char.locks.add("puppet:id(%i) or pid(%i) or perm(Immortals) "
                        "or pperm(Immortals)" % (char.id, user.id))
                    char.db.background = background # set the character background
                return HttpResponseRedirect('/chargen')
        else:
            form = AppForm()
        return render(request, 'chargen/create.html', {'form': form})

Note that we’ve used a Django Form to facilitate our character application. So we take an additional step to define a form in forms.py:

    from django import forms

    class AppForm(forms.Form):
        name = forms.CharField(label='Character Name', max_length=80)
        background = forms.CharField(label='Background')

You can fill this form with any fields you’d like. A real game will likely have more than a handful, including attributes like skills, race, proficiencies, stats, etc. 

Note also that we basically create the character using the Evennia API, and we grab the proper permissions from the playerDB object, to transfer to the character object. We take the user permissions attribute and turn that list of strings into a string object in order for the create_object function to properly process the permissions.

Most importantly, the following attributes must be set on the created character object:

* Evennia permissions
* puppet locks
* typeclass
* Evennia name
* home room

Other attributes are optional, such as the background attribute on our character. It may be a good idea to decompose this function and create a separate _create_character function in order to set up your character object the player owns. But with the Evennia API, setting custom attributes is as easy as doing it in the meat of your Evennia game directory.

After all of this, our views.py file should look like this:

    from django.shortcuts import render
    from .models import CharApp
    from .forms import AppForm
    from django.http import HttpResponseRedirect
    from datetime import datetime
    from evennia import create_object
    from django.conf import settings
    from evennia.utils import create

    def index(request):
        current_user = request.user # current user logged in
        p_id = current_user.id # the player id
        # submitted apps under this player
        sub_apps = CharApp.objects.filter(player_id=p_id, submitted=True)
        context = {'sub_apps': sub_apps}
        return render(request, 'chargen/index.html', context)

    def detail(request, app_id):
        app = CharApp.objects.get(app_id=app_id)
        name = app.char_name
        background = app.background
        submitted = app.submitted
        p_id = request.user.id
        context = {'name': name, 'background': background, 
            'p_id': p_id, 'submitted': submitted}
        return render(request, 'chargen/detail.html', context)`

    def creating(request):
        user = request.user
        if request.method == 'POST':
            form = AppForm(request.POST)
            if form.is_valid():
                name = form.cleaned_data['name']
                background = form.cleaned_data['background']
                applied_date = datetime.now()
                submitted = True
                if 'save' in request.POST:
                    submitted = False
                app = CharApp(char_name=name, background=background, 
                date_applied=applied_date, player_id=user.id, 
                submitted=submitted)
                app.save()
                if submitted:
                    # Create the actual character object
                    typeclass = settings.BASE_CHARACTER_TYPECLASS
                    home = ObjectDB.objects.get_id(settings.GUEST_HOME)
                    # turn the permissionhandler to a string
                    perms = str(user.permissions)  
                    # create the character
                    char = create.create_object(typeclass=typeclass, key=name, 
                        home=home, permissions=perms)
                    user.db._playable_characters.append(char)
                    # add the right locks for the character so the player can
                    #  puppet it
                    char.locks.add("puppet:id(%i) or pid(%i) or perm(Immortals) "
                        "or pperm(Immortals)" % (char.id, user.id))
                    char.db.background = background # set the character background
                return HttpResponseRedirect('/chargen')
        else:
            form = AppForm()
        return render(request, 'chargen/create.html', {'form': form})

### Checkpoint:
* you’ve defined a views.py that has an index, detail, and creating functions
* you’ve defined a forms.py that the creating views.py uses to validate character applications
* your mygame/web/chargen directory should now have a views.py and forms.py file

## Create Urls

Let’s create the URL patterns our app will use to access our character generation. Since we only have three views for now, we can define them thusly in chargen/urls.py:

    from django.conf.urls import url
    from . import views

    urlpatterns = [
        # ex: /chargen/
        url(r'^$', views.index, name='index'),
        # ex: /chargen/5/
        url(r'^(?P<app_id>[0-9]+)/$', views.detail, name='detail'),
        # ex: /chargen/create
        url(r'^create/$', views.creating, name='creating'),
    ]

You could change the format as you desire. To make it more secure, you could remove app_id from the detail url, and instead just fetch the player’s applications using a unifying field like player_id to find all the character application objects to display.

We must also update our /mygame/web/urls.py file too, so the main website knows where our app is located. Find the patterns line, and change it to include:

    patterns = [
        url(r'^chargen/', include('web.chargen.urls')),
    ]
### Checkpoint:
* you’ve created a urls.py file in the mygame/web/chargen directory

## HTML Templates

So we have our url patterns, views, and models defined. Now we must define our HTML templates that the actual user will see and interact with. Please note that you should tailor your template to your own needs. This is using the basic template that comes with Evennia, which is the prosimii template.

Take note that we use user.is_authenticated to make sure that the user cannot create a character without logging in.

These files will go into the /mygame/web/chargen/templates/chargen/ directory.
index.html

This HTML template should hold a list of all the applications the player currently has active. For this demonstration, we will only list the applications that the player has submitted. You could easily adjust this to include saved applications, or other types of applications if you have different kinds.

Please note that the variables in the HTML template have been defined in views.py, such as sub_apps.

    {% extends "base.html" %}
    {% block content %}
    {% if user.is_authenticated %}
        <h1>Character Generation</h1>
        {% if sub_apps %}
            <ul>
            {% for sub_app in sub_apps %}
                <li><a href="/chargen/{{ sub_app.app_id }}/">{{ sub_app.char_name }}</a></li>
            {% endfor %}
            </ul>
        {% else %}
            <p>You haven't submitted any character applications.</p>
        {% endif %}
      {% else %}
        <p>Please <a href="{% url 'login'%}">login</a>first.<a/></p>
    {% endif %}
    {% endblock %}

### detail.html

This page should show a detailed character sheet of their application. This will only show their name and character background. You will likely want to extend this to show many more fields for your game. In a full-fledged character generation, you may want to extend the boolean attribute of submitted to allow players to save character applications and submit them later.

    {% extends "base.html" %}
    {% block content %}
    <h1>Character Information</h1>
    {% if user.is_authenticated %}
        {% if user.id == p_id %}
            <h2>{{name}}</h2>
            <h2>Background</h2>
            <p>{{background}}</p>
            <p>Submitted: {{submitted}}</p>
        {% else %}
            <p>You didn't submit this character.</p>
        {% endif %}
    {% else %}
    <p>You aren't logged in.</p>
    {% endif %}
    {% endblock %}

### create.html

Our create HTML template will use the Django form we defined back in views.py/forms.py to drive the majority of the application process. There will be a form input for every field we defined in forms.py, which is handy. We have used POST as our method because we are sending information to the server that will update the database. As an alternative, GET would be much less secure. You can read up on documentation elsewhere on the web for GET vs. POST.

    {% extends "base.html" %}
    {% block content %}
    <h1>Character Creation</h1>
    {% if user.is_authenticated %}
    <form action="/chargen/create/" method="post">
        {% csrf_token %}
        {{ form }}
        <input type="submit" name="submit" value="Submit"/>
    </form>
    {% else %}
    <p>You aren't logged in.</p>
    {% endif %}
    {% endblock %}

### Checkpoint: 
* create a index.html, detail.html, create.html template in your /web/chargen/templates/chargen directory

## Wrapping it All Together

To sum up, you should have edited or created the following files:

mygame/web/urls.py
mygame/web/chargen/models.py
mygame/web/chargen/views.py
mygame/web/chargen/urls.py
mygame/web/chargen/templates/chargen/index.html
mygame/web/chargen/templates/chargen/create.html
mygame/web/chargen/templates/chargen/detail.html

Once you have all these files in your mygame folder, go ahead and run:

evennia makemigrations
evennia migrate

In your mygame directory in order to create and update the models. Navigate to yourwebsite.com/chargen once you’ve logged in. This should hopefully give you a good starting point in figuring out how you’d like to approach your own web generation. The main difficulties are in setting the appropriate settings on your newly created character object. Thankfully, the Evennia API makes this easy.