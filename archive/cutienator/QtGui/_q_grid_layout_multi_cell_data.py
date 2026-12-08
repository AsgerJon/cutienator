"""
QGridLayoutMultiCellData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QGridLayoutMultiCellData to be private: it declares the class in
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


class QGridLayoutMultiCellData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGridLayoutMultiCellData: a plain Python object
  standing in front of one C++ QGridLayoutMultiCellData.

  C++ hands a QGridLayoutMultiCellData around as a copy, so every C++
  QGridLayoutMultiCellData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGridLayoutMultiCellData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QGridLayoutMultiCellData that Python can read are attributes, 2 in all:
  'q_box', 'q_stretch'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGridLayoutMultiCellData::~QGridLayoutMultiCellData()': the
    destructor: Python removes its C++ QGridLayoutMultiCellData by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QGridLayoutMultiCellData is created at the first use, not by
    'QGridLayoutMultiCellData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGridLayoutMultiCellData back gives a copy the ritual
    made for Python, in a new cute QGridLayoutMultiCellData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGridLayoutMultiCellData'

  #  Qt's '~QGridLayoutMultiCellData()'. Naming it makes this a value class:
  #  Python owns every C++ QGridLayoutMultiCellData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QGridLayoutMultiCellDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGridLayoutMultiCellData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_box = Field()
  q_stretch = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_box.GET
  def _getQ_box(self) -> QGridLayoutBox:
    """
    Reads Qt's data member 'QGridLayoutBox QGridLayoutMultiCellData::q_box'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGridLayoutMultiCellData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QGridLayoutBox QGridLayoutMultiCellData::q_box
    address = self.uglySide.call(
        'ritual_get_24QGridLayoutMultiCellData5q_box',
    )
    from . import QGridLayoutBox
    return QGridLayoutBox._cuteInside(address, self)

  @q_stretch.GET
  def _getQ_stretch(self) -> int:
    """
    Reads Qt's data member 'int QGridLayoutMultiCellData::q_stretch'.
    """
    #  reads the data member int QGridLayoutMultiCellData::q_stretch
    return self.uglySide.call(
        'ritual_get_24QGridLayoutMultiCellData9q_stretch',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_box.SET
  def _setQ_box(self, value: QGridLayoutBox) -> None:
    """
    Writes Qt's data member 'QGridLayoutBox QGridLayoutMultiCellData::q_box'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGridLayoutBox
    if not isinstance(value, QGridLayoutBox):
      raise TypeException('q_box', value, QGridLayoutBox)
    #  writes the data member QGridLayoutBox QGridLayoutMultiCellData::q_box
    self.uglySide.call(
        'ritual_set_24QGridLayoutMultiCellData5q_box', self._valueOf(value),
    )

  @q_stretch.SET
  def _setQ_stretch(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGridLayoutMultiCellData::q_stretch'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('q_stretch', value, int)
    #  writes the data member int QGridLayoutMultiCellData::q_stretch
    self.uglySide.call(
        'ritual_set_24QGridLayoutMultiCellData9q_stretch', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGridLayoutMultiCellData:
    """
    Gives a new QGridLayoutMultiCellData made by Qt's copy constructor: a C++
    QGridLayoutMultiCellData of its own, which Python owns, holding what this
    one holds.
    """
    return QGridLayoutMultiCellData(self)

  def __deepcopy__(self, memo: dict) -> QGridLayoutMultiCellData:
    """As '__copy__': C++ copies a QGridLayoutMultiCellData whole."""
    return QGridLayoutMultiCellData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGridLayoutMultiCellData::QGridLayoutMultiCellData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutmulticelldata.html
    """
    #  QGridLayoutMultiCellData::QGridLayoutMultiCellData()
    self._noteCreation(QGridLayoutMultiCellData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QGridLayoutMultiCellDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGridLayoutMultiCellData) -> None:
    """
    Notes what was given, for Qt's
    'QGridLayoutMultiCellData::QGridLayoutMultiCellData(const
    QGridLayoutMultiCellData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutmulticelldata.html

    Parameters
    ----------

    other : QGridLayoutMultiCellData
      Passed on as a value: Qt reads the C++ QGridLayoutMultiCellData, which
      stays Python's own.
    """
    #  QGridLayoutMultiCellData::QGridLayoutMultiCellData(const
    #      QGridLayoutMultiCellData &other)
    self._noteCreation(QGridLayoutMultiCellData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QGridLayoutMultiCellDataC1ERKS_',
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
