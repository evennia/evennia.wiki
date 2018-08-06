
README
======

Griatch 2013 - 

This folder contains helper scripts for manipulating and creating wiki pages. 

1. Checkout master branch, pull 
2. create_index.py        - (run from pylib dir). Creates the
                            Wiki-Index.md page from the wiki sources. 
3. update_default_cmds.py - (run from Evennia shell). Creates the
                            Default-Command-Help.md page from the Evennia sources. 
4. api2md.py              - (run from Evennia shell). Builds the API documentation. 
5. Commit to master branch / push changes upstream
6. Checkout sphinx branch, merge master
7. Edit update_rest_docs.py to adjust index creation with new pages.
8. Edit shinx/conf.py to update version numbers and year
9. update_rest_docs.py    - (run from pylib dir). Run this to sync the
                             ReST docs with the rest of the documentation.  ReadTheDocs will pick
                             this up once committed to the repo. Updates will appear in the sphinx/
                             directory.

# Don't run 

convert_wiki_links.py  - this was done to convert a certain format of
                         wiki link that was not recognized by ReST converters.  It should
                         probably not need to be run again. 


# Notes 

Run 'make html' in the sphinx directory to create local version of
html output. The output will appear in sphinx/.build directory.
