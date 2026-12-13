"""
QBrushData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qbrush.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import Qt


class QBrushData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBrushData: a plain Python object standing in front
  of one C++ QBrushData.

  C++ hands a QBrushData around as a copy, so every C++ QBrushData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QBrushData yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QBrushData that Python can read
  are attributes, 4 in all: 'ref', 'style', 'color', 'transform'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBrushData::~QBrushData()': the destructor: Python removes its C++
    QBrushData by it, and has no other use for it.
  - Qt's 'QBrushData::QBrushData(QBrushData &&a0)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QBrushData &QBrushData::operator=(const QBrushData &a0)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QBrushData &QBrushData::operator=(QBrushData &&a0)': assignment:
    Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QBrushData is created by 'QBrushData(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBrushData back gives a copy the ritual made for
    Python, in a new cute QBrushData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBrushData'

  #  Qt's '~QBrushData()'. Naming it makes this a value class: Python owns
  #  every C++ QBrushData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QBrushDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBrushData, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  ref = Field()
  style = Field()
  color = Field()
  transform = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QBrushData::ref' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QBrushData. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QBrushData::ref
    address = self.uglySide.call('ritual_get_10QBrushData3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @style.GET
  def _getStyle(self) -> Qt.BrushStyle:
    """
    Reads Qt's data member 'Qt::BrushStyle QBrushData::style'.
    """
    #  reads the data member Qt::BrushStyle QBrushData::style
    return Qt.BrushStyle(self.uglySide.call('ritual_get_10QBrushData5style'))

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QBrushData::color' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QBrushData. It keeps this object alive while it is held.
    """
    #  reads the data member QColor QBrushData::color
    address = self.uglySide.call('ritual_get_10QBrushData5color')
    from . import QColor
    return QColor._cuteInside(address, self)

  @transform.GET
  def _getTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QBrushData::transform' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QBrushData. It keeps this object alive while it is held.
    """
    #  reads the data member QTransform QBrushData::transform
    address = self.uglySide.call('ritual_get_10QBrushData9transform')
    from . import QTransform
    return QTransform._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QBrushData::ref'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QBrushData::ref
    self.uglySide.call('ritual_set_10QBrushData3ref', self._valueOf(value))

  @style.SET
  def _setStyle(self, value: Qt.BrushStyle) -> None:
    """
    Writes Qt's data member 'Qt::BrushStyle QBrushData::style'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.BrushStyle):
      raise TypeException('style', value, Qt.BrushStyle)
    #  writes the data member Qt::BrushStyle QBrushData::style
    self.uglySide.call('ritual_set_10QBrushData5style', value.value)

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QBrushData::color'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor QBrushData::color
    self.uglySide.call('ritual_set_10QBrushData5color', self._valueOf(value))

  @transform.SET
  def _setTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QBrushData::transform'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('transform', value, QTransform)
    #  writes the data member QTransform QBrushData::transform
    self.uglySide.call(
        'ritual_set_10QBrushData9transform', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBrushData:
    """
    Gives a new QBrushData made by Qt's copy constructor: a C++ QBrushData of
    its own, which Python owns, holding what this one holds.
    """
    return QBrushData(self)

  def __deepcopy__(self, memo: dict) -> QBrushData:
    """As '__copy__': C++ copies a QBrushData whole."""
    return QBrushData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QBrushData::QBrushData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbrushdata.html#QBrushData
    """
    #  QBrushData::QBrushData()
    self._noteCreation(QBrushData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QBrushDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, a0: QBrushData) -> None:
    """
    Calls Qt's 'QBrushData::QBrushData(const QBrushData &a0)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbrushdata.html#QBrushData

    Parameters
    ----------

    a0 : QBrushData
      Passed on as a value: Qt reads the C++ QBrushData, which stays Python's
      own.
    """
    #  QBrushData::QBrushData(const QBrushData &a0)
    self._noteCreation(QBrushData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QBrushDataC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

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
