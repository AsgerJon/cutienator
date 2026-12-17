"""
The namespace 'QColorConstants' of Qt, a package of 'cutienator.QtGui': the
colors Qt has constants of, under the names C++ has for them.

  from cutienator.QtGui import QColorConstants
  QColorConstants.Red

Each time one is asked for it is a new QColor: C++ has them as constants and
hands them around as copies, so a program that changes one, as by
'setAlpha', changes its own alone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, on the shape PackageGenerator
#  gives a package, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'Color0',
    'Color1',
    'Black',
    'White',
    'DarkGray',
    'Gray',
    'LightGray',
    'Red',
    'Green',
    'Blue',
    'Cyan',
    'Magenta',
    'Yellow',
    'DarkRed',
    'DarkGreen',
    'DarkBlue',
    'DarkCyan',
    'DarkMagenta',
    'DarkYellow',
    'Transparent',
    'Svg',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from .. import QColor
  from . import Svg

  Color0: QColor
  Color1: QColor
  Black: QColor
  White: QColor
  DarkGray: QColor
  Gray: QColor
  LightGray: QColor
  Red: QColor
  Green: QColor
  Blue: QColor
  Cyan: QColor
  Magenta: QColor
  Yellow: QColor
  DarkRed: QColor
  DarkGreen: QColor
  DarkBlue: QColor
  DarkCyan: QColor
  DarkMagenta: QColor
  DarkYellow: QColor
  Transparent: QColor
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QColorConstants'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {}
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The numbers of each constant, of which a QColor is made each time it is
  #  asked for: its red, green and blue, and its alpha where it is not whole.
  __constant_values__ = {
      'Color0': (0, 0, 0),
      'Color1': (255, 255, 255),
      'Black': (0, 0, 0),
      'White': (255, 255, 255),
      'DarkGray': (128, 128, 128),
      'Gray': (160, 160, 164),
      'LightGray': (192, 192, 192),
      'Red': (255, 0, 0),
      'Green': (0, 255, 0),
      'Blue': (0, 0, 255),
      'Cyan': (0, 255, 255),
      'Magenta': (255, 0, 255),
      'Yellow': (255, 255, 0),
      'DarkRed': (128, 0, 0),
      'DarkGreen': (0, 128, 0),
      'DarkBlue': (0, 0, 128),
      'DarkCyan': (0, 128, 128),
      'DarkMagenta': (128, 0, 128),
      'DarkYellow': (128, 128, 0),
      'Transparent': (0, 0, 0, 0),
  }
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'Svg',
  )
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {}


  def __getattr__(name: str) -> Any:
    """
    Gives a name of this package, as 'QColorConstants.Red'. Python calls
    this for a name the package does not hold, and a color is never kept
    here, so each is a new QColor. A namespace inside is a package of its
    own.

    Raises
    ------

    AttributeError
      The package has nothing of that name.
    """
    if name in __constant_values__:
      from .. import QColor
      return QColor(*__constant_values__[name])
    if name in __space_packages__:
      return importlib.import_module('.%s' % name, __name__)
    infoSpec = """module '%s' has no attribute '%s'"""
    raise AttributeError(infoSpec % (__name__, name))


  def __dir__() -> List[str]:
    """Names everything of the package, brought in or not."""
    return [*__all__]
