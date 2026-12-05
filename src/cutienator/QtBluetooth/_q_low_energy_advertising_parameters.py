"""
QLowEnergyAdvertisingParameters binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/qlowenergyadvertisingparameters.h, Qt 6.12.0. Changes made
#  here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QLowEnergyController

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QBluetoothAddress


class QLowEnergyAdvertisingParameters(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLowEnergyAdvertisingParameters: a plain Python
  object standing in front of one C++ QLowEnergyAdvertisingParameters.

  C++ hands a QLowEnergyAdvertisingParameters around as a copy, so every C++
  QLowEnergyAdvertisingParameters behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QLowEnergyAdvertisingParameters that has a ritual
  and that Python can call so far, 12 names in all: '__eq__', '__ne__',
  'setMode', 'mode', 'setWhiteList', 'whiteList', 'filterPolicy',
  'setInterval', 'minimumInterval', 'maximumInterval', 'swap', 'equals'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QLowEnergyAdvertisingParameters::~QLowEnergyAdvertisingParameters()':
    the destructor: Python removes its C++ QLowEnergyAdvertisingParameters by
    it, and has no other use for it.
  - Qt's 'QLowEnergyAdvertisingParameters
    &QLowEnergyAdvertisingParameters::operator=(const
    QLowEnergyAdvertisingParameters &other)': assignment: Python binds a name
    and has no operator for it.

  What to expect
  --------------

  - The C++ QLowEnergyAdvertisingParameters is created at the first use, not
    by 'QLowEnergyAdvertisingParameters(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLowEnergyAdvertisingParameters back gives a copy the
    ritual made for Python, in a new cute QLowEnergyAdvertisingParameters.
  """

  #  The enums Qt writes inside QLowEnergyAdvertisingParameters, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class FilterPolicy(CuteNum):
    """
    The enum 'QLowEnergyAdvertisingParameters::FilterPolicy' of Qt, with the
    4 names Qt gives in it.
    """

    IgnoreWhiteList = Kee[int](0)
    UseWhiteListForScanning = Kee[int](1)
    UseWhiteListForConnecting = Kee[int](2)
    UseWhiteListForScanningAndConnecting = Kee[int](3)

  class Mode(CuteNum):
    """
    The enum 'QLowEnergyAdvertisingParameters::Mode' of Qt, with the 3 names
    Qt gives in it.
    """

    AdvInd = Kee[int](0)
    AdvScanInd = Kee[int](2)
    AdvNonConnInd = Kee[int](3)

  #  The classes Qt writes inside QLowEnergyAdvertisingParameters, each a
  #  class in here as in C++.

  class AddressInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLowEnergyAdvertisingParameters::AddressInfo: a
    plain Python object standing in front of one C++
    QLowEnergyAdvertisingParameters::AddressInfo.

    C++ hands a QLowEnergyAdvertisingParameters::AddressInfo around as a
    copy, so every C++ QLowEnergyAdvertisingParameters::AddressInfo behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QLowEnergyAdvertisingParameters::AddressInfo that
    has a ritual and that Python can call so far, 3 names in all: '__eq__',
    '__ne__', 'equals'. It can be made from Python, in 3 ways; see
    '__init__'. The data members of Qt's
    QLowEnergyAdvertisingParameters::AddressInfo that Python can read are
    attributes, 2 in all: 'address', 'type'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLowEnergyAdvertisingParameters::AddressInfo::~AddressInfo()':
      the destructor: Python removes its C++
      QLowEnergyAdvertisingParameters::AddressInfo by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QLowEnergyAdvertisingParameters::AddressInfo is created at the
      first use, not by 'QLowEnergyAdvertisingParameters::AddressInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLowEnergyAdvertisingParameters::AddressInfo back
      gives a copy the ritual made for Python, in a new cute
      QLowEnergyAdvertisingParameters::AddressInfo.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QBluetoothAddress = WAIT['QBluetoothAddress']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(THIS, THIS)
    def equals(
        a: QLowEnergyAdvertisingParameters.AddressInfo,
        b: QLowEnergyAdvertisingParameters.AddressInfo,
    ) -> bool:
      """
      Calls Qt's 'bool
      QLowEnergyAdvertisingParameters::AddressInfo::equals(const AddressInfo
      &a, const AddressInfo &b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlowenergyadvertisingparameters-addressinfo.html

      Parameters
      ----------

      a : QLowEnergyAdvertisingParameters.AddressInfo
        Passed on as a value: Qt reads the C++
        QLowEnergyAdvertisingParameters::AddressInfo, which stays Python's
        own.

      b : QLowEnergyAdvertisingParameters.AddressInfo
        Passed on as a value: Qt reads the C++
        QLowEnergyAdvertisingParameters::AddressInfo, which stays Python's
        own.
      """
      #  bool QLowEnergyAdvertisingParameters::AddressInfo::equals(const
      #      AddressInfo &a, const AddressInfo &b)
      return Rituals.callFrom(
          'QtBluetooth',
          'ritual_ZN31QLowEnergyAdvertisingParameters11AddressInfo6equalsER'
          'KS0_S2_',
          CuteMixin._valueOf(a), CuteMixin._valueOf(b),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLowEnergyAdvertisingParameters::AddressInfo'

    #  Qt's '~QLowEnergyAdvertisingParameters::AddressInfo()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QLowEnergyAdvertisingParameters::AddressInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN31QLowEnergyAdvertisingParameters11AddressInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLowEnergyAdvertisingParameters::AddressInfo,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    address = Field()
    type = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @address.GET
    def _getAddress(self) -> QBluetoothAddress:
      """
      Reads Qt's data member 'QBluetoothAddress
      QLowEnergyAdvertisingParameters::AddressInfo::address' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QLowEnergyAdvertisingParameters::AddressInfo. It keeps
      this object alive while it is held.
      """
      #  reads the data member QBluetoothAddress
      #      QLowEnergyAdvertisingParameters::AddressInfo::address
      address = self.uglySide.call(
          'ritual_get_31QLowEnergyAdvertisingParameters11AddressInfo7addres'
          's',
      )
      from . import QBluetoothAddress
      return QBluetoothAddress._cuteInside(address, self)

    @type.GET
    def _getType(self) -> QLowEnergyController.RemoteAddressType:
      """
      Reads Qt's data member 'QLowEnergyController::RemoteAddressType
      QLowEnergyAdvertisingParameters::AddressInfo::type'.
      """
      #  reads the data member QLowEnergyController::RemoteAddressType
      #      QLowEnergyAdvertisingParameters::AddressInfo::type
      return QLowEnergyController.RemoteAddressType(self.uglySide.call(
          'ritual_get_31QLowEnergyAdvertisingParameters11AddressInfo4type',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @address.SET
    def _setAddress(self, value: QBluetoothAddress) -> None:
      """
      Writes Qt's data member 'QBluetoothAddress
      QLowEnergyAdvertisingParameters::AddressInfo::address'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QBluetoothAddress
      if not isinstance(value, QBluetoothAddress):
        raise TypeException('address', value, QBluetoothAddress)
      #  writes the data member QBluetoothAddress
      #      QLowEnergyAdvertisingParameters::AddressInfo::address
      self.uglySide.call(
          'ritual_set_31QLowEnergyAdvertisingParameters11AddressInfo7addres'
          's',
          self._valueOf(value),
      )

    @type.SET
    def _setType(
        self,
        value: QLowEnergyController.RemoteAddressType,
    ) -> None:
      """
      Writes Qt's data member 'QLowEnergyController::RemoteAddressType
      QLowEnergyAdvertisingParameters::AddressInfo::type'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QLowEnergyController.RemoteAddressType):
        raise TypeException(
            'type', value, QLowEnergyController.RemoteAddressType)
      #  writes the data member QLowEnergyController::RemoteAddressType
      #      QLowEnergyAdvertisingParameters::AddressInfo::type
      self.uglySide.call(
          'ritual_set_31QLowEnergyAdvertisingParameters11AddressInfo4type',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AddressInfo:
      """
      Gives a new QLowEnergyAdvertisingParameters::AddressInfo made by Qt's
      copy constructor: a C++ QLowEnergyAdvertisingParameters::AddressInfo of
      its own, which Python owns, holding what this one holds.
      """
      return QLowEnergyAdvertisingParameters.AddressInfo(self)

    def __deepcopy__(self, memo: dict) -> AddressInfo:
      """As '__copy__': C++ copies a QLowEnergyAdvertisingParameters::AddressInfo whole."""
      return QLowEnergyAdvertisingParameters.AddressInfo(self)

    @overload(THIS)
    def __eq__(self, b: QLowEnergyAdvertisingParameters.AddressInfo) -> bool:
      """
      Calls Qt's 'bool operator==(const AddressInfo &a, const AddressInfo
      &b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlowenergyadvertisingparameters-addressinfo.html

      Parameters
      ----------

      b : QLowEnergyAdvertisingParameters.AddressInfo
        Passed on as a value: Qt reads the C++
        QLowEnergyAdvertisingParameters::AddressInfo, which stays Python's
        own.
      """
      #  bool operator==(const AddressInfo &a, const AddressInfo &b)
      return Rituals.callFrom(
          'QtBluetooth',
          'ritual_ZeqRKN31QLowEnergyAdvertisingParameters11AddressInfoES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(b),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(self, b: QLowEnergyAdvertisingParameters.AddressInfo) -> bool:
      """
      Calls Qt's 'bool operator!=(const AddressInfo &a, const AddressInfo
      &b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlowenergyadvertisingparameters-addressinfo.html

      Parameters
      ----------

      b : QLowEnergyAdvertisingParameters.AddressInfo
        Passed on as a value: Qt reads the C++
        QLowEnergyAdvertisingParameters::AddressInfo, which stays Python's
        own.
      """
      #  bool operator!=(const AddressInfo &a, const AddressInfo &b)
      return Rituals.callFrom(
          'QtBluetooth',
          'ritual_ZneRKN31QLowEnergyAdvertisingParameters11AddressInfoES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(b),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QBluetoothAddress, QLowEnergyController.RemoteAddressType)
    def __init__(
        self,
        addr: QBluetoothAddress,
        t: QLowEnergyController.RemoteAddressType,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QLowEnergyAdvertisingParameters::AddressInfo::AddressInfo(const
      QBluetoothAddress &addr, QLowEnergyController::RemoteAddressType t)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlowenergyadvertisingparameters-addressinfo.html

      Parameters
      ----------

      addr : QBluetoothAddress
        Passed on as a value: Qt reads the C++ QBluetoothAddress, which stays
        Python's own.

      t : QLowEnergyController.RemoteAddressType
        Passed on as its number.
      """
      #  QLowEnergyAdvertisingParameters::AddressInfo::AddressInfo(const
      #      QBluetoothAddress &addr, QLowEnergyController::RemoteAddressType
      #      t)
      self._noteCreation(
          QLowEnergyAdvertisingParameters.AddressInfo,
          lambda: Rituals.callFrom(
              'QtBluetooth',
              'ritual_ZN31QLowEnergyAdvertisingParameters11AddressInfoC1ERK'
              '17QBluetoothAddressN20QLowEnergyController17RemoteAddressTyp'
              'eE',
              self._valueOf(addr), t.value,
          ))

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLowEnergyAdvertisingParameters::AddressInfo::AddressInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlowenergyadvertisingparameters-addressinfo.html
      """
      #  QLowEnergyAdvertisingParameters::AddressInfo::AddressInfo()
      self._noteCreation(
          QLowEnergyAdvertisingParameters.AddressInfo,
          lambda: Rituals.callFrom(
              'QtBluetooth',
              'ritual_ZN31QLowEnergyAdvertisingParameters11AddressInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QLowEnergyAdvertisingParameters.AddressInfo,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QLowEnergyAdvertisingParameters::AddressInfo::AddressInfo(const
      QLowEnergyAdvertisingParameters::AddressInfo &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlowenergyadvertisingparameters-addressinfo.html

      Parameters
      ----------

      other : QLowEnergyAdvertisingParameters.AddressInfo
        Passed on as a value: Qt reads the C++
        QLowEnergyAdvertisingParameters::AddressInfo, which stays Python's
        own.
      """
      #  QLowEnergyAdvertisingParameters::AddressInfo::AddressInfo(const
      #      QLowEnergyAdvertisingParameters::AddressInfo &other)
      self._noteCreation(
          QLowEnergyAdvertisingParameters.AddressInfo,
          lambda: Rituals.callFrom(
              'QtBluetooth',
              'ritual_ZN31QLowEnergyAdvertisingParameters11AddressInfoC1ERK'
              'S0_',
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

  #  Qt's 'QList<QLowEnergyAdvertisingParameters::AddressInfo>': the list of
  #  QLowEnergyAdvertisingParameters::AddressInfo, which 'QList[AddressInfo]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QLowEnergyAdvertisingParameters::AddressInfo.
  QList.createSpecialization(
      AddressInfo, 'value',
      make='ritual_list_make_QLowEnergyAdvertisingParameters__AddressInfo',
      add='ritual_list_add_QLowEnergyAdvertisingParameters__AddressInfo',
      size='ritual_list_size_QLowEnergyAdvertisingParameters__AddressInfo',
      at='ritual_list_at_QLowEnergyAdvertisingParameters__AddressInfo',
      drop='ritual_list_drop_QLowEnergyAdvertisingParameters__AddressInfo',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(THIS, THIS)
  def equals(
      a: QLowEnergyAdvertisingParameters,
      b: QLowEnergyAdvertisingParameters,
  ) -> bool:
    """
    Calls Qt's 'bool QLowEnergyAdvertisingParameters::equals(const
    QLowEnergyAdvertisingParameters &a, const QLowEnergyAdvertisingParameters
    &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html#equals

    Parameters
    ----------

    a : QLowEnergyAdvertisingParameters
      Passed on as a value: Qt reads the C++ QLowEnergyAdvertisingParameters,
      which stays Python's own.

    b : QLowEnergyAdvertisingParameters
      Passed on as a value: Qt reads the C++ QLowEnergyAdvertisingParameters,
      which stays Python's own.
    """
    #  bool QLowEnergyAdvertisingParameters::equals(const
    #      QLowEnergyAdvertisingParameters &a, const
    #      QLowEnergyAdvertisingParameters &b)
    return Rituals.callFrom(
        'QtBluetooth',
        'ritual_ZN31QLowEnergyAdvertisingParameters6equalsERKS_S1_',
        CuteMixin._valueOf(a), CuteMixin._valueOf(b),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLowEnergyAdvertisingParameters'

  #  Qt's '~QLowEnergyAdvertisingParameters()'. Naming it makes this a value
  #  class: Python owns every C++ QLowEnergyAdvertisingParameters behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QLowEnergyAdvertisingParametersD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def mode(self) -> Mode:
    """
    Calls Qt's 'Mode QLowEnergyAdvertisingParameters::mode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html#mode

    Returns
    -------

    Mode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Mode(number)' gives.
    """
    #  Mode QLowEnergyAdvertisingParameters::mode() const
    return QLowEnergyAdvertisingParameters.Mode(self.uglySide.call(
        'ritual_ZNK31QLowEnergyAdvertisingParameters4modeEv',
    ))

  def whiteList(self) -> QList[AddressInfo]:
    """
    Calls Qt's 'QList<AddressInfo>
    QLowEnergyAdvertisingParameters::whiteList() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html#whiteList

    Returns
    -------

    QList[AddressInfo]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<AddressInfo> QLowEnergyAdvertisingParameters::whiteList() const
    address = self.uglySide.call(
        'ritual_ZNK31QLowEnergyAdvertisingParameters9whiteListEv',
    )
    return QList[QLowEnergyAdvertisingParameters.AddressInfo]._cuteOwning(address)

  def filterPolicy(self) -> FilterPolicy:
    """
    Calls Qt's 'FilterPolicy QLowEnergyAdvertisingParameters::filterPolicy()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html#filterPolicy

    Returns
    -------

    FilterPolicy
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'FilterPolicy(number)'
      gives.
    """
    #  FilterPolicy QLowEnergyAdvertisingParameters::filterPolicy() const
    return QLowEnergyAdvertisingParameters.FilterPolicy(self.uglySide.call(
        'ritual_ZNK31QLowEnergyAdvertisingParameters12filterPolicyEv',
    ))

  def minimumInterval(self) -> int:
    """
    Calls Qt's 'int QLowEnergyAdvertisingParameters::minimumInterval()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html
    """
    #  int QLowEnergyAdvertisingParameters::minimumInterval() const
    return self.uglySide.call(
        'ritual_ZNK31QLowEnergyAdvertisingParameters15minimumIntervalEv',
    )

  def maximumInterval(self) -> int:
    """
    Calls Qt's 'int QLowEnergyAdvertisingParameters::maximumInterval()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html
    """
    #  int QLowEnergyAdvertisingParameters::maximumInterval() const
    return self.uglySide.call(
        'ritual_ZNK31QLowEnergyAdvertisingParameters15maximumIntervalEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Mode)
  def setMode(self, mode: Mode) -> None:
    """
    Calls Qt's 'void QLowEnergyAdvertisingParameters::setMode(Mode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html#setMode

    Parameters
    ----------

    mode : Mode
      Passed on as its number.
    """
    #  void QLowEnergyAdvertisingParameters::setMode(Mode mode)
    self.uglySide.call(
        'ritual_ZN31QLowEnergyAdvertisingParameters7setModeENS_4ModeE',
        mode.value,
    )

  @overload(QList[AddressInfo], FilterPolicy)
  def setWhiteList(
      self,
      whiteList: QList[AddressInfo],
      policy: FilterPolicy,
  ) -> None:
    """
    Calls Qt's 'void QLowEnergyAdvertisingParameters::setWhiteList(const
    QList<AddressInfo> &whiteList, FilterPolicy policy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html#setWhiteList

    Parameters
    ----------

    whiteList : QList[AddressInfo]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    policy : FilterPolicy
      Passed on as its number.
    """
    #  void QLowEnergyAdvertisingParameters::setWhiteList(const
    #      QList<AddressInfo> &whiteList, FilterPolicy policy)
    self.uglySide.call(
        'ritual_ZN31QLowEnergyAdvertisingParameters12setWhiteListERK5QListI'
        'NS_11AddressInfoEENS_12FilterPolicyE',
        self._valueOf(whiteList), policy.value,
    )

  @overload(int, int)
  def setInterval(self, minimum: int, maximum: int) -> None:
    """
    Calls Qt's 'void QLowEnergyAdvertisingParameters::setInterval(quint16
    minimum, quint16 maximum)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html#setInterval

    Parameters
    ----------

    minimum : int
      Passed on as it is.

    maximum : int
      Passed on as it is.
    """
    #  void QLowEnergyAdvertisingParameters::setInterval(quint16 minimum,
    #      quint16 maximum)
    self.uglySide.call(
        'ritual_ZN31QLowEnergyAdvertisingParameters11setIntervalEtt',
        minimum, maximum,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLowEnergyAdvertisingParameters:
    """
    Gives a new QLowEnergyAdvertisingParameters made by Qt's copy
    constructor: a C++ QLowEnergyAdvertisingParameters of its own, which
    Python owns, holding what this one holds.
    """
    return QLowEnergyAdvertisingParameters(self)

  def __deepcopy__(self, memo: dict) -> QLowEnergyAdvertisingParameters:
    """As '__copy__': C++ copies a QLowEnergyAdvertisingParameters whole."""
    return QLowEnergyAdvertisingParameters(self)

  @overload(THIS)
  def __eq__(self, b: QLowEnergyAdvertisingParameters) -> bool:
    """
    Calls Qt's 'bool operator==(const QLowEnergyAdvertisingParameters &a,
    const QLowEnergyAdvertisingParameters &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html#operator==

    Parameters
    ----------

    b : QLowEnergyAdvertisingParameters
      Passed on as a value: Qt reads the C++ QLowEnergyAdvertisingParameters,
      which stays Python's own.
    """
    #  bool operator==(const QLowEnergyAdvertisingParameters &a, const
    #      QLowEnergyAdvertisingParameters &b)
    return Rituals.callFrom(
        'QtBluetooth', 'ritual_ZeqRK31QLowEnergyAdvertisingParametersS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(b),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, b: QLowEnergyAdvertisingParameters) -> bool:
    """
    Calls Qt's 'bool operator!=(const QLowEnergyAdvertisingParameters &a,
    const QLowEnergyAdvertisingParameters &b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html#operator!=

    Parameters
    ----------

    b : QLowEnergyAdvertisingParameters
      Passed on as a value: Qt reads the C++ QLowEnergyAdvertisingParameters,
      which stays Python's own.
    """
    #  bool operator!=(const QLowEnergyAdvertisingParameters &a, const
    #      QLowEnergyAdvertisingParameters &b)
    return Rituals.callFrom(
        'QtBluetooth', 'ritual_ZneRK31QLowEnergyAdvertisingParametersS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(b),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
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
    Notes what was given, for Qt's
    'QLowEnergyAdvertisingParameters::QLowEnergyAdvertisingParameters()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html
    """
    #  QLowEnergyAdvertisingParameters::QLowEnergyAdvertisingParameters()
    self._noteCreation(
        QLowEnergyAdvertisingParameters, lambda: Rituals.callFrom(
            'QtBluetooth', 'ritual_ZN31QLowEnergyAdvertisingParametersC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QLowEnergyAdvertisingParameters) -> None:
    """
    Notes what was given, for Qt's
    'QLowEnergyAdvertisingParameters::QLowEnergyAdvertisingParameters(const
    QLowEnergyAdvertisingParameters &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html

    Parameters
    ----------

    other : QLowEnergyAdvertisingParameters
      Passed on as a value: Qt reads the C++ QLowEnergyAdvertisingParameters,
      which stays Python's own.
    """
    #  QLowEnergyAdvertisingParameters::QLowEnergyAdvertisingParameters(const
    #      QLowEnergyAdvertisingParameters &other)
    self._noteCreation(
        QLowEnergyAdvertisingParameters, lambda: Rituals.callFrom(
            'QtBluetooth',
            'ritual_ZN31QLowEnergyAdvertisingParametersC1ERKS_',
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

  @overload(THIS)
  def swap(self, other: QLowEnergyAdvertisingParameters) -> None:
    """
    Calls Qt's 'void
    QLowEnergyAdvertisingParameters::swap(QLowEnergyAdvertisingParameters
    &other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlowenergyadvertisingparameters.html#swap

    Parameters
    ----------

    other : QLowEnergyAdvertisingParameters
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QLowEnergyAdvertisingParameters::swap(
    #      QLowEnergyAdvertisingParameters &other)
    self.uglySide.call(
        'ritual_ZN31QLowEnergyAdvertisingParameters4swapERS_',
        self._addressOf(other),
    )
