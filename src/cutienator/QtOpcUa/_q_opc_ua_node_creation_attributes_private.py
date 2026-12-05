"""
QOpcUaNodeCreationAttributesPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/6.12.0/QtOpcUa/private/qopcuanodecreationattributes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QOpcUaNodeCreationAttributesPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from ..QtCore import QList, QSharedData
from . import QOpcUa


class QOpcUaNodeCreationAttributesPrivate(QSharedData):
  """
  The cute side of Qt's QOpcUaNodeCreationAttributesPrivate: a plain Python
  object standing in front of one C++ QOpcUaNodeCreationAttributesPrivate.

  It is built on the cute 'QSharedData', as Qt's
  QOpcUaNodeCreationAttributesPrivate is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QOpcUaNodeCreationAttributesPrivate around as a copy, so every
  C++ QOpcUaNodeCreationAttributesPrivate behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QOpcUaNodeCreationAttributesPrivate that has a
  ritual and that Python can call so far, 2 names in all:
  'setAttributeInMask', 'attributeSet'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's
  QOpcUaNodeCreationAttributesPrivate that Python can read are attributes, 21
  in all: 'mask', 'accessLevel', 'arrayDimensions', 'containsNoLoops',
  'dataTypeId', 'description', 'displayName', 'eventNotifier', 'executable',
  'historizing', 'inverseName', 'isAbstract', 'minimumSamplingInterval',
  'symmetric', 'userAccessLevel', 'userExecutable', 'userWriteMask',
  'valueRank', 'writeMask', 'value', 'valueType'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpcUaNodeCreationAttributesPrivate::
    ~QOpcUaNodeCreationAttributesPrivate()': the destructor: Python removes
    its C++ QOpcUaNodeCreationAttributesPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QOpcUaNodeCreationAttributesPrivate is created at the first use,
    not by 'QOpcUaNodeCreationAttributesPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpcUaNodeCreationAttributesPrivate back gives a copy
    the ritual made for Python, in a new cute
    QOpcUaNodeCreationAttributesPrivate.
  """

  #  The enums Qt writes inside QOpcUaNodeCreationAttributesPrivate, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class BitMask(CuteNum, scoped=True):
    """
    The enum 'QOpcUaNodeCreationAttributesPrivate::BitMask' of Qt, with the
    19 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    AccessLevel = Kee[int](0)
    ArrayDimensions = Kee[int](1)
    ContainsNoLoops = Kee[int](3)
    DataType = Kee[int](4)
    Description = Kee[int](5)
    DisplayName = Kee[int](6)
    EventNotifier = Kee[int](7)
    Executable = Kee[int](8)
    Historizing = Kee[int](9)
    InverseName = Kee[int](10)
    IsAbstract = Kee[int](11)
    MinimumSamplingInterval = Kee[int](12)
    Symmetric = Kee[int](15)
    UserAccessLevel = Kee[int](16)
    UserExecutable = Kee[int](17)
    UserWriteMask = Kee[int](18)
    ValueRank = Kee[int](19)
    WriteMask = Kee[int](20)
    Value = Kee[int](21)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaNodeCreationAttributesPrivate'

  #  Qt's '~QOpcUaNodeCreationAttributesPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QOpcUaNodeCreationAttributesPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN35QOpcUaNodeCreationAttributesPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpcUaNodeCreationAttributesPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  mask = Field()
  accessLevel = Field()
  arrayDimensions = Field()
  containsNoLoops = Field()
  dataTypeId = Field()
  description = Field()
  displayName = Field()
  eventNotifier = Field()
  executable = Field()
  historizing = Field()
  inverseName = Field()
  isAbstract = Field()
  minimumSamplingInterval = Field()
  symmetric = Field()
  userAccessLevel = Field()
  userExecutable = Field()
  userWriteMask = Field()
  valueRank = Field()
  writeMask = Field()
  value = Field()
  valueType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mask.GET
  def _getMask(self) -> int:
    """
    Reads Qt's data member 'quint32
    QOpcUaNodeCreationAttributesPrivate::mask'.
    """
    #  reads the data member quint32
    #      QOpcUaNodeCreationAttributesPrivate::mask
    return self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate4mask',
    )

  @accessLevel.GET
  def _getAccessLevel(self) -> QOpcUa.AccessLevel:
    """
    Reads Qt's data member 'QOpcUa::AccessLevel
    QOpcUaNodeCreationAttributesPrivate::accessLevel'.
    """
    #  reads the data member QOpcUa::AccessLevel
    #      QOpcUaNodeCreationAttributesPrivate::accessLevel
    return QOpcUa.AccessLevel(self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate11accessLevel',
    ))

  @arrayDimensions.GET
  def _getArrayDimensions(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<quint32>
    QOpcUaNodeCreationAttributesPrivate::arrayDimensions' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QOpcUaNodeCreationAttributesPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<quint32>
    #      QOpcUaNodeCreationAttributesPrivate::arrayDimensions
    address = self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate15arrayDimensions',
    )
    return QList['quint32']._cuteInside(address, self)

  @containsNoLoops.GET
  def _getContainsNoLoops(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpcUaNodeCreationAttributesPrivate::containsNoLoops'.
    """
    #  reads the data member bool
    #      QOpcUaNodeCreationAttributesPrivate::containsNoLoops
    return self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate15containsNoLoops',
    )

  @dataTypeId.GET
  def _getDataTypeId(self) -> str:
    """
    Reads Qt's data member 'QString
    QOpcUaNodeCreationAttributesPrivate::dataTypeId'.
    """
    #  reads the data member QString
    #      QOpcUaNodeCreationAttributesPrivate::dataTypeId
    return self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate10dataTypeId',
    )

  @description.GET
  def _getDescription(self) -> QOpcUaLocalizedText:
    """
    Reads Qt's data member 'QOpcUaLocalizedText
    QOpcUaNodeCreationAttributesPrivate::description' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpcUaNodeCreationAttributesPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QOpcUaLocalizedText
    #      QOpcUaNodeCreationAttributesPrivate::description
    address = self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate11description',
    )
    from . import QOpcUaLocalizedText
    return QOpcUaLocalizedText._cuteInside(address, self)

  @displayName.GET
  def _getDisplayName(self) -> QOpcUaLocalizedText:
    """
    Reads Qt's data member 'QOpcUaLocalizedText
    QOpcUaNodeCreationAttributesPrivate::displayName' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpcUaNodeCreationAttributesPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QOpcUaLocalizedText
    #      QOpcUaNodeCreationAttributesPrivate::displayName
    address = self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate11displayName',
    )
    from . import QOpcUaLocalizedText
    return QOpcUaLocalizedText._cuteInside(address, self)

  @eventNotifier.GET
  def _getEventNotifier(self) -> QOpcUa.EventNotifier:
    """
    Reads Qt's data member 'QOpcUa::EventNotifier
    QOpcUaNodeCreationAttributesPrivate::eventNotifier'.
    """
    #  reads the data member QOpcUa::EventNotifier
    #      QOpcUaNodeCreationAttributesPrivate::eventNotifier
    return QOpcUa.EventNotifier(self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate13eventNotifier',
    ))

  @executable.GET
  def _getExecutable(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpcUaNodeCreationAttributesPrivate::executable'.
    """
    #  reads the data member bool
    #      QOpcUaNodeCreationAttributesPrivate::executable
    return self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate10executable',
    )

  @historizing.GET
  def _getHistorizing(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpcUaNodeCreationAttributesPrivate::historizing'.
    """
    #  reads the data member bool
    #      QOpcUaNodeCreationAttributesPrivate::historizing
    return self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate11historizing',
    )

  @inverseName.GET
  def _getInverseName(self) -> QOpcUaLocalizedText:
    """
    Reads Qt's data member 'QOpcUaLocalizedText
    QOpcUaNodeCreationAttributesPrivate::inverseName' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpcUaNodeCreationAttributesPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QOpcUaLocalizedText
    #      QOpcUaNodeCreationAttributesPrivate::inverseName
    address = self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate11inverseName',
    )
    from . import QOpcUaLocalizedText
    return QOpcUaLocalizedText._cuteInside(address, self)

  @isAbstract.GET
  def _getIsAbstract(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpcUaNodeCreationAttributesPrivate::isAbstract'.
    """
    #  reads the data member bool
    #      QOpcUaNodeCreationAttributesPrivate::isAbstract
    return self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate10isAbstract',
    )

  @minimumSamplingInterval.GET
  def _getMinimumSamplingInterval(self) -> float:
    """
    Reads Qt's data member 'double
    QOpcUaNodeCreationAttributesPrivate::minimumSamplingInterval'.
    """
    #  reads the data member double
    #      QOpcUaNodeCreationAttributesPrivate::minimumSamplingInterval
    return self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate23minimumSamplingI'
        'nterval',
    )

  @symmetric.GET
  def _getSymmetric(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpcUaNodeCreationAttributesPrivate::symmetric'.
    """
    #  reads the data member bool
    #      QOpcUaNodeCreationAttributesPrivate::symmetric
    return self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate9symmetric',
    )

  @userAccessLevel.GET
  def _getUserAccessLevel(self) -> QOpcUa.AccessLevel:
    """
    Reads Qt's data member 'QOpcUa::AccessLevel
    QOpcUaNodeCreationAttributesPrivate::userAccessLevel'.
    """
    #  reads the data member QOpcUa::AccessLevel
    #      QOpcUaNodeCreationAttributesPrivate::userAccessLevel
    return QOpcUa.AccessLevel(self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate15userAccessLevel',
    ))

  @userExecutable.GET
  def _getUserExecutable(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpcUaNodeCreationAttributesPrivate::userExecutable'.
    """
    #  reads the data member bool
    #      QOpcUaNodeCreationAttributesPrivate::userExecutable
    return self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate14userExecutable',
    )

  @userWriteMask.GET
  def _getUserWriteMask(self) -> QOpcUa.WriteMask:
    """
    Reads Qt's data member 'QOpcUa::WriteMask
    QOpcUaNodeCreationAttributesPrivate::userWriteMask'.
    """
    #  reads the data member QOpcUa::WriteMask
    #      QOpcUaNodeCreationAttributesPrivate::userWriteMask
    return QOpcUa.WriteMask(self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate13userWriteMask',
    ))

  @valueRank.GET
  def _getValueRank(self) -> int:
    """
    Reads Qt's data member 'qint32
    QOpcUaNodeCreationAttributesPrivate::valueRank'.
    """
    #  reads the data member qint32
    #      QOpcUaNodeCreationAttributesPrivate::valueRank
    return self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate9valueRank',
    )

  @writeMask.GET
  def _getWriteMask(self) -> QOpcUa.WriteMask:
    """
    Reads Qt's data member 'QOpcUa::WriteMask
    QOpcUaNodeCreationAttributesPrivate::writeMask'.
    """
    #  reads the data member QOpcUa::WriteMask
    #      QOpcUaNodeCreationAttributesPrivate::writeMask
    return QOpcUa.WriteMask(self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate9writeMask',
    ))

  @value.GET
  def _getValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    QOpcUaNodeCreationAttributesPrivate::value' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpcUaNodeCreationAttributesPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVariant
    #      QOpcUaNodeCreationAttributesPrivate::value
    address = self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate5value',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @valueType.GET
  def _getValueType(self) -> QOpcUa.Types:
    """
    Reads Qt's data member 'QOpcUa::Types
    QOpcUaNodeCreationAttributesPrivate::valueType'.
    """
    #  reads the data member QOpcUa::Types
    #      QOpcUaNodeCreationAttributesPrivate::valueType
    return QOpcUa.Types(self.uglySide.call(
        'ritual_get_35QOpcUaNodeCreationAttributesPrivate9valueType',
    ))

  @overload(BitMask)
  def attributeSet(self, attribute: BitMask) -> bool:
    """
    Calls Qt's 'bool QOpcUaNodeCreationAttributesPrivate::attributeSet(
    QOpcUaNodeCreationAttributesPrivate::BitMask attribute) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuanodecreationattributesprivate.html

    Parameters
    ----------

    attribute : BitMask
      Passed on as its number.
    """
    #  bool QOpcUaNodeCreationAttributesPrivate::attributeSet(
    #      QOpcUaNodeCreationAttributesPrivate::BitMask attribute) const
    return self.uglySide.call(
        'ritual_ZNK35QOpcUaNodeCreationAttributesPrivate12attributeSetENS_7'
        'BitMaskE',
        attribute.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mask.SET
  def _setMask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QOpcUaNodeCreationAttributesPrivate::mask'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mask', value, int)
    #  writes the data member quint32
    #      QOpcUaNodeCreationAttributesPrivate::mask
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate4mask', value,
    )

  @accessLevel.SET
  def _setAccessLevel(self, value: QOpcUa.AccessLevel) -> None:
    """
    Writes Qt's data member 'QOpcUa::AccessLevel
    QOpcUaNodeCreationAttributesPrivate::accessLevel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUa.AccessLevel):
      raise TypeException('accessLevel', value, QOpcUa.AccessLevel)
    #  writes the data member QOpcUa::AccessLevel
    #      QOpcUaNodeCreationAttributesPrivate::accessLevel
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate11accessLevel',
        value.value,
    )

  @arrayDimensions.SET
  def _setArrayDimensions(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<quint32>
    QOpcUaNodeCreationAttributesPrivate::arrayDimensions'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('arrayDimensions', value, QList['quint32'])
    #  writes the data member QList<quint32>
    #      QOpcUaNodeCreationAttributesPrivate::arrayDimensions
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate15arrayDimensions',
        self._valueOf(value),
    )

  @containsNoLoops.SET
  def _setContainsNoLoops(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpcUaNodeCreationAttributesPrivate::containsNoLoops'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('containsNoLoops', value, bool)
    #  writes the data member bool
    #      QOpcUaNodeCreationAttributesPrivate::containsNoLoops
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate15containsNoLoops',
        value,
    )

  @dataTypeId.SET
  def _setDataTypeId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QOpcUaNodeCreationAttributesPrivate::dataTypeId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('dataTypeId', value, str)
    #  writes the data member QString
    #      QOpcUaNodeCreationAttributesPrivate::dataTypeId
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate10dataTypeId',
        value,
    )

  @description.SET
  def _setDescription(self, value: QOpcUaLocalizedText) -> None:
    """
    Writes Qt's data member 'QOpcUaLocalizedText
    QOpcUaNodeCreationAttributesPrivate::description'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpcUaLocalizedText
    if not isinstance(value, QOpcUaLocalizedText):
      raise TypeException('description', value, QOpcUaLocalizedText)
    #  writes the data member QOpcUaLocalizedText
    #      QOpcUaNodeCreationAttributesPrivate::description
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate11description',
        self._valueOf(value),
    )

  @displayName.SET
  def _setDisplayName(self, value: QOpcUaLocalizedText) -> None:
    """
    Writes Qt's data member 'QOpcUaLocalizedText
    QOpcUaNodeCreationAttributesPrivate::displayName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpcUaLocalizedText
    if not isinstance(value, QOpcUaLocalizedText):
      raise TypeException('displayName', value, QOpcUaLocalizedText)
    #  writes the data member QOpcUaLocalizedText
    #      QOpcUaNodeCreationAttributesPrivate::displayName
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate11displayName',
        self._valueOf(value),
    )

  @eventNotifier.SET
  def _setEventNotifier(self, value: QOpcUa.EventNotifier) -> None:
    """
    Writes Qt's data member 'QOpcUa::EventNotifier
    QOpcUaNodeCreationAttributesPrivate::eventNotifier'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUa.EventNotifier):
      raise TypeException('eventNotifier', value, QOpcUa.EventNotifier)
    #  writes the data member QOpcUa::EventNotifier
    #      QOpcUaNodeCreationAttributesPrivate::eventNotifier
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate13eventNotifier',
        value.value,
    )

  @executable.SET
  def _setExecutable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpcUaNodeCreationAttributesPrivate::executable'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('executable', value, bool)
    #  writes the data member bool
    #      QOpcUaNodeCreationAttributesPrivate::executable
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate10executable',
        value,
    )

  @historizing.SET
  def _setHistorizing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpcUaNodeCreationAttributesPrivate::historizing'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('historizing', value, bool)
    #  writes the data member bool
    #      QOpcUaNodeCreationAttributesPrivate::historizing
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate11historizing',
        value,
    )

  @inverseName.SET
  def _setInverseName(self, value: QOpcUaLocalizedText) -> None:
    """
    Writes Qt's data member 'QOpcUaLocalizedText
    QOpcUaNodeCreationAttributesPrivate::inverseName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpcUaLocalizedText
    if not isinstance(value, QOpcUaLocalizedText):
      raise TypeException('inverseName', value, QOpcUaLocalizedText)
    #  writes the data member QOpcUaLocalizedText
    #      QOpcUaNodeCreationAttributesPrivate::inverseName
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate11inverseName',
        self._valueOf(value),
    )

  @isAbstract.SET
  def _setIsAbstract(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpcUaNodeCreationAttributesPrivate::isAbstract'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isAbstract', value, bool)
    #  writes the data member bool
    #      QOpcUaNodeCreationAttributesPrivate::isAbstract
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate10isAbstract',
        value,
    )

  @minimumSamplingInterval.SET
  def _setMinimumSamplingInterval(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QOpcUaNodeCreationAttributesPrivate::minimumSamplingInterval'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('minimumSamplingInterval', value, int, float)
    #  writes the data member double
    #      QOpcUaNodeCreationAttributesPrivate::minimumSamplingInterval
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate23minimumSamplingI'
        'nterval',
        value,
    )

  @symmetric.SET
  def _setSymmetric(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpcUaNodeCreationAttributesPrivate::symmetric'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('symmetric', value, bool)
    #  writes the data member bool
    #      QOpcUaNodeCreationAttributesPrivate::symmetric
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate9symmetric', value,
    )

  @userAccessLevel.SET
  def _setUserAccessLevel(self, value: QOpcUa.AccessLevel) -> None:
    """
    Writes Qt's data member 'QOpcUa::AccessLevel
    QOpcUaNodeCreationAttributesPrivate::userAccessLevel'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUa.AccessLevel):
      raise TypeException('userAccessLevel', value, QOpcUa.AccessLevel)
    #  writes the data member QOpcUa::AccessLevel
    #      QOpcUaNodeCreationAttributesPrivate::userAccessLevel
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate15userAccessLevel',
        value.value,
    )

  @userExecutable.SET
  def _setUserExecutable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpcUaNodeCreationAttributesPrivate::userExecutable'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('userExecutable', value, bool)
    #  writes the data member bool
    #      QOpcUaNodeCreationAttributesPrivate::userExecutable
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate14userExecutable',
        value,
    )

  @userWriteMask.SET
  def _setUserWriteMask(self, value: QOpcUa.WriteMask) -> None:
    """
    Writes Qt's data member 'QOpcUa::WriteMask
    QOpcUaNodeCreationAttributesPrivate::userWriteMask'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUa.WriteMask):
      raise TypeException('userWriteMask', value, QOpcUa.WriteMask)
    #  writes the data member QOpcUa::WriteMask
    #      QOpcUaNodeCreationAttributesPrivate::userWriteMask
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate13userWriteMask',
        value.value,
    )

  @valueRank.SET
  def _setValueRank(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32
    QOpcUaNodeCreationAttributesPrivate::valueRank'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('valueRank', value, int)
    #  writes the data member qint32
    #      QOpcUaNodeCreationAttributesPrivate::valueRank
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate9valueRank', value,
    )

  @writeMask.SET
  def _setWriteMask(self, value: QOpcUa.WriteMask) -> None:
    """
    Writes Qt's data member 'QOpcUa::WriteMask
    QOpcUaNodeCreationAttributesPrivate::writeMask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUa.WriteMask):
      raise TypeException('writeMask', value, QOpcUa.WriteMask)
    #  writes the data member QOpcUa::WriteMask
    #      QOpcUaNodeCreationAttributesPrivate::writeMask
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate9writeMask',
        value.value,
    )

  @value.SET
  def _setValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QOpcUaNodeCreationAttributesPrivate::value'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('value', value, QVariant)
    #  writes the data member QVariant
    #      QOpcUaNodeCreationAttributesPrivate::value
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate5value',
        self._valueOf(value),
    )

  @valueType.SET
  def _setValueType(self, value: QOpcUa.Types) -> None:
    """
    Writes Qt's data member 'QOpcUa::Types
    QOpcUaNodeCreationAttributesPrivate::valueType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpcUa.Types):
      raise TypeException('valueType', value, QOpcUa.Types)
    #  writes the data member QOpcUa::Types
    #      QOpcUaNodeCreationAttributesPrivate::valueType
    self.uglySide.call(
        'ritual_set_35QOpcUaNodeCreationAttributesPrivate9valueType',
        value.value,
    )

  @overload(BitMask)
  def setAttributeInMask(self, attribute: BitMask) -> None:
    """
    Calls Qt's 'void QOpcUaNodeCreationAttributesPrivate::setAttributeInMask(
    QOpcUaNodeCreationAttributesPrivate::BitMask attribute)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuanodecreationattributesprivate.html

    Parameters
    ----------

    attribute : BitMask
      Passed on as its number.
    """
    #  void QOpcUaNodeCreationAttributesPrivate::setAttributeInMask(
    #      QOpcUaNodeCreationAttributesPrivate::BitMask attribute)
    self.uglySide.call(
        'ritual_ZN35QOpcUaNodeCreationAttributesPrivate18setAttributeInMask'
        'ENS_7BitMaskE',
        attribute.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpcUaNodeCreationAttributesPrivate:
    """
    Gives a new QOpcUaNodeCreationAttributesPrivate made by Qt's copy
    constructor: a C++ QOpcUaNodeCreationAttributesPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QOpcUaNodeCreationAttributesPrivate(self)

  def __deepcopy__(self, memo: dict) -> QOpcUaNodeCreationAttributesPrivate:
    """As '__copy__': C++ copies a QOpcUaNodeCreationAttributesPrivate whole."""
    return QOpcUaNodeCreationAttributesPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QOpcUaNodeCreationAttributesPrivate::
    QOpcUaNodeCreationAttributesPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuanodecreationattributesprivate.html
    """
    #  QOpcUaNodeCreationAttributesPrivate::
    #      QOpcUaNodeCreationAttributesPrivate()
    self._noteCreation(
        QOpcUaNodeCreationAttributesPrivate, lambda: Rituals.callFrom(
            'QtOpcUa', 'ritual_ZN35QOpcUaNodeCreationAttributesPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QOpcUaNodeCreationAttributesPrivate) -> None:
    """
    Notes what was given, for Qt's 'QOpcUaNodeCreationAttributesPrivate::
    QOpcUaNodeCreationAttributesPrivate(const
    QOpcUaNodeCreationAttributesPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuanodecreationattributesprivate.html

    Parameters
    ----------

    other : QOpcUaNodeCreationAttributesPrivate
      Passed on as a value: Qt reads the C++
      QOpcUaNodeCreationAttributesPrivate, which stays Python's own.
    """
    #  QOpcUaNodeCreationAttributesPrivate::
    #      QOpcUaNodeCreationAttributesPrivate(const
    #      QOpcUaNodeCreationAttributesPrivate &other)
    self._noteCreation(
        QOpcUaNodeCreationAttributesPrivate, lambda: Rituals.callFrom(
            'QtOpcUa',
            'ritual_ZN35QOpcUaNodeCreationAttributesPrivateC1ERKS_',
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
