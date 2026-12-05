"""
QPenPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpen_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPenPrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QBrush
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']


class QPenPrivate(QSharedData):
  """
  The cute side of Qt's QPenPrivate: a plain Python object standing in front
  of one C++ QPenPrivate.

  It is built on the cute 'QSharedData', as Qt's QPenPrivate is built on Qt's
  QSharedData, and has everything that class has.

  C++ hands a QPenPrivate around as a copy, so every C++ QPenPrivate behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPenPrivate yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QPenPrivate that Python can read
  are attributes, 9 in all: 'width', 'brush', 'style', 'capStyle',
  'joinStyle', 'dashPattern', 'dashOffset', 'miterLimit', 'cosmetic'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPenPrivate::~QPenPrivate()': the destructor: Python removes its
    C++ QPenPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPenPrivate is created at the first use, not by
    'QPenPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPenPrivate back gives a copy the ritual made for
    Python, in a new cute QPenPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPenPrivate'

  #  Qt's '~QPenPrivate()'. Naming it makes this a value class: Python owns
  #  every C++ QPenPrivate behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QPenPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPenPrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  width = Field()
  brush = Field()
  style = Field()
  capStyle = Field()
  joinStyle = Field()
  dashPattern = Field()
  dashOffset = Field()
  miterLimit = Field()
  cosmetic = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.GET
  def _getWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QPenPrivate::width'.
    """
    #  reads the data member qreal QPenPrivate::width
    return self.uglySide.call('ritual_get_11QPenPrivate5width')

  @brush.GET
  def _getBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QPenPrivate::brush' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPenPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QPenPrivate::brush
    address = self.uglySide.call('ritual_get_11QPenPrivate5brush')
    from . import QBrush
    return QBrush._cuteInside(address, self)

  @style.GET
  def _getStyle(self) -> Qt.PenStyle:
    """
    Reads Qt's data member 'Qt::PenStyle QPenPrivate::style'.
    """
    #  reads the data member Qt::PenStyle QPenPrivate::style
    return Qt.PenStyle(self.uglySide.call('ritual_get_11QPenPrivate5style'))

  @capStyle.GET
  def _getCapStyle(self) -> Qt.PenCapStyle:
    """
    Reads Qt's data member 'Qt::PenCapStyle QPenPrivate::capStyle'.
    """
    #  reads the data member Qt::PenCapStyle QPenPrivate::capStyle
    return Qt.PenCapStyle(self.uglySide.call(
        'ritual_get_11QPenPrivate8capStyle',
    ))

  @joinStyle.GET
  def _getJoinStyle(self) -> Qt.PenJoinStyle:
    """
    Reads Qt's data member 'Qt::PenJoinStyle QPenPrivate::joinStyle'.
    """
    #  reads the data member Qt::PenJoinStyle QPenPrivate::joinStyle
    return Qt.PenJoinStyle(self.uglySide.call(
        'ritual_get_11QPenPrivate9joinStyle',
    ))

  @dashPattern.GET
  def _getDashPattern(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QPenPrivate::dashPattern' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPenPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<qreal> QPenPrivate::dashPattern
    address = self.uglySide.call('ritual_get_11QPenPrivate11dashPattern')
    return QList[float]._cuteInside(address, self)

  @dashOffset.GET
  def _getDashOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QPenPrivate::dashOffset'.
    """
    #  reads the data member qreal QPenPrivate::dashOffset
    return self.uglySide.call('ritual_get_11QPenPrivate10dashOffset')

  @miterLimit.GET
  def _getMiterLimit(self) -> float:
    """
    Reads Qt's data member 'qreal QPenPrivate::miterLimit'.
    """
    #  reads the data member qreal QPenPrivate::miterLimit
    return self.uglySide.call('ritual_get_11QPenPrivate10miterLimit')

  @cosmetic.GET
  def _getCosmetic(self) -> int:
    """
    Reads Qt's data member 'uint QPenPrivate::cosmetic'.
    """
    #  reads the data member uint QPenPrivate::cosmetic
    return self.uglySide.call('ritual_get_11QPenPrivate8cosmetic')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.SET
  def _setWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPenPrivate::width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('width', value, int, float)
    #  writes the data member qreal QPenPrivate::width
    self.uglySide.call('ritual_set_11QPenPrivate5width', value)

  @brush.SET
  def _setBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QPenPrivate::brush'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('brush', value, QBrush)
    #  writes the data member QBrush QPenPrivate::brush
    self.uglySide.call(
        'ritual_set_11QPenPrivate5brush', self._valueOf(value),
    )

  @style.SET
  def _setStyle(self, value: Qt.PenStyle) -> None:
    """
    Writes Qt's data member 'Qt::PenStyle QPenPrivate::style'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.PenStyle):
      raise TypeException('style', value, Qt.PenStyle)
    #  writes the data member Qt::PenStyle QPenPrivate::style
    self.uglySide.call('ritual_set_11QPenPrivate5style', value.value)

  @capStyle.SET
  def _setCapStyle(self, value: Qt.PenCapStyle) -> None:
    """
    Writes Qt's data member 'Qt::PenCapStyle QPenPrivate::capStyle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.PenCapStyle):
      raise TypeException('capStyle', value, Qt.PenCapStyle)
    #  writes the data member Qt::PenCapStyle QPenPrivate::capStyle
    self.uglySide.call('ritual_set_11QPenPrivate8capStyle', value.value)

  @joinStyle.SET
  def _setJoinStyle(self, value: Qt.PenJoinStyle) -> None:
    """
    Writes Qt's data member 'Qt::PenJoinStyle QPenPrivate::joinStyle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.PenJoinStyle):
      raise TypeException('joinStyle', value, Qt.PenJoinStyle)
    #  writes the data member Qt::PenJoinStyle QPenPrivate::joinStyle
    self.uglySide.call('ritual_set_11QPenPrivate9joinStyle', value.value)

  @dashPattern.SET
  def _setDashPattern(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QPenPrivate::dashPattern'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('dashPattern', value, QList[float])
    #  writes the data member QList<qreal> QPenPrivate::dashPattern
    self.uglySide.call(
        'ritual_set_11QPenPrivate11dashPattern', self._valueOf(value),
    )

  @dashOffset.SET
  def _setDashOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPenPrivate::dashOffset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dashOffset', value, int, float)
    #  writes the data member qreal QPenPrivate::dashOffset
    self.uglySide.call('ritual_set_11QPenPrivate10dashOffset', value)

  @miterLimit.SET
  def _setMiterLimit(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPenPrivate::miterLimit'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('miterLimit', value, int, float)
    #  writes the data member qreal QPenPrivate::miterLimit
    self.uglySide.call('ritual_set_11QPenPrivate10miterLimit', value)

  @cosmetic.SET
  def _setCosmetic(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPenPrivate::cosmetic'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cosmetic', value, int)
    #  writes the data member uint QPenPrivate::cosmetic
    self.uglySide.call('ritual_set_11QPenPrivate8cosmetic', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPenPrivate:
    """
    Gives a new QPenPrivate made by Qt's copy constructor: a C++ QPenPrivate
    of its own, which Python owns, holding what this one holds.
    """
    return QPenPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPenPrivate:
    """As '__copy__': C++ copies a QPenPrivate whole."""
    return QPenPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QBrush, float, Qt.PenStyle, Qt.PenCapStyle, Qt.PenJoinStyle)
  def __init__(
      self,
      brush: QBrush,
      width: float,
      penStyle: Qt.PenStyle,
      _capStyle: Qt.PenCapStyle,
      _joinStyle: Qt.PenJoinStyle,
  ) -> None:
    """
    Notes what was given, for Qt's 'QPenPrivate::QPenPrivate(const QBrush
    &brush, qreal width, Qt::PenStyle a2, Qt::PenCapStyle a3,
    Qt::PenJoinStyle _joinStyle)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpenprivate.html#QPenPrivate

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    width : float
      Passed on as it is.

    penStyle : Qt.PenStyle
      Passed on as its number.

    _capStyle : Qt.PenCapStyle
      Passed on as its number.

    _joinStyle : Qt.PenJoinStyle
      Passed on as its number.
    """
    #  QPenPrivate::QPenPrivate(const QBrush &brush, qreal width,
    #      Qt::PenStyle a2, Qt::PenCapStyle a3, Qt::PenJoinStyle _joinStyle)
    self._noteCreation(QPenPrivate, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QPenPrivateC1ERK6QBrushdN2Qt8PenStyleENS3_11PenCapStyle'
        'ENS3_12PenJoinStyleE',
        self._valueOf(brush), width, penStyle.value, _capStyle.value,
        _joinStyle.value,
    ))

  @overload(THIS)
  def __init__(self, other: QPenPrivate) -> None:
    """
    Notes what was given, for Qt's 'QPenPrivate::QPenPrivate(const
    QPenPrivate &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpenprivate.html#QPenPrivate

    Parameters
    ----------

    other : QPenPrivate
      Passed on as a value: Qt reads the C++ QPenPrivate, which stays
      Python's own.
    """
    #  QPenPrivate::QPenPrivate(const QPenPrivate &other)
    self._noteCreation(QPenPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QPenPrivateC1ERKS_', self._valueOf(other),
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
