
README
======

This folder contains helper scripts for manipulating 
and creating wiki pages. 

# Run in master branch 
create_index.py        - Creates the Wiki-Index.md page from the wiki sources. Run directly from pylib dir.
update_default_cmds.py - Creates the Default-Command-Help.md page from the Evennia sources. Run from evennia shell.
api2md.py              - Builds the API documentation. Run from evennia shell.

# Run in sphinx branch, after merging from master branch updated as above
update_rest_docs.py    - Run this to sync the ReST docs with the rest of the documentation. 
                         ReadTheDocs will pick this up once committed to the repo. Updates will appear in the sphinx/ directory. 
                         Run by importing from evennia shell.

# Don't run 
convert_wiki_links.py  - this was done to convert a certain format of wiki link that was not recognized by ReST converters. 
                         It should probably not need to be run again. 


Run 'make html' in the sphinx directory to create html output. The output will appear in sphinx/.build directory.
