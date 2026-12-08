"""
QLowEnergyServicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/qlowenergyserviceprivate_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QLowEnergyServicePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QLowEnergyCharacteristic, QLowEnergyService

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObject
  from . import QLowEnergyDescriptor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QLowEnergyDescriptor = WAIT['QLowEnergyDescriptor']


class QLowEnergyServicePrivate(QObject):
  """
  The cute side of Qt's QLowEnergyServicePrivate: a plain Python object
  standing in front of one C++ QLowEnergyServicePrivate.

  It is built on the cute 'QObject', as Qt's QLowEnergyServicePrivate is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QLowEnergyServicePrivate that has a ritual and that
  Python can call so far, 8 names in all: 'metaObject', 'stateChanged',
  'errorOccurred', 'characteristicChanged', 'characteristicRead',
  'characteristicWritten', 'descriptorRead', 'descriptorWritten'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QLowEnergyServicePrivate that Python can
  read are attributes, 9 in all: 'startHandle', 'endHandle', 'uuid',
  'includedServices', 'type', 'state', 'lastError', 'mode', 'controller'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QLowEnergyServicePrivate::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QLowEnergyServicePrivate::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QLowEnergyServicePrivate::~QLowEnergyServicePrivate()': the
    destructor: Python never removes a C++ QLowEnergyServicePrivate.
  - Qt's 'writes the data member QPointer<QLowEnergyControllerPrivate>
    QLowEnergyServicePrivate::controller': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  7 of the 18 functions Qt declares: 5 leans on 'QLowEnergyServicePrivate; 2
  not a gap.

  What to expect
  --------------

  - The C++ QLowEnergyServicePrivate is created at the first use, not by
    'QLowEnergyServicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLowEnergyServicePrivate.
  - Qt tells when it has removed the C++ QLowEnergyServicePrivate. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QLowEnergyServicePrivate that has no cute function yet,
    '__init__', 'setController', 'setError', 'setState', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QLowEnergyServicePrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class GattAttributeTypes(CuteNum):
    """
    The enum 'QLowEnergyServicePrivate::GattAttributeTypes' of Qt, with the 4
    names Qt gives in it.
    """

    PrimaryService = Kee[int](10240)
    SecondaryService = Kee[int](10241)
    IncludeAttribute = Kee[int](10242)
    Characteristic = Kee[int](10243)

  #  The classes Qt writes inside QLowEnergyServicePrivate, each a class in
  #  here as in C++.

  class CharData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLowEnergyServicePrivate::CharData: a plain Python
    object standing in front of one C++ QLowEnergyServicePrivate::CharData.

    C++ hands a QLowEnergyServicePrivate::CharData around as a copy, so every
    C++ QLowEnergyServicePrivate::CharData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QLowEnergyServicePrivate::CharData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QLowEnergyServicePrivate::CharData that Python can read are attributes, 4
    in all: 'valueHandle', 'uuid', 'properties', 'value'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLowEnergyServicePrivate::CharData::~CharData()': the destructor:
      Python removes its C++ QLowEnergyServicePrivate::CharData by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QLowEnergyServicePrivate::CharData is created at the first use,
      not by 'QLowEnergyServicePrivate::CharData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLowEnergyServicePrivate::CharData back gives a
      copy the ritual made for Python, in a new cute
      QLowEnergyServicePrivate::CharData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLowEnergyServicePrivate::CharData'

    #  Qt's '~QLowEnergyServicePrivate::CharData()'. Naming it makes this a
    #  value class: Python owns every C++ QLowEnergyServicePrivate::CharData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN24QLowEnergyServicePrivate8CharDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLowEnergyServicePrivate::CharData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    valueHandle = Field()
    uuid = Field()
    properties = Field()
    value = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @valueHandle.GET
    def _getValueHandle(self) -> int:
      """
      Reads Qt's data member 'QLowEnergyHandle
      QLowEnergyServicePrivate::CharData::valueHandle'.
      """
      #  reads the data member QLowEnergyHandle
      #      QLowEnergyServicePrivate::CharData::valueHandle
      return self.uglySide.call(
          'ritual_get_24QLowEnergyServicePrivate8CharData11valueHandle',
      )

    @uuid.GET
    def _getUuid(self) -> QBluetoothUuid:
      """
      Reads Qt's data member 'QBluetoothUuid
      QLowEnergyServicePrivate::CharData::uuid' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QLowEnergyServicePrivate::CharData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QBluetoothUuid
      #      QLowEnergyServicePrivate::CharData::uuid
      address = self.uglySide.call(
          'ritual_get_24QLowEnergyServicePrivate8CharData4uuid',
      )
      from . import QBluetoothUuid
      return QBluetoothUuid._cuteInside(address, self)

    @properties.GET
    def _getProperties(self) -> QLowEnergyCharacteristic.PropertyTypes:
      """
      Reads Qt's data member 'QLowEnergyCharacteristic::PropertyTypes
      QLowEnergyServicePrivate::CharData::properties'.
      """
      #  reads the data member QLowEnergyCharacteristic::PropertyTypes
      #      QLowEnergyServicePrivate::CharData::properties
      return QLowEnergyCharacteristic.PropertyTypes(self.uglySide.call(
          'ritual_get_24QLowEnergyServicePrivate8CharData10properties',
      ))

    @value.GET
    def _getValue(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QLowEnergyServicePrivate::CharData::value' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QLowEnergyServicePrivate::CharData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QLowEnergyServicePrivate::CharData::value
      address = self.uglySide.call(
          'ritual_get_24QLowEnergyServicePrivate8CharData5value',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @valueHandle.SET
    def _setValueHandle(self, value: int) -> None:
      """
      Writes Qt's data member 'QLowEnergyHandle
      QLowEnergyServicePrivate::CharData::valueHandle'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('valueHandle', value, int)
      #  writes the data member QLowEnergyHandle
      #      QLowEnergyServicePrivate::CharData::valueHandle
      self.uglySide.call(
          'ritual_set_24QLowEnergyServicePrivate8CharData11valueHandle',
          value,
      )

    @uuid.SET
    def _setUuid(self, value: QBluetoothUuid) -> None:
      """
      Writes Qt's data member 'QBluetoothUuid
      QLowEnergyServicePrivate::CharData::uuid'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QBluetoothUuid
      if not isinstance(value, QBluetoothUuid):
        raise TypeException('uuid', value, QBluetoothUuid)
      #  writes the data member QBluetoothUuid
      #      QLowEnergyServicePrivate::CharData::uuid
      self.uglySide.call(
          'ritual_set_24QLowEnergyServicePrivate8CharData4uuid',
          self._valueOf(value),
      )

    @properties.SET
    def _setProperties(
        self,
        value: QLowEnergyCharacteristic.PropertyTypes,
    ) -> None:
      """
      Writes Qt's data member 'QLowEnergyCharacteristic::PropertyTypes
      QLowEnergyServicePrivate::CharData::properties'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QLowEnergyCharacteristic.PropertyTypes):
        raise TypeException(
            'properties', value, QLowEnergyCharacteristic.PropertyTypes)
      #  writes the data member QLowEnergyCharacteristic::PropertyTypes
      #      QLowEnergyServicePrivate::CharData::properties
      self.uglySide.call(
          'ritual_set_24QLowEnergyServicePrivate8CharData10properties',
          value.value,
      )

    @value.SET
    def _setValue(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QLowEnergyServicePrivate::CharData::value'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('value', value, QByteArray)
      #  writes the data member QByteArray
      #      QLowEnergyServicePrivate::CharData::value
      self.uglySide.call(
          'ritual_set_24QLowEnergyServicePrivate8CharData5value',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CharData:
      """
      Gives a new QLowEnergyServicePrivate::CharData made by Qt's copy
      constructor: a C++ QLowEnergyServicePrivate::CharData of its own, which
      Python owns, holding what this one holds.
      """
      return QLowEnergyServicePrivate.CharData(self)

    def __deepcopy__(self, memo: dict) -> CharData:
      """As '__copy__': C++ copies a QLowEnergyServicePrivate::CharData whole."""
      return QLowEnergyServicePrivate.CharData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLowEnergyServicePrivate::CharData::CharData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlowenergyserviceprivate-chardata.html#CharData
      """
      #  QLowEnergyServicePrivate::CharData::CharData()
      self._noteCreation(
          QLowEnergyServicePrivate.CharData, lambda: Rituals.callFrom(
              'QtBluetooth',
              'ritual_ZN24QLowEnergyServicePrivate8CharDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QLowEnergyServicePrivate.CharData) -> None:
      """
      Notes what was given, for Qt's
      'QLowEnergyServicePrivate::CharData::CharData(const
      QLowEnergyServicePrivate::CharData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlowenergyserviceprivate-chardata.html#CharData

      Parameters
      ----------

      other : QLowEnergyServicePrivate.CharData
        Passed on as a value: Qt reads the C++
        QLowEnergyServicePrivate::CharData, which stays Python's own.
      """
      #  QLowEnergyServicePrivate::CharData::CharData(const
      #      QLowEnergyServicePrivate::CharData &other)
      self._noteCreation(
          QLowEnergyServicePrivate.CharData, lambda: Rituals.callFrom(
              'QtBluetooth',
              'ritual_ZN24QLowEnergyServicePrivate8CharDataC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class DescData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLowEnergyServicePrivate::DescData: a plain Python
    object standing in front of one C++ QLowEnergyServicePrivate::DescData.

    C++ hands a QLowEnergyServicePrivate::DescData around as a copy, so every
    C++ QLowEnergyServicePrivate::DescData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QLowEnergyServicePrivate::DescData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QLowEnergyServicePrivate::DescData that Python can read are attributes, 2
    in all: 'value', 'uuid'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLowEnergyServicePrivate::DescData::~DescData()': the destructor:
      Python removes its C++ QLowEnergyServicePrivate::DescData by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QLowEnergyServicePrivate::DescData is created at the first use,
      not by 'QLowEnergyServicePrivate::DescData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLowEnergyServicePrivate::DescData back gives a
      copy the ritual made for Python, in a new cute
      QLowEnergyServicePrivate::DescData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLowEnergyServicePrivate::DescData'

    #  Qt's '~QLowEnergyServicePrivate::DescData()'. Naming it makes this a
    #  value class: Python owns every C++ QLowEnergyServicePrivate::DescData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN24QLowEnergyServicePrivate8DescDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLowEnergyServicePrivate::DescData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    value = Field()
    uuid = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.GET
    def _getValue(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QLowEnergyServicePrivate::DescData::value' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QLowEnergyServicePrivate::DescData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QByteArray
      #      QLowEnergyServicePrivate::DescData::value
      address = self.uglySide.call(
          'ritual_get_24QLowEnergyServicePrivate8DescData5value',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @uuid.GET
    def _getUuid(self) -> QBluetoothUuid:
      """
      Reads Qt's data member 'QBluetoothUuid
      QLowEnergyServicePrivate::DescData::uuid' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QLowEnergyServicePrivate::DescData. It keeps this object alive while it
      is held.
      """
      #  reads the data member QBluetoothUuid
      #      QLowEnergyServicePrivate::DescData::uuid
      address = self.uglySide.call(
          'ritual_get_24QLowEnergyServicePrivate8DescData4uuid',
      )
      from . import QBluetoothUuid
      return QBluetoothUuid._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.SET
    def _setValue(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QLowEnergyServicePrivate::DescData::value'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('value', value, QByteArray)
      #  writes the data member QByteArray
      #      QLowEnergyServicePrivate::DescData::value
      self.uglySide.call(
          'ritual_set_24QLowEnergyServicePrivate8DescData5value',
          self._valueOf(value),
      )

    @uuid.SET
    def _setUuid(self, value: QBluetoothUuid) -> None:
      """
      Writes Qt's data member 'QBluetoothUuid
      QLowEnergyServicePrivate::DescData::uuid'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QBluetoothUuid
      if not isinstance(value, QBluetoothUuid):
        raise TypeException('uuid', value, QBluetoothUuid)
      #  writes the data member QBluetoothUuid
      #      QLowEnergyServicePrivate::DescData::uuid
      self.uglySide.call(
          'ritual_set_24QLowEnergyServicePrivate8DescData4uuid',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DescData:
      """
      Gives a new QLowEnergyServicePrivate::DescData made by Qt's copy
      constructor: a C++ QLowEnergyServicePrivate::DescData of its own, which
      Python owns, holding what this one holds.
      """
      return QLowEnergyServicePrivate.DescData(self)

    def __deepcopy__(self, memo: dict) -> DescData:
      """As '__copy__': C++ copies a QLowEnergyServicePrivate::DescData whole."""
      return QLowEnergyServicePrivate.DescData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLowEnergyServicePrivate::DescData::DescData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlowenergyserviceprivate-descdata.html#DescData
      """
      #  QLowEnergyServicePrivate::DescData::DescData()
      self._noteCreation(
          QLowEnergyServicePrivate.DescData, lambda: Rituals.callFrom(
              'QtBluetooth',
              'ritual_ZN24QLowEnergyServicePrivate8DescDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QLowEnergyServicePrivate.DescData) -> None:
      """
      Notes what was given, for Qt's
      'QLowEnergyServicePrivate::DescData::DescData(const
      QLowEnergyServicePrivate::DescData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlowenergyserviceprivate-descdata.html#DescData

      Parameters
      ----------

      other : QLowEnergyServicePrivate.DescData
        Passed on as a value: Qt reads the C++
        QLowEnergyServicePrivate::DescData, which stays Python's own.
      """
      #  QLowEnergyServicePrivate::DescData::DescData(const
      #      QLowEnergyServicePrivate::DescData &other)
      self._noteCreation(
          QLowEnergyServicePrivate.DescData, lambda: Rituals.callFrom(
              'QtBluetooth',
              'ritual_ZN24QLowEnergyServicePrivate8DescDataC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLowEnergyServicePrivate'
  #  The signals Qt declares in QLowEnergyServicePrivate, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'stateChanged', 'errorOccurred', 'characteristicChanged',
      'characteristicRead', 'characteristicWritten', 'descriptorRead',
      'descriptorWritten',
  )

  #  A C++ QLowEnergyServicePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLowEnergyServicePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLowEnergyServicePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  startHandle = Field()
  endHandle = Field()
  uuid = Field()
  includedServices = Field()
  type = Field()
  state = Field()
  lastError = Field()
  mode = Field()
  controller = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @startHandle.GET
  def _getStartHandle(self) -> int:
    """
    Reads Qt's data member 'QLowEnergyHandle
    QLowEnergyServicePrivate::startHandle'.
    """
    #  reads the data member QLowEnergyHandle
    #      QLowEnergyServicePrivate::startHandle
    return self.uglySide.call(
        'ritual_get_24QLowEnergyServicePrivate11startHandle',
    )

  @endHandle.GET
  def _getEndHandle(self) -> int:
    """
    Reads Qt's data member 'QLowEnergyHandle
    QLowEnergyServicePrivate::endHandle'.
    """
    #  reads the data member QLowEnergyHandle
    #      QLowEnergyServicePrivate::endHandle
    return self.uglySide.call(
        'ritual_get_24QLowEnergyServicePrivate9endHandle',
    )

  @uuid.GET
  def _getUuid(self) -> QBluetoothUuid:
    """
    Reads Qt's data member 'QBluetoothUuid QLowEnergyServicePrivate::uuid' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QLowEnergyServicePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QBluetoothUuid QLowEnergyServicePrivate::uuid
    address = self.uglySide.call(
        'ritual_get_24QLowEnergyServicePrivate4uuid',
    )
    from . import QBluetoothUuid
    return QBluetoothUuid._cuteInside(address, self)

  @includedServices.GET
  def _getIncludedServices(self) -> QList[QBluetoothUuid]:
    """
    Reads Qt's data member 'QList<QBluetoothUuid>
    QLowEnergyServicePrivate::includedServices' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QLowEnergyServicePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QBluetoothUuid>
    #      QLowEnergyServicePrivate::includedServices
    address = self.uglySide.call(
        'ritual_get_24QLowEnergyServicePrivate16includedServices',
    )
    from . import QBluetoothUuid
    return QList[QBluetoothUuid]._cuteInside(address, self)

  @type.GET
  def _getType(self) -> QLowEnergyService.ServiceTypes:
    """
    Reads Qt's data member 'QLowEnergyService::ServiceTypes
    QLowEnergyServicePrivate::type'.
    """
    #  reads the data member QLowEnergyService::ServiceTypes
    #      QLowEnergyServicePrivate::type
    return QLowEnergyService.ServiceTypes(self.uglySide.call(
        'ritual_get_24QLowEnergyServicePrivate4type',
    ))

  @state.GET
  def _getState(self) -> QLowEnergyService.ServiceState:
    """
    Reads Qt's data member 'QLowEnergyService::ServiceState
    QLowEnergyServicePrivate::state'.
    """
    #  reads the data member QLowEnergyService::ServiceState
    #      QLowEnergyServicePrivate::state
    return QLowEnergyService.ServiceState(self.uglySide.call(
        'ritual_get_24QLowEnergyServicePrivate5state',
    ))

  @lastError.GET
  def _getLastError(self) -> QLowEnergyService.ServiceError:
    """
    Reads Qt's data member 'QLowEnergyService::ServiceError
    QLowEnergyServicePrivate::lastError'.
    """
    #  reads the data member QLowEnergyService::ServiceError
    #      QLowEnergyServicePrivate::lastError
    return QLowEnergyService.ServiceError(self.uglySide.call(
        'ritual_get_24QLowEnergyServicePrivate9lastError',
    ))

  @mode.GET
  def _getMode(self) -> QLowEnergyService.DiscoveryMode:
    """
    Reads Qt's data member 'QLowEnergyService::DiscoveryMode
    QLowEnergyServicePrivate::mode'.
    """
    #  reads the data member QLowEnergyService::DiscoveryMode
    #      QLowEnergyServicePrivate::mode
    return QLowEnergyService.DiscoveryMode(self.uglySide.call(
        'ritual_get_24QLowEnergyServicePrivate4mode',
    ))

  @controller.GET
  def _getController(self) -> Optional[QLowEnergyControllerPrivate]:
    """
    Reads Qt's data member 'QPointer<QLowEnergyControllerPrivate>
    QLowEnergyServicePrivate::controller'.
    """
    #  reads the data member QPointer<QLowEnergyControllerPrivate>
    #      QLowEnergyServicePrivate::controller
    address = self.uglySide.call(
        'ritual_get_24QLowEnergyServicePrivate10controller',
    )
    from . import QLowEnergyControllerPrivate
    return QLowEnergyControllerPrivate._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QLowEnergyServicePrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyserviceprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QLowEnergyServicePrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QLowEnergyServicePrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @startHandle.SET
  def _setStartHandle(self, value: int) -> None:
    """
    Writes Qt's data member 'QLowEnergyHandle
    QLowEnergyServicePrivate::startHandle'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('startHandle', value, int)
    #  writes the data member QLowEnergyHandle
    #      QLowEnergyServicePrivate::startHandle
    self.uglySide.call(
        'ritual_set_24QLowEnergyServicePrivate11startHandle', value,
    )

  @endHandle.SET
  def _setEndHandle(self, value: int) -> None:
    """
    Writes Qt's data member 'QLowEnergyHandle
    QLowEnergyServicePrivate::endHandle'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('endHandle', value, int)
    #  writes the data member QLowEnergyHandle
    #      QLowEnergyServicePrivate::endHandle
    self.uglySide.call(
        'ritual_set_24QLowEnergyServicePrivate9endHandle', value,
    )

  @uuid.SET
  def _setUuid(self, value: QBluetoothUuid) -> None:
    """
    Writes Qt's data member 'QBluetoothUuid QLowEnergyServicePrivate::uuid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QBluetoothUuid
    if not isinstance(value, QBluetoothUuid):
      raise TypeException('uuid', value, QBluetoothUuid)
    #  writes the data member QBluetoothUuid QLowEnergyServicePrivate::uuid
    self.uglySide.call(
        'ritual_set_24QLowEnergyServicePrivate4uuid', self._valueOf(value),
    )

  @includedServices.SET
  def _setIncludedServices(self, value: QList[QBluetoothUuid]) -> None:
    """
    Writes Qt's data member 'QList<QBluetoothUuid>
    QLowEnergyServicePrivate::includedServices'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QBluetoothUuid
    if isinstance(value, (list, tuple)):
      value = QList[QBluetoothUuid](value)
    if not isinstance(value, QList[QBluetoothUuid]):
      raise TypeException('includedServices', value, QList[QBluetoothUuid])
    #  writes the data member QList<QBluetoothUuid>
    #      QLowEnergyServicePrivate::includedServices
    self.uglySide.call(
        'ritual_set_24QLowEnergyServicePrivate16includedServices',
        self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: QLowEnergyService.ServiceTypes) -> None:
    """
    Writes Qt's data member 'QLowEnergyService::ServiceTypes
    QLowEnergyServicePrivate::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QLowEnergyService.ServiceTypes):
      raise TypeException('type', value, QLowEnergyService.ServiceTypes)
    #  writes the data member QLowEnergyService::ServiceTypes
    #      QLowEnergyServicePrivate::type
    self.uglySide.call(
        'ritual_set_24QLowEnergyServicePrivate4type', value.value,
    )

  @state.SET
  def _setState(self, value: QLowEnergyService.ServiceState) -> None:
    """
    Writes Qt's data member 'QLowEnergyService::ServiceState
    QLowEnergyServicePrivate::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QLowEnergyService.ServiceState):
      raise TypeException('state', value, QLowEnergyService.ServiceState)
    #  writes the data member QLowEnergyService::ServiceState
    #      QLowEnergyServicePrivate::state
    self.uglySide.call(
        'ritual_set_24QLowEnergyServicePrivate5state', value.value,
    )

  @lastError.SET
  def _setLastError(self, value: QLowEnergyService.ServiceError) -> None:
    """
    Writes Qt's data member 'QLowEnergyService::ServiceError
    QLowEnergyServicePrivate::lastError'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QLowEnergyService.ServiceError):
      raise TypeException('lastError', value, QLowEnergyService.ServiceError)
    #  writes the data member QLowEnergyService::ServiceError
    #      QLowEnergyServicePrivate::lastError
    self.uglySide.call(
        'ritual_set_24QLowEnergyServicePrivate9lastError', value.value,
    )

  @mode.SET
  def _setMode(self, value: QLowEnergyService.DiscoveryMode) -> None:
    """
    Writes Qt's data member 'QLowEnergyService::DiscoveryMode
    QLowEnergyServicePrivate::mode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QLowEnergyService.DiscoveryMode):
      raise TypeException('mode', value, QLowEnergyService.DiscoveryMode)
    #  writes the data member QLowEnergyService::DiscoveryMode
    #      QLowEnergyServicePrivate::mode
    self.uglySide.call(
        'ritual_set_24QLowEnergyServicePrivate4mode', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QLowEnergyServicePrivate::QLowEnergyServicePrivate(QObject
    *parent)': leans on
    'QLowEnergyServicePrivate::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyServicePrivate.__init__' has no cute function yet. Qt's "
        "'QLowEnergyServicePrivate::QLowEnergyServicePrivate(QObject "
        "*parent)': leans on "
        "'QLowEnergyServicePrivate::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(QLowEnergyService.ServiceState)
  def stateChanged(self, newState: QLowEnergyService.ServiceState) -> None:
    """
    Calls Qt's 'void
    QLowEnergyServicePrivate::stateChanged(QLowEnergyService::ServiceState
    newState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyserviceprivate.html#stateChanged

    Parameters
    ----------

    newState : QLowEnergyService.ServiceState
      Passed on as its number.
    """
    #  void QLowEnergyServicePrivate::stateChanged(QLowEnergyService::
    #      ServiceState newState)
    self.uglySide.call(
        'ritual_ZN24QLowEnergyServicePrivate12stateChangedEN17QLowEnergySer'
        'vice12ServiceStateE',
        newState.value,
    )

  @overload(QLowEnergyService.ServiceError)
  def errorOccurred(self, error: QLowEnergyService.ServiceError) -> None:
    """
    Calls Qt's 'void
    QLowEnergyServicePrivate::errorOccurred(QLowEnergyService::ServiceError
    error)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyserviceprivate.html#errorOccurred

    Parameters
    ----------

    error : QLowEnergyService.ServiceError
      Passed on as its number.
    """
    #  void QLowEnergyServicePrivate::errorOccurred(QLowEnergyService::
    #      ServiceError error)
    self.uglySide.call(
        'ritual_ZN24QLowEnergyServicePrivate13errorOccurredEN17QLowEnergySe'
        'rvice12ServiceErrorE',
        error.value,
    )

  @overload(QLowEnergyCharacteristic, QByteArray)
  def characteristicChanged(
      self,
      characteristic: QLowEnergyCharacteristic,
      newValue: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QLowEnergyServicePrivate::characteristicChanged(const
    QLowEnergyCharacteristic &characteristic, const QByteArray &newValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyserviceprivate.html

    Parameters
    ----------

    characteristic : QLowEnergyCharacteristic
      Passed on as a value: Qt reads the C++ QLowEnergyCharacteristic, which
      stays Python's own.

    newValue : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QLowEnergyServicePrivate::characteristicChanged(const
    #      QLowEnergyCharacteristic &characteristic, const QByteArray
    #      &newValue)
    self.uglySide.call(
        'ritual_ZN24QLowEnergyServicePrivate21characteristicChangedERK24QLo'
        'wEnergyCharacteristicRK10QByteArray',
        self._valueOf(characteristic), self._valueOf(newValue),
    )

  @overload(QLowEnergyCharacteristic, QByteArray)
  def characteristicRead(
      self,
      info: QLowEnergyCharacteristic,
      value: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QLowEnergyServicePrivate::characteristicRead(const
    QLowEnergyCharacteristic &info, const QByteArray &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyserviceprivate.html#characteristicRead

    Parameters
    ----------

    info : QLowEnergyCharacteristic
      Passed on as a value: Qt reads the C++ QLowEnergyCharacteristic, which
      stays Python's own.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QLowEnergyServicePrivate::characteristicRead(const
    #      QLowEnergyCharacteristic &info, const QByteArray &value)
    self.uglySide.call(
        'ritual_ZN24QLowEnergyServicePrivate18characteristicReadERK24QLowEn'
        'ergyCharacteristicRK10QByteArray',
        self._valueOf(info), self._valueOf(value),
    )

  @overload(QLowEnergyCharacteristic, QByteArray)
  def characteristicWritten(
      self,
      characteristic: QLowEnergyCharacteristic,
      newValue: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QLowEnergyServicePrivate::characteristicWritten(const
    QLowEnergyCharacteristic &characteristic, const QByteArray &newValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyserviceprivate.html

    Parameters
    ----------

    characteristic : QLowEnergyCharacteristic
      Passed on as a value: Qt reads the C++ QLowEnergyCharacteristic, which
      stays Python's own.

    newValue : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QLowEnergyServicePrivate::characteristicWritten(const
    #      QLowEnergyCharacteristic &characteristic, const QByteArray
    #      &newValue)
    self.uglySide.call(
        'ritual_ZN24QLowEnergyServicePrivate21characteristicWrittenERK24QLo'
        'wEnergyCharacteristicRK10QByteArray',
        self._valueOf(characteristic), self._valueOf(newValue),
    )

  @overload(QLowEnergyDescriptor, QByteArray)
  def descriptorRead(
      self,
      info: QLowEnergyDescriptor,
      value: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QLowEnergyServicePrivate::descriptorRead(const
    QLowEnergyDescriptor &info, const QByteArray &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyserviceprivate.html#descriptorRead

    Parameters
    ----------

    info : QLowEnergyDescriptor
      Passed on as a value: Qt reads the C++ QLowEnergyDescriptor, which
      stays Python's own.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QLowEnergyServicePrivate::descriptorRead(const
    #      QLowEnergyDescriptor &info, const QByteArray &value)
    self.uglySide.call(
        'ritual_ZN24QLowEnergyServicePrivate14descriptorReadERK20QLowEnergy'
        'DescriptorRK10QByteArray',
        self._valueOf(info), self._valueOf(value),
    )

  @overload(QLowEnergyDescriptor, QByteArray)
  def descriptorWritten(
      self,
      descriptor: QLowEnergyDescriptor,
      newValue: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QLowEnergyServicePrivate::descriptorWritten(const
    QLowEnergyDescriptor &descriptor, const QByteArray &newValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyserviceprivate.html#descriptorWritten

    Parameters
    ----------

    descriptor : QLowEnergyDescriptor
      Passed on as a value: Qt reads the C++ QLowEnergyDescriptor, which
      stays Python's own.

    newValue : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QLowEnergyServicePrivate::descriptorWritten(const
    #      QLowEnergyDescriptor &descriptor, const QByteArray &newValue)
    self.uglySide.call(
        'ritual_ZN24QLowEnergyServicePrivate17descriptorWrittenERK20QLowEne'
        'rgyDescriptorRK10QByteArray',
        self._valueOf(descriptor), self._valueOf(newValue),
    )

  @staticmethod
  def setController(*__, **_) -> Never:
    """
    Qt's 'void
    QLowEnergyServicePrivate::setController(QLowEnergyControllerPrivate
    *control)': leans on
    'QLowEnergyServicePrivate::stateChanged(QLowEnergyService::
    ServiceState)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyServicePrivate.setController' has no cute function yet. "
        "Qt's 'void "
        "QLowEnergyServicePrivate::setController(QLowEnergyControllerPrivate"
        " *control)': leans on "
        "'QLowEnergyServicePrivate::stateChanged(QLowEnergyService::ServiceS"
        "tate)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def setError(*__, **_) -> Never:
    """
    Qt's 'void
    QLowEnergyServicePrivate::setError(QLowEnergyService::ServiceError
    newError)': leans on
    'QLowEnergyServicePrivate::errorOccurred(QLowEnergyService::
    ServiceError)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyServicePrivate.setError' has no cute function yet. Qt's "
        "'void "
        "QLowEnergyServicePrivate::setError(QLowEnergyService::ServiceError "
        "newError)': leans on "
        "'QLowEnergyServicePrivate::errorOccurred(QLowEnergyService::Service"
        "Error)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def setState(*__, **_) -> Never:
    """
    Qt's 'void
    QLowEnergyServicePrivate::setState(QLowEnergyService::ServiceState
    newState)': leans on
    'QLowEnergyServicePrivate::stateChanged(QLowEnergyService::
    ServiceState)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLowEnergyServicePrivate.setState' has no cute function yet. Qt's "
        "'void "
        "QLowEnergyServicePrivate::setState(QLowEnergyService::ServiceState "
        "newState)': leans on "
        "'QLowEnergyServicePrivate::stateChanged(QLowEnergyService::ServiceS"
        "tate)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
