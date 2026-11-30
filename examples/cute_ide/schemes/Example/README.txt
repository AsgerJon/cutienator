THE EXAMPLE SCHEME, FOR ARTISTS
===============================

A color scheme of Cute IDE is a folder: a file called scheme.json and
the pictures it names. This folder is one, made to be read. Choose it
in Cute IDE (View > Color Scheme > Example), open a file of Python
with a class, functions, docstrings, comments and imports, and every
picture tells you where it goes and how it behaves.

To make your own: copy this folder, give it a new name, put your
pictures in 'art', and change scheme.json as below. Put the folder in
'schemes' beside Cute IDE's session file (on Linux
~/.config/cute_ide/schemes/), then View > Color Scheme > Reload Color
Schemes.


WHERE A PICTURE CAN GO
----------------------

Cute IDE knows these kinds of lines:

  docstring   the text in triple quotes under a class or a function
  comment     a line that is only a comment
  decorator   a line starting with @
  import      an import line
  class, def  the first line of a class, of a function
  code        any other line

and these blocks, the lines inside them:

  classBody   the lines of a class
  defBody     the lines of a function
  module      the whole file

A line takes the background of its own kind first. If its kind has
none, it takes that of the block it stands in, the innermost first.
So a docstring inside a function shows the docstring's picture, and
the other lines of the function show the function body's.


THE FOUR KINDS OF BACKGROUND
----------------------------

1. A WINDOW (docstring, classBody, defBody only)

     "docstring": {"window": "windows", "opacity": 0.3}

   The picture covers the whole editor and stands still. The lines of
   the docstring are a window onto it: as you scroll, the window
   slides over the picture and shows what lies behind it. Each class
   or function gets one picture from the POOL (here "windows", a list
   of pictures, see 'pools' below) and keeps it, so a file shows a
   different picture under each docstring.

   Pictures: wide, 1920 x 1080 or larger. The middle always shows; on
   a narrow window the sides are cut off.

2. A TILE

     "classBody": {"image": "art/tile.png", "opacity": 0.1,
                   "mode": "tile"}

   A small picture repeated down and across, moving with the code, as
   paper, cloth or grain. Make it seamless: its right edge should meet
   its left, its bottom its top.

3. A FIXED PICTURE

     "import": {"image": "art/fixed.png", "opacity": 0.25,
                "mode": "fixed"}

   One picture over the whole editor, held still; only the lines of
   that kind show it.

4. A COLOR

     "comment": {"color": "#2b3040"}

   A plain color. Add two more digits for see-through: "#2b304080" is
   half see-through.


OPACITY
-------

'opacity' is how strongly a picture shows, from 0 (not at all) to 1
(fully). Code has to stay readable over it: 0.2 to 0.3 suits windows,
0.05 to 0.15 tiles. Bright, busy pictures want less. Check that you
can still read a docstring over the brightest part of each picture.


SCHEME.JSON, LINE BY LINE
-------------------------

  "name"         the name shown in Cute IDE; it must not be empty.
  "author"       who made it: your name, as you want it shown.
  "description"  a sentence or two about it, shown in the settings.
  "placeholder"  true only for art waiting to be replaced; leave it
                 out for your own.
  "base"         "Cute Dark" or "Cute Light": the colors of the code
                 start from that scheme.
  "colors"       the colors you change, by name, as "#rrggbb", with
                 "bold" or "italic" after it if you like. Here:
                 keywords orange and bold, strings green, comments
                 grey and italic. Settings > Color Scheme lists all of
                 the names and shows each change at once.
  "fonts"        fonts for the code, the one you prefer first; the
                 first one the computer has is used.
  "pools"        named lists of pictures, for windows.
  "regions"      the background of each kind of line or block, as
                 above.

Paths of pictures are inside the folder, with forward slashes:
"art/window_1.png". If a picture is missing, or a name is misspelled,
Cute IDE refuses the scheme and says which file and which line.


THIS FOLDER
-----------

  scheme.json        the scheme
  art/window_1.png   behind docstrings, pool "windows", picture 1
  art/window_2.png   behind docstrings, pool "windows", picture 2
  art/body.png       behind function bodies, pool "bodies"
  art/tile.png       tiled behind class bodies
  art/fixed.png      fixed behind imports

The pictures of this example were drawn by code, to explain. The ten
other schemes that come with Cute IDE are placeholder art drawn by
code too. Your own art is welcome in their place.
