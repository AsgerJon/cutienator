"""
QQmlEnumData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlenumdata_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlEnumData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QQmlEnumData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlEnumData: a plain Python object standing in front
  of one C++ QQmlEnumData.

  C++ hands a QQmlEnumData around as a copy, so every C++ QQmlEnumData behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlEnumData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQmlEnumData that Python can
  read are attributes, 2 in all: 'name', 'values'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlEnumData::~QQmlEnumData()': the destructor: Python removes its
    C++ QQmlEnumData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlEnumData is created at the first use, not by
    'QQmlEnumData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlEnumData back gives a copy the ritual made for
    Python, in a new cute QQmlEnumData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlEnumData'

  #  Qt's '~QQmlEnumData()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlEnumData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QQmlEnumDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlEnumData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  name = Field()
  values = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlEnumData::name'.
    """
    #  reads the data member QString QQmlEnumData::name
    return self.uglySide.call('ritual_get_12QQmlEnumData4name')

  @values.GET
  def _getValues(self) -> QList[QQmlEnumValue]:
    """
    Reads Qt's data member 'QList<QQmlEnumValue> QQmlEnumData::values' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlEnumData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QQmlEnumValue> QQmlEnumData::values
    address = self.uglySide.call('ritual_get_12QQmlEnumData6values')
    from . import QQmlEnumValue
    return QList[QQmlEnumValue]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlEnumData::name'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QQmlEnumData::name
    self.uglySide.call('ritual_set_12QQmlEnumData4name', value)

  @values.SET
  def _setValues(self, value: QList[QQmlEnumValue]) -> None:
    """
    Writes Qt's data member 'QList<QQmlEnumValue> QQmlEnumData::values'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlEnumValue
    if isinstance(value, (list, tuple)):
      value = QList[QQmlEnumValue](value)
    if not isinstance(value, QList[QQmlEnumValue]):
      raise TypeException('values', value, QList[QQmlEnumValue])
    #  writes the data member QList<QQmlEnumValue> QQmlEnumData::values
    self.uglySide.call(
        'ritual_set_12QQmlEnumData6values', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlEnumData:
    """
    Gives a new QQmlEnumData made by Qt's copy constructor: a C++
    QQmlEnumData of its own, which Python owns, holding what this one holds.
    """
    return QQmlEnumData(self)

  def __deepcopy__(self, memo: dict) -> QQmlEnumData:
    """As '__copy__': C++ copies a QQmlEnumData whole."""
    return QQmlEnumData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlEnumData::QQmlEnumData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlenumdata.html#QQmlEnumData
    """
    #  QQmlEnumData::QQmlEnumData()
    self._noteCreation(QQmlEnumData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN12QQmlEnumDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlEnumData) -> None:
    """
    Notes what was given, for Qt's 'QQmlEnumData::QQmlEnumData(const
    QQmlEnumData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlenumdata.html#QQmlEnumData

    Parameters
    ----------

    other : QQmlEnumData
      Passed on as a value: Qt reads the C++ QQmlEnumData, which stays
      Python's own.
    """
    #  QQmlEnumData::QQmlEnumData(const QQmlEnumData &other)
    self._noteCreation(QQmlEnumData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN12QQmlEnumDataC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QQmlEnumData>': the list of QQmlEnumData, which
#  'QList[QQmlEnumData]' gives. It is made here, so that there is one as soon
#  as there can be a QQmlEnumData.
QList.createSpecialization(
    QQmlEnumData, 'value',
    make='ritual_list_make_QQmlEnumData',
    add='ritual_list_add_QQmlEnumData',
    size='ritual_list_size_QQmlEnumData',
    at='ritual_list_at_QQmlEnumData',
    drop='ritual_list_drop_QQmlEnumData',
)
