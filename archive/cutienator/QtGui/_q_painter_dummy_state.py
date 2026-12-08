"""
QPainterDummyState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpainter_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPainterDummyState to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QPainterDummyState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPainterDummyState: a plain Python object standing in
  front of one C++ QPainterDummyState.

  C++ hands a QPainterDummyState around as a copy, so every C++
  QPainterDummyState behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPainterDummyState yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QPainterDummyState that
  Python can read are attributes, 4 in all: 'font', 'pen', 'brush',
  'transform'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPainterDummyState::~QPainterDummyState()': the destructor: Python
    removes its C++ QPainterDummyState by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPainterDummyState is created at the first use, not by
    'QPainterDummyState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPainterDummyState back gives a copy the ritual made
    for Python, in a new cute QPainterDummyState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPainterDummyState'

  #  Qt's '~QPainterDummyState()'. Naming it makes this a value class: Python
  #  owns every C++ QPainterDummyState behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QPainterDummyStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPainterDummyState, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  font = Field()
  pen = Field()
  brush = Field()
  transform = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QPainterDummyState::font' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPainterDummyState. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QPainterDummyState::font
    address = self.uglySide.call('ritual_get_18QPainterDummyState4font')
    from . import QFont
    return QFont._cuteInside(address, self)

  @pen.GET
  def _getPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QPainterDummyState::pen' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPainterDummyState. It keeps this object alive while it is held.
    """
    #  reads the data member QPen QPainterDummyState::pen
    address = self.uglySide.call('ritual_get_18QPainterDummyState3pen')
    from . import QPen
    return QPen._cuteInside(address, self)

  @brush.GET
  def _getBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QPainterDummyState::brush' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPainterDummyState. It keeps this object alive while it is
    held.
    """
    #  reads the data member QBrush QPainterDummyState::brush
    address = self.uglySide.call('ritual_get_18QPainterDummyState5brush')
    from . import QBrush
    return QBrush._cuteInside(address, self)

  @transform.GET
  def _getTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QPainterDummyState::transform' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPainterDummyState. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTransform QPainterDummyState::transform
    address = self.uglySide.call('ritual_get_18QPainterDummyState9transform')
    from . import QTransform
    return QTransform._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QPainterDummyState::font'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QPainterDummyState::font
    self.uglySide.call(
        'ritual_set_18QPainterDummyState4font', self._valueOf(value),
    )

  @pen.SET
  def _setPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QPainterDummyState::pen'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QPen
    if not isinstance(value, QPen):
      raise TypeException('pen', value, QPen)
    #  writes the data member QPen QPainterDummyState::pen
    self.uglySide.call(
        'ritual_set_18QPainterDummyState3pen', self._valueOf(value),
    )

  @brush.SET
  def _setBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QPainterDummyState::brush'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('brush', value, QBrush)
    #  writes the data member QBrush QPainterDummyState::brush
    self.uglySide.call(
        'ritual_set_18QPainterDummyState5brush', self._valueOf(value),
    )

  @transform.SET
  def _setTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QPainterDummyState::transform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('transform', value, QTransform)
    #  writes the data member QTransform QPainterDummyState::transform
    self.uglySide.call(
        'ritual_set_18QPainterDummyState9transform', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPainterDummyState:
    """
    Gives a new QPainterDummyState made by Qt's copy constructor: a C++
    QPainterDummyState of its own, which Python owns, holding what this one
    holds.
    """
    return QPainterDummyState(self)

  def __deepcopy__(self, memo: dict) -> QPainterDummyState:
    """As '__copy__': C++ copies a QPainterDummyState whole."""
    return QPainterDummyState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPainterDummyState::QPainterDummyState()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterdummystate.html#QPainterDummyState
    """
    #  QPainterDummyState::QPainterDummyState()
    self._noteCreation(QPainterDummyState, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QPainterDummyStateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPainterDummyState) -> None:
    """
    Notes what was given, for Qt's
    'QPainterDummyState::QPainterDummyState(const QPainterDummyState
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterdummystate.html#QPainterDummyState

    Parameters
    ----------

    other : QPainterDummyState
      Passed on as a value: Qt reads the C++ QPainterDummyState, which stays
      Python's own.
    """
    #  QPainterDummyState::QPainterDummyState(const QPainterDummyState
    #      &other)
    self._noteCreation(QPainterDummyState, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QPainterDummyStateC1ERKS_',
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
