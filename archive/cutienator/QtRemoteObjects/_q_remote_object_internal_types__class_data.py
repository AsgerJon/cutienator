"""
QRemoteObjectInternalTypes::ClassData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectInternalTypes::ClassData to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ClassData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRemoteObjectInternalTypes::ClassData: a plain Python
  object standing in front of one C++ QRemoteObjectInternalTypes::ClassData.

  C++ hands a QRemoteObjectInternalTypes::ClassData around as a copy, so
  every C++ QRemoteObjectInternalTypes::ClassData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QRemoteObjectInternalTypes::ClassData yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRemoteObjectInternalTypes::ClassData that Python can read are attributes,
  7 in all: 'type', 'properties', '_signals', '_slots', 'enums', 'isSource',
  'baseMeta'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectInternalTypes::ClassData::~ClassData()': the
    destructor: Python removes its C++ QRemoteObjectInternalTypes::ClassData
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRemoteObjectInternalTypes::ClassData is created at the first
    use, not by 'QRemoteObjectInternalTypes::ClassData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRemoteObjectInternalTypes::ClassData back gives a
    copy the ritual made for Python, in a new cute
    QRemoteObjectInternalTypes::ClassData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectInternalTypes::ClassData'

  #  What C++ makes a QRemoteObjectInternalTypes::ClassData of, unasked,
  #  where a QRemoteObjectInternalTypes::ClassData is taken: the one argument
  #  of each constructor Qt does not declare 'explicit'. A call given one of
  #  these where a QRemoteObjectInternalTypes::ClassData is taken makes one
  #  of it; see 'CuteSpace'.
  __implicit_from__ = ('bool',)

  #  Qt's '~QRemoteObjectInternalTypes::ClassData()'. Naming it makes this a
  #  value class: Python owns every C++ QRemoteObjectInternalTypes::ClassData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QRemoteObjectInternalTypes9ClassDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectInternalTypes::ClassData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  type = Field()
  properties = Field()
  _signals = Field()
  _slots = Field()
  enums = Field()
  isSource = Field()
  baseMeta = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::ClassData::type' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectInternalTypes::ClassData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QByteArray
    #      QRemoteObjectInternalTypes::ClassData::type
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes9ClassData4type',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @properties.GET
  def _getProperties(
      self,
  ) -> QList[QRemoteObjectInternalTypes.ClassProperty]:
    """
    Reads Qt's data member 'QList<QRemoteObjectInternalTypes::ClassProperty>
    QRemoteObjectInternalTypes::ClassData::properties' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QRemoteObjectInternalTypes::ClassData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<ClassProperty>
    #      QRemoteObjectInternalTypes::ClassData::properties
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes9ClassData10properties',
    )
    return QList[QRemoteObjectInternalTypes.ClassProperty]._cuteInside(address, self)

  @_signals.GET
  def _getSignals(self) -> QList[QRemoteObjectInternalTypes.ClassSignal]:
    """
    Reads Qt's data member 'QList<QRemoteObjectInternalTypes::ClassSignal>
    QRemoteObjectInternalTypes::ClassData::_signals' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectInternalTypes::ClassData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<ClassSignal>
    #      QRemoteObjectInternalTypes::ClassData::_signals
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes9ClassData8_signals',
    )
    return QList[QRemoteObjectInternalTypes.ClassSignal]._cuteInside(address, self)

  @_slots.GET
  def _getSlots(self) -> QList[QRemoteObjectInternalTypes.ClassSlot]:
    """
    Reads Qt's data member 'QList<QRemoteObjectInternalTypes::ClassSlot>
    QRemoteObjectInternalTypes::ClassData::_slots' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectInternalTypes::ClassData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<ClassSlot>
    #      QRemoteObjectInternalTypes::ClassData::_slots
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes9ClassData6_slots',
    )
    return QList[QRemoteObjectInternalTypes.ClassSlot]._cuteInside(address, self)

  @enums.GET
  def _getEnums(self) -> QList[QRemoteObjectInternalTypes.EnumData]:
    """
    Reads Qt's data member 'QList<QRemoteObjectInternalTypes::EnumData>
    QRemoteObjectInternalTypes::ClassData::enums' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRemoteObjectInternalTypes::ClassData. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<EnumData>
    #      QRemoteObjectInternalTypes::ClassData::enums
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes9ClassData5enums',
    )
    return QList[QRemoteObjectInternalTypes.EnumData]._cuteInside(address, self)

  @isSource.GET
  def _getIsSource(self) -> bool:
    """
    Reads Qt's data member 'bool
    QRemoteObjectInternalTypes::ClassData::isSource'.
    """
    #  reads the data member bool
    #      QRemoteObjectInternalTypes::ClassData::isSource
    return self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes9ClassData8isSource',
    )

  @baseMeta.GET
  def _getBaseMeta(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QRemoteObjectInternalTypes::ClassData::baseMeta'.
    """
    #  reads the data member const QMetaObject *
    #      QRemoteObjectInternalTypes::ClassData::baseMeta
    address = self.uglySide.call(
        'ritual_get_26QRemoteObjectInternalTypes9ClassData8baseMeta',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QRemoteObjectInternalTypes::ClassData::type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('type', value, QByteArray)
    #  writes the data member QByteArray
    #      QRemoteObjectInternalTypes::ClassData::type
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes9ClassData4type',
        self._valueOf(value),
    )

  @properties.SET
  def _setProperties(
      self,
      value: QList[QRemoteObjectInternalTypes.ClassProperty],
  ) -> None:
    """
    Writes Qt's data member 'QList<QRemoteObjectInternalTypes::ClassProperty>
    QRemoteObjectInternalTypes::ClassData::properties'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QRemoteObjectInternalTypes.ClassProperty](value)
    if not isinstance(value, QList[QRemoteObjectInternalTypes.ClassProperty]):
      raise TypeException(
          'properties', value, QList[QRemoteObjectInternalTypes.ClassProperty])
    #  writes the data member QList<ClassProperty>
    #      QRemoteObjectInternalTypes::ClassData::properties
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes9ClassData10properties',
        self._valueOf(value),
    )

  @_signals.SET
  def _setSignals(
      self,
      value: QList[QRemoteObjectInternalTypes.ClassSignal],
  ) -> None:
    """
    Writes Qt's data member 'QList<QRemoteObjectInternalTypes::ClassSignal>
    QRemoteObjectInternalTypes::ClassData::_signals'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QRemoteObjectInternalTypes.ClassSignal](value)
    if not isinstance(value, QList[QRemoteObjectInternalTypes.ClassSignal]):
      raise TypeException(
          '_signals', value, QList[QRemoteObjectInternalTypes.ClassSignal])
    #  writes the data member QList<ClassSignal>
    #      QRemoteObjectInternalTypes::ClassData::_signals
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes9ClassData8_signals',
        self._valueOf(value),
    )

  @_slots.SET
  def _setSlots(
      self,
      value: QList[QRemoteObjectInternalTypes.ClassSlot],
  ) -> None:
    """
    Writes Qt's data member 'QList<QRemoteObjectInternalTypes::ClassSlot>
    QRemoteObjectInternalTypes::ClassData::_slots'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QRemoteObjectInternalTypes.ClassSlot](value)
    if not isinstance(value, QList[QRemoteObjectInternalTypes.ClassSlot]):
      raise TypeException(
          '_slots', value, QList[QRemoteObjectInternalTypes.ClassSlot])
    #  writes the data member QList<ClassSlot>
    #      QRemoteObjectInternalTypes::ClassData::_slots
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes9ClassData6_slots',
        self._valueOf(value),
    )

  @enums.SET
  def _setEnums(
      self,
      value: QList[QRemoteObjectInternalTypes.EnumData],
  ) -> None:
    """
    Writes Qt's data member 'QList<QRemoteObjectInternalTypes::EnumData>
    QRemoteObjectInternalTypes::ClassData::enums'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QRemoteObjectInternalTypes.EnumData](value)
    if not isinstance(value, QList[QRemoteObjectInternalTypes.EnumData]):
      raise TypeException(
          'enums', value, QList[QRemoteObjectInternalTypes.EnumData])
    #  writes the data member QList<EnumData>
    #      QRemoteObjectInternalTypes::ClassData::enums
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes9ClassData5enums',
        self._valueOf(value),
    )

  @isSource.SET
  def _setIsSource(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QRemoteObjectInternalTypes::ClassData::isSource'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isSource', value, bool)
    #  writes the data member bool
    #      QRemoteObjectInternalTypes::ClassData::isSource
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes9ClassData8isSource', value,
    )

  @baseMeta.SET
  def _setBaseMeta(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QRemoteObjectInternalTypes::ClassData::baseMeta'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('baseMeta', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QRemoteObjectInternalTypes::ClassData::baseMeta
    self.uglySide.call(
        'ritual_set_26QRemoteObjectInternalTypes9ClassData8baseMeta',
        self._addressOf(value, 'QMetaObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ClassData:
    """
    Gives a new QRemoteObjectInternalTypes::ClassData made by Qt's copy
    constructor: a C++ QRemoteObjectInternalTypes::ClassData of its own,
    which Python owns, holding what this one holds.
    """
    return ClassData(self)

  def __deepcopy__(self, memo: dict) -> ClassData:
    """As '__copy__': C++ copies a QRemoteObjectInternalTypes::ClassData whole."""
    return ClassData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(bool)
  def __init__(self, _isSource: bool = False) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::ClassData::ClassData(bool _isSource)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-classdata.html

    Parameters
    ----------

    _isSource : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QRemoteObjectInternalTypes::ClassData::ClassData(bool _isSource)
    self._noteCreation(ClassData, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes9ClassDataC1Eb',
        _isSource,
    ))

  @overload(THIS)
  def __init__(self, other: ClassData) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectInternalTypes::ClassData::ClassData(const
    QRemoteObjectInternalTypes::ClassData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectinternaltypes-classdata.html

    Parameters
    ----------

    other : ClassData
      Passed on as a value: Qt reads the C++
      QRemoteObjectInternalTypes::ClassData, which stays Python's own.
    """
    #  QRemoteObjectInternalTypes::ClassData::ClassData(const
    #      QRemoteObjectInternalTypes::ClassData &other)
    self._noteCreation(ClassData, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN26QRemoteObjectInternalTypes9ClassDataC1ERKS0_',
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
