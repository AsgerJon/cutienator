"""
DrawHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DrawHelper to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class DrawHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DrawHelper: a plain Python object standing in front
  of one C++ DrawHelper.

  C++ hands a DrawHelper around as a copy, so every C++ DrawHelper behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's DrawHelper yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's DrawHelper that Python can read
  are attributes, 5 in all: 'blendColor', 'bitmapBlit', 'alphamapBlit',
  'alphaRGBBlit', 'fillRect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DrawHelper::~DrawHelper()': the destructor: Python removes its C++
    DrawHelper by it, and has no other use for it.
  - Qt's 'writes the data member ProcessSpans DrawHelper::blendColor': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member BitmapBlitFunc DrawHelper::bitmapBlit': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member AlphamapBlitFunc DrawHelper::alphamapBlit':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member AlphaRGBBlitFunc DrawHelper::alphaRGBBlit':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member RectFillFunc DrawHelper::fillRect': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ DrawHelper is created at the first use, not by 'DrawHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a DrawHelper back gives a copy the ritual made for
    Python, in a new cute DrawHelper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DrawHelper'

  #  Qt's '~DrawHelper()'. Naming it makes this a value class: Python owns
  #  every C++ DrawHelper behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10DrawHelperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DrawHelper, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  blendColor = Field()
  bitmapBlit = Field()
  alphamapBlit = Field()
  alphaRGBBlit = Field()
  fillRect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @blendColor.GET
  def _getBlendColor(self) -> Optional[int]:
    """
    Reads Qt's data member 'ProcessSpans DrawHelper::blendColor'.
    """
    #  reads the data member ProcessSpans DrawHelper::blendColor
    return self.uglySide.call('ritual_get_10DrawHelper10blendColor')

  @bitmapBlit.GET
  def _getBitmapBlit(self) -> Optional[int]:
    """
    Reads Qt's data member 'BitmapBlitFunc DrawHelper::bitmapBlit'.
    """
    #  reads the data member BitmapBlitFunc DrawHelper::bitmapBlit
    return self.uglySide.call('ritual_get_10DrawHelper10bitmapBlit')

  @alphamapBlit.GET
  def _getAlphamapBlit(self) -> Optional[int]:
    """
    Reads Qt's data member 'AlphamapBlitFunc DrawHelper::alphamapBlit'.
    """
    #  reads the data member AlphamapBlitFunc DrawHelper::alphamapBlit
    return self.uglySide.call('ritual_get_10DrawHelper12alphamapBlit')

  @alphaRGBBlit.GET
  def _getAlphaRGBBlit(self) -> Optional[int]:
    """
    Reads Qt's data member 'AlphaRGBBlitFunc DrawHelper::alphaRGBBlit'.
    """
    #  reads the data member AlphaRGBBlitFunc DrawHelper::alphaRGBBlit
    return self.uglySide.call('ritual_get_10DrawHelper12alphaRGBBlit')

  @fillRect.GET
  def _getFillRect(self) -> Optional[int]:
    """
    Reads Qt's data member 'RectFillFunc DrawHelper::fillRect'.
    """
    #  reads the data member RectFillFunc DrawHelper::fillRect
    return self.uglySide.call('ritual_get_10DrawHelper8fillRect')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DrawHelper:
    """
    Gives a new DrawHelper made by Qt's copy constructor: a C++ DrawHelper of
    its own, which Python owns, holding what this one holds.
    """
    return DrawHelper(self)

  def __deepcopy__(self, memo: dict) -> DrawHelper:
    """As '__copy__': C++ copies a DrawHelper whole."""
    return DrawHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DrawHelper::DrawHelper()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/drawhelper.html#DrawHelper
    """
    #  DrawHelper::DrawHelper()
    self._noteCreation(DrawHelper, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10DrawHelperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DrawHelper) -> None:
    """
    Notes what was given, for Qt's 'DrawHelper::DrawHelper(const DrawHelper
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/drawhelper.html#DrawHelper

    Parameters
    ----------

    other : DrawHelper
      Passed on as a value: Qt reads the C++ DrawHelper, which stays Python's
      own.
    """
    #  DrawHelper::DrawHelper(const DrawHelper &other)
    self._noteCreation(DrawHelper, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10DrawHelperC1ERKS_', self._valueOf(other),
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
