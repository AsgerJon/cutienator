"""
QWidgetItemData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qwidgetitemdata_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QWidgetItemData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QWidgetItemData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWidgetItemData: a plain Python object standing in
  front of one C++ QWidgetItemData.

  C++ hands a QWidgetItemData around as a copy, so every C++ QWidgetItemData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QWidgetItemData that has a ritual and that Python
  can call so far, 1 name in all: '__eq__'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QWidgetItemData that Python
  can read are attributes, 2 in all: 'role', 'value'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWidgetItemData::~QWidgetItemData()': the destructor: Python
    removes its C++ QWidgetItemData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QWidgetItemData is created at the first use, not by
    'QWidgetItemData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWidgetItemData back gives a copy the ritual made for
    Python, in a new cute QWidgetItemData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWidgetItemData'

  #  Qt's '~QWidgetItemData()'. Naming it makes this a value class: Python
  #  owns every C++ QWidgetItemData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QWidgetItemDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWidgetItemData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  role = Field()
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @role.GET
  def _getRole(self) -> int:
    """
    Reads Qt's data member 'int QWidgetItemData::role'.
    """
    #  reads the data member int QWidgetItemData::role
    return self.uglySide.call('ritual_get_15QWidgetItemData4role')

  @value.GET
  def _getValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QWidgetItemData::value' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QWidgetItemData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVariant QWidgetItemData::value
    address = self.uglySide.call('ritual_get_15QWidgetItemData5value')
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @role.SET
  def _setRole(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWidgetItemData::role'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('role', value, int)
    #  writes the data member int QWidgetItemData::role
    self.uglySide.call('ritual_set_15QWidgetItemData4role', value)

  @value.SET
  def _setValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QWidgetItemData::value'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('value', value, QVariant)
    #  writes the data member QVariant QWidgetItemData::value
    self.uglySide.call(
        'ritual_set_15QWidgetItemData5value', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWidgetItemData:
    """
    Gives a new QWidgetItemData made by Qt's copy constructor: a C++
    QWidgetItemData of its own, which Python owns, holding what this one
    holds.
    """
    return QWidgetItemData(self)

  def __deepcopy__(self, memo: dict) -> QWidgetItemData:
    """As '__copy__': C++ copies a QWidgetItemData whole."""
    return QWidgetItemData(self)

  @overload(THIS)
  def __eq__(self, other: QWidgetItemData) -> bool:
    """
    Calls Qt's 'bool QWidgetItemData::operator==(const QWidgetItemData
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetitemdata.html#operator==

    Parameters
    ----------

    other : QWidgetItemData
      Passed on as a value: Qt reads the C++ QWidgetItemData, which stays
      Python's own.
    """
    #  bool QWidgetItemData::operator==(const QWidgetItemData &other) const
    return self.uglySide.call(
        'ritual_ZNK15QWidgetItemDataeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QWidgetItemData::QWidgetItemData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetitemdata.html#QWidgetItemData
    """
    #  QWidgetItemData::QWidgetItemData()
    self._noteCreation(QWidgetItemData, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QWidgetItemDataC1Ev',
    ))

  @overload(int, QVariant)
  def __init__(self, r: int, v: QVariant) -> None:
    """
    Notes what was given, for Qt's 'QWidgetItemData::QWidgetItemData(int r,
    const QVariant &v)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetitemdata.html#QWidgetItemData

    Parameters
    ----------

    r : int
      Passed on as it is.

    v : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  QWidgetItemData::QWidgetItemData(int r, const QVariant &v)
    self._noteCreation(QWidgetItemData, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QWidgetItemDataC1EiRK8QVariant',
        r, self._valueOf(v),
    ))

  @overload(THIS)
  def __init__(self, other: QWidgetItemData) -> None:
    """
    Notes what was given, for Qt's 'QWidgetItemData::QWidgetItemData(const
    QWidgetItemData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetitemdata.html#QWidgetItemData

    Parameters
    ----------

    other : QWidgetItemData
      Passed on as a value: Qt reads the C++ QWidgetItemData, which stays
      Python's own.
    """
    #  QWidgetItemData::QWidgetItemData(const QWidgetItemData &other)
    self._noteCreation(QWidgetItemData, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QWidgetItemDataC1ERKS_',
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


#  Qt's 'QList<QWidgetItemData>': the list of QWidgetItemData, which
#  'QList[QWidgetItemData]' gives. It is made here, so that there is one as
#  soon as there can be a QWidgetItemData.
QList.createSpecialization(
    QWidgetItemData, 'value',
    make='ritual_list_make_QWidgetItemData',
    add='ritual_list_add_QWidgetItemData',
    size='ritual_list_size_QWidgetItemData',
    at='ritual_list_at_QWidgetItemData',
    drop='ritual_list_drop_QWidgetItemData',
)


#  Qt's 'QList<QList<QWidgetItemData>>': the list of QList<QWidgetItemData>,
#  which 'QList[QList[QWidgetItemData]]' gives. It is made here, so that
#  there is one as soon as there can be a QList<QWidgetItemData>.
QList.createSpecialization(
    QList[QWidgetItemData], 'list',
    make='ritual_list_make_QList_QWidgetItemData',
    add='ritual_list_add_QList_QWidgetItemData',
    size='ritual_list_size_QList_QWidgetItemData',
    at='ritual_list_at_QList_QWidgetItemData',
    drop='ritual_list_drop_QList_QWidgetItemData',
)
