"""
Qt3DExtras::AtlasTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qtextureatlas_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::AtlasTexture to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class AtlasTexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DExtras::AtlasTexture: a plain Python object
  standing in front of one C++ Qt3DExtras::AtlasTexture.

  C++ hands a Qt3DExtras::AtlasTexture around as a copy, so every C++
  Qt3DExtras::AtlasTexture behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DExtras::AtlasTexture yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DExtras::AtlasTexture that Python can read are attributes, 2 in all:
  'position', 'padding'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DExtras::AtlasTexture::~AtlasTexture()': the destructor: Python
    removes its C++ Qt3DExtras::AtlasTexture by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DExtras::AtlasTexture is created at the first use, not by
    'Qt3DExtras::AtlasTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DExtras::AtlasTexture back gives a copy the ritual
    made for Python, in a new cute Qt3DExtras::AtlasTexture.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::AtlasTexture'

  #  Qt's '~Qt3DExtras::AtlasTexture()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DExtras::AtlasTexture behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DExtras12AtlasTextureD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::AtlasTexture, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  position = Field()
  padding = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.GET
  def _getPosition(self) -> QRect:
    """
    Reads Qt's data member 'QRect Qt3DExtras::AtlasTexture::position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DExtras::AtlasTexture. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect Qt3DExtras::AtlasTexture::position
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras12AtlasTexture8position',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @padding.GET
  def _getPadding(self) -> int:
    """
    Reads Qt's data member 'int Qt3DExtras::AtlasTexture::padding'.
    """
    #  reads the data member int Qt3DExtras::AtlasTexture::padding
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras12AtlasTexture7padding',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.SET
  def _setPosition(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect Qt3DExtras::AtlasTexture::position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('position', value, QRect)
    #  writes the data member QRect Qt3DExtras::AtlasTexture::position
    self.uglySide.call(
        'ritual_set_10Qt3DExtras12AtlasTexture8position',
        self._valueOf(value),
    )

  @padding.SET
  def _setPadding(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DExtras::AtlasTexture::padding'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('padding', value, int)
    #  writes the data member int Qt3DExtras::AtlasTexture::padding
    self.uglySide.call(
        'ritual_set_10Qt3DExtras12AtlasTexture7padding', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AtlasTexture:
    """
    Gives a new Qt3DExtras::AtlasTexture made by Qt's copy constructor: a C++
    Qt3DExtras::AtlasTexture of its own, which Python owns, holding what this
    one holds.
    """
    return AtlasTexture(self)

  def __deepcopy__(self, memo: dict) -> AtlasTexture:
    """As '__copy__': C++ copies a Qt3DExtras::AtlasTexture whole."""
    return AtlasTexture(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::AtlasTexture::AtlasTexture()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-atlastexture.html#AtlasTexture
    """
    #  Qt3DExtras::AtlasTexture::AtlasTexture()
    self._noteCreation(AtlasTexture, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras12AtlasTextureC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AtlasTexture) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::AtlasTexture::AtlasTexture(const Qt3DExtras::AtlasTexture
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-atlastexture.html#AtlasTexture

    Parameters
    ----------

    other : AtlasTexture
      Passed on as a value: Qt reads the C++ Qt3DExtras::AtlasTexture, which
      stays Python's own.
    """
    #  Qt3DExtras::AtlasTexture::AtlasTexture(const Qt3DExtras::AtlasTexture
    #      &other)
    self._noteCreation(AtlasTexture, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras12AtlasTextureC1ERKS0_',
        self._valueOf(other),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
