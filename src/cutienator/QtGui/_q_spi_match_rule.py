"""
QSpiMatchRule binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSpiMatchRule to be private: it declares the class in a header it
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
from ..QtCore import QList, QMap, QStringList


class QSpiMatchRule(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSpiMatchRule: a plain Python object standing in
  front of one C++ QSpiMatchRule.

  C++ hands a QSpiMatchRule around as a copy, so every C++ QSpiMatchRule
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSpiMatchRule yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSpiMatchRule that Python
  can read are attributes, 9 in all: 'states', 'stateMatchType',
  'attributes', 'attributeMatchType', 'roles', 'roleMatchType', 'interfaces',
  'interfaceMatchType', 'invert'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSpiMatchRule::~QSpiMatchRule()': the destructor: Python removes
    its C++ QSpiMatchRule by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSpiMatchRule is created at the first use, not by
    'QSpiMatchRule(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSpiMatchRule back gives a copy the ritual made for
    Python, in a new cute QSpiMatchRule.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSpiMatchRule'

  #  Qt's '~QSpiMatchRule()'. Naming it makes this a value class: Python owns
  #  every C++ QSpiMatchRule behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QSpiMatchRuleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSpiMatchRule, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  states = Field()
  stateMatchType = Field()
  attributes = Field()
  attributeMatchType = Field()
  roles = Field()
  roleMatchType = Field()
  interfaces = Field()
  interfaceMatchType = Field()
  invert = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @states.GET
  def _getStates(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QSpiUIntList QSpiMatchRule::states' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSpiMatchRule. It keeps this object alive while it is held.
    """
    #  reads the data member QSpiUIntList QSpiMatchRule::states
    address = self.uglySide.call('ritual_get_13QSpiMatchRule6states')
    return QList['quint32']._cuteInside(address, self)

  @stateMatchType.GET
  def _getStateMatchType(self) -> int:
    """
    Reads Qt's data member 'int QSpiMatchRule::stateMatchType'.
    """
    #  reads the data member int QSpiMatchRule::stateMatchType
    return self.uglySide.call('ritual_get_13QSpiMatchRule14stateMatchType')

  @attributes.GET
  def _getAttributes(self) -> QMap[str, str]:
    """
    Reads Qt's data member 'QSpiAttributeSet QSpiMatchRule::attributes' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSpiMatchRule. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSpiAttributeSet QSpiMatchRule::attributes
    address = self.uglySide.call('ritual_get_13QSpiMatchRule10attributes')
    return QMap[str, str]._cuteInside(address, self)

  @attributeMatchType.GET
  def _getAttributeMatchType(self) -> int:
    """
    Reads Qt's data member 'int QSpiMatchRule::attributeMatchType'.
    """
    #  reads the data member int QSpiMatchRule::attributeMatchType
    return self.uglySide.call(
        'ritual_get_13QSpiMatchRule18attributeMatchType',
    )

  @roles.GET
  def _getRoles(self) -> QList[int]:
    """
    Reads Qt's data member 'QSpiIntList QSpiMatchRule::roles' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSpiMatchRule. It keeps this object alive while it is held.
    """
    #  reads the data member QSpiIntList QSpiMatchRule::roles
    address = self.uglySide.call('ritual_get_13QSpiMatchRule5roles')
    return QList[int]._cuteInside(address, self)

  @roleMatchType.GET
  def _getRoleMatchType(self) -> int:
    """
    Reads Qt's data member 'int QSpiMatchRule::roleMatchType'.
    """
    #  reads the data member int QSpiMatchRule::roleMatchType
    return self.uglySide.call('ritual_get_13QSpiMatchRule13roleMatchType')

  @interfaces.GET
  def _getInterfaces(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QSpiMatchRule::interfaces' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSpiMatchRule. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QSpiMatchRule::interfaces
    address = self.uglySide.call('ritual_get_13QSpiMatchRule10interfaces')
    return QStringList._cuteInside(address, self)

  @interfaceMatchType.GET
  def _getInterfaceMatchType(self) -> int:
    """
    Reads Qt's data member 'int QSpiMatchRule::interfaceMatchType'.
    """
    #  reads the data member int QSpiMatchRule::interfaceMatchType
    return self.uglySide.call(
        'ritual_get_13QSpiMatchRule18interfaceMatchType',
    )

  @invert.GET
  def _getInvert(self) -> bool:
    """
    Reads Qt's data member 'bool QSpiMatchRule::invert'.
    """
    #  reads the data member bool QSpiMatchRule::invert
    return self.uglySide.call('ritual_get_13QSpiMatchRule6invert')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @states.SET
  def _setStates(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QSpiUIntList QSpiMatchRule::states'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('states', value, QList['quint32'])
    #  writes the data member QSpiUIntList QSpiMatchRule::states
    self.uglySide.call(
        'ritual_set_13QSpiMatchRule6states', self._valueOf(value),
    )

  @stateMatchType.SET
  def _setStateMatchType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpiMatchRule::stateMatchType'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stateMatchType', value, int)
    #  writes the data member int QSpiMatchRule::stateMatchType
    self.uglySide.call('ritual_set_13QSpiMatchRule14stateMatchType', value)

  @attributes.SET
  def _setAttributes(self, value: QMap[str, str]) -> None:
    """
    Writes Qt's data member 'QSpiAttributeSet QSpiMatchRule::attributes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QMap[str, str](value)
    if not isinstance(value, QMap[str, str]):
      raise TypeException('attributes', value, QMap[str, str])
    #  writes the data member QSpiAttributeSet QSpiMatchRule::attributes
    self.uglySide.call(
        'ritual_set_13QSpiMatchRule10attributes', self._valueOf(value),
    )

  @attributeMatchType.SET
  def _setAttributeMatchType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpiMatchRule::attributeMatchType'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('attributeMatchType', value, int)
    #  writes the data member int QSpiMatchRule::attributeMatchType
    self.uglySide.call(
        'ritual_set_13QSpiMatchRule18attributeMatchType', value,
    )

  @roles.SET
  def _setRoles(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QSpiIntList QSpiMatchRule::roles'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('roles', value, QList[int])
    #  writes the data member QSpiIntList QSpiMatchRule::roles
    self.uglySide.call(
        'ritual_set_13QSpiMatchRule5roles', self._valueOf(value),
    )

  @roleMatchType.SET
  def _setRoleMatchType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpiMatchRule::roleMatchType'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('roleMatchType', value, int)
    #  writes the data member int QSpiMatchRule::roleMatchType
    self.uglySide.call('ritual_set_13QSpiMatchRule13roleMatchType', value)

  @interfaces.SET
  def _setInterfaces(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QSpiMatchRule::interfaces'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('interfaces', value, QStringList)
    #  writes the data member QStringList QSpiMatchRule::interfaces
    self.uglySide.call(
        'ritual_set_13QSpiMatchRule10interfaces', self._valueOf(value),
    )

  @interfaceMatchType.SET
  def _setInterfaceMatchType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSpiMatchRule::interfaceMatchType'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('interfaceMatchType', value, int)
    #  writes the data member int QSpiMatchRule::interfaceMatchType
    self.uglySide.call(
        'ritual_set_13QSpiMatchRule18interfaceMatchType', value,
    )

  @invert.SET
  def _setInvert(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSpiMatchRule::invert'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('invert', value, bool)
    #  writes the data member bool QSpiMatchRule::invert
    self.uglySide.call('ritual_set_13QSpiMatchRule6invert', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSpiMatchRule:
    """
    Gives a new QSpiMatchRule made by Qt's copy constructor: a C++
    QSpiMatchRule of its own, which Python owns, holding what this one holds.
    """
    return QSpiMatchRule(self)

  def __deepcopy__(self, memo: dict) -> QSpiMatchRule:
    """As '__copy__': C++ copies a QSpiMatchRule whole."""
    return QSpiMatchRule(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSpiMatchRule::QSpiMatchRule()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qspimatchrule.html#QSpiMatchRule
    """
    #  QSpiMatchRule::QSpiMatchRule()
    self._noteCreation(QSpiMatchRule, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QSpiMatchRuleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSpiMatchRule) -> None:
    """
    Notes what was given, for Qt's 'QSpiMatchRule::QSpiMatchRule(const
    QSpiMatchRule &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qspimatchrule.html#QSpiMatchRule

    Parameters
    ----------

    other : QSpiMatchRule
      Passed on as a value: Qt reads the C++ QSpiMatchRule, which stays
      Python's own.
    """
    #  QSpiMatchRule::QSpiMatchRule(const QSpiMatchRule &other)
    self._noteCreation(QSpiMatchRule, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QSpiMatchRuleC1ERKS_', self._valueOf(other),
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
