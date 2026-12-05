"""
QSSGRhiSortData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiSortData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QSSGRhiSortData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiSortData: a plain Python object standing in
  front of one C++ QSSGRhiSortData.

  C++ hands a QSSGRhiSortData around as a copy, so every C++ QSSGRhiSortData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRhiSortData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSSGRhiSortData that Python
  can read are attributes, 2 in all: 'd', 'indexOrOffset'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiSortData::~QSSGRhiSortData()': the destructor: Python
    removes its C++ QSSGRhiSortData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRhiSortData is created at the first use, not by
    'QSSGRhiSortData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiSortData back gives a copy the ritual made for
    Python, in a new cute QSSGRhiSortData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiSortData'

  #  Qt's '~QSSGRhiSortData()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGRhiSortData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QSSGRhiSortDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiSortData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()
  indexOrOffset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> float:
    """
    Reads Qt's data member 'float QSSGRhiSortData::d'.
    """
    #  reads the data member float QSSGRhiSortData::d
    return self.uglySide.call('ritual_get_15QSSGRhiSortData1d')

  @indexOrOffset.GET
  def _getIndexOrOffset(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiSortData::indexOrOffset'.
    """
    #  reads the data member int QSSGRhiSortData::indexOrOffset
    return self.uglySide.call('ritual_get_15QSSGRhiSortData13indexOrOffset')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRhiSortData::d'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('d', value, int, float)
    #  writes the data member float QSSGRhiSortData::d
    self.uglySide.call('ritual_set_15QSSGRhiSortData1d', value)

  @indexOrOffset.SET
  def _setIndexOrOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiSortData::indexOrOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indexOrOffset', value, int)
    #  writes the data member int QSSGRhiSortData::indexOrOffset
    self.uglySide.call('ritual_set_15QSSGRhiSortData13indexOrOffset', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiSortData:
    """
    Gives a new QSSGRhiSortData made by Qt's copy constructor: a C++
    QSSGRhiSortData of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRhiSortData(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiSortData:
    """As '__copy__': C++ copies a QSSGRhiSortData whole."""
    return QSSGRhiSortData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGRhiSortData::QSSGRhiSortData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhisortdata.html#QSSGRhiSortData
    """
    #  QSSGRhiSortData::QSSGRhiSortData()
    self._noteCreation(QSSGRhiSortData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN15QSSGRhiSortDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiSortData) -> None:
    """
    Notes what was given, for Qt's 'QSSGRhiSortData::QSSGRhiSortData(const
    QSSGRhiSortData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhisortdata.html#QSSGRhiSortData

    Parameters
    ----------

    other : QSSGRhiSortData
      Passed on as a value: Qt reads the C++ QSSGRhiSortData, which stays
      Python's own.
    """
    #  QSSGRhiSortData::QSSGRhiSortData(const QSSGRhiSortData &other)
    self._noteCreation(QSSGRhiSortData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN15QSSGRhiSortDataC1ERKS_',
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


#  Qt's 'QList<QSSGRhiSortData>': the list of QSSGRhiSortData, which
#  'QList[QSSGRhiSortData]' gives. It is made here, so that there is one as
#  soon as there can be a QSSGRhiSortData.
QList.createSpecialization(
    QSSGRhiSortData, 'value',
    make='ritual_list_make_QSSGRhiSortData',
    add='ritual_list_add_QSSGRhiSortData',
    size='ritual_list_size_QSSGRhiSortData',
    at='ritual_list_at_QSSGRhiSortData',
    drop='ritual_list_drop_QSSGRhiSortData',
)
