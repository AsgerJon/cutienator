"""
QmltcTypeData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltcobjectcreationhelper_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QmltcTypeData to be private: it declares the class in a header it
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
from . import QQmlType

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QmltcTypeData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QmltcTypeData: a plain Python object standing in
  front of one C++ QmltcTypeData.

  C++ hands a QmltcTypeData around as a copy, so every C++ QmltcTypeData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QmltcTypeData yet. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QmltcTypeData that Python can
  read are attributes, 3 in all: 'regType', 'allocationSize', 'metaObject';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QmltcTypeData::~QmltcTypeData()': the destructor: Python removes
    its C++ QmltcTypeData by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QmltcTypeData is created at the first use, not by
    'QmltcTypeData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QmltcTypeData back gives a copy the ritual made for
    Python, in a new cute QmltcTypeData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmltcTypeData'

  #  Qt's '~QmltcTypeData()'. Naming it makes this a value class: Python owns
  #  every C++ QmltcTypeData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QmltcTypeDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmltcTypeData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  regType = Field()
  allocationSize = Field()
  metaObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @regType.GET
  def _getRegType(self) -> QQmlType.RegistrationType:
    """
    Reads Qt's data member 'QQmlType::RegistrationType
    QmltcTypeData::regType'.
    """
    #  reads the data member QQmlType::RegistrationType
    #      QmltcTypeData::regType
    return QQmlType.RegistrationType(self.uglySide.call(
        'ritual_get_13QmltcTypeData7regType',
    ))

  @allocationSize.GET
  def _getAllocationSize(self) -> int:
    """
    Reads Qt's data member 'int QmltcTypeData::allocationSize'.
    """
    #  reads the data member int QmltcTypeData::allocationSize
    return self.uglySide.call('ritual_get_13QmltcTypeData14allocationSize')

  @metaObject.GET
  def _getMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject * QmltcTypeData::metaObject'.
    """
    #  reads the data member const QMetaObject * QmltcTypeData::metaObject
    address = self.uglySide.call('ritual_get_13QmltcTypeData10metaObject')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @regType.SET
  def _setRegType(self, value: QQmlType.RegistrationType) -> None:
    """
    Writes Qt's data member 'QQmlType::RegistrationType
    QmltcTypeData::regType'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QQmlType.RegistrationType):
      raise TypeException('regType', value, QQmlType.RegistrationType)
    #  writes the data member QQmlType::RegistrationType
    #      QmltcTypeData::regType
    self.uglySide.call('ritual_set_13QmltcTypeData7regType', value.value)

  @allocationSize.SET
  def _setAllocationSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QmltcTypeData::allocationSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('allocationSize', value, int)
    #  writes the data member int QmltcTypeData::allocationSize
    self.uglySide.call('ritual_set_13QmltcTypeData14allocationSize', value)

  @metaObject.SET
  def _setMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject * QmltcTypeData::metaObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('metaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject * QmltcTypeData::metaObject
    self.uglySide.call(
        'ritual_set_13QmltcTypeData10metaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QmltcTypeData:
    """
    Gives a new QmltcTypeData made by Qt's copy constructor: a C++
    QmltcTypeData of its own, which Python owns, holding what this one holds.
    """
    return QmltcTypeData(self)

  def __deepcopy__(self, memo: dict) -> QmltcTypeData:
    """As '__copy__': C++ copies a QmltcTypeData whole."""
    return QmltcTypeData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QmltcTypeData) -> None:
    """
    Notes what was given, for Qt's 'QmltcTypeData::QmltcTypeData(const
    QmltcTypeData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmltctypedata.html#QmltcTypeData

    Parameters
    ----------

    other : QmltcTypeData
      Passed on as a value: Qt reads the C++ QmltcTypeData, which stays
      Python's own.
    """
    #  QmltcTypeData::QmltcTypeData(const QmltcTypeData &other)
    self._noteCreation(QmltcTypeData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QmltcTypeDataC1ERKS_', self._valueOf(other),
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
