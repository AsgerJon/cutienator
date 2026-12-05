"""
QNetworkInterfacePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkinterface_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNetworkInterfacePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSharedData
from . import QNetworkInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QNetworkAddressEntry
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QNetworkAddressEntry = WAIT['QNetworkAddressEntry']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNetworkInterfacePrivate(QSharedData):
  """
  The cute side of Qt's QNetworkInterfacePrivate: a plain Python object
  standing in front of one C++ QNetworkInterfacePrivate.

  It is built on the cute 'QSharedData', as Qt's QNetworkInterfacePrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QNetworkInterfacePrivate around as a copy, so every C++
  QNetworkInterfacePrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QNetworkInterfacePrivate that has a ritual and that
  Python can call so far, 2 names in all: 'makeHwAddress',
  'calculateDnsEligibility'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QNetworkInterfacePrivate that Python
  can read are attributes, 8 in all: 'index', 'mtu', 'flags', 'type', 'name',
  'friendlyName', 'hardwareAddress', 'addressEntries'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNetworkInterfacePrivate::~QNetworkInterfacePrivate()': the
    destructor: Python removes its C++ QNetworkInterfacePrivate by it, and
    has no other use for it.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QNetworkInterfacePrivate is created at the first use, not by
    'QNetworkInterfacePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNetworkInterfacePrivate back gives a copy the ritual
    made for Python, in a new cute QNetworkInterfacePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def makeHwAddress(len: int) -> Tuple[str, int]:
    """
    Calls Qt's 'QString QNetworkInterfacePrivate::makeHwAddress(int len,
    uchar *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkinterfaceprivate.html#makeHwAddress

    Parameters
    ----------

    len : int
      Passed on as it is.

    Returns
    -------

    Tuple[str, int]
      The text Qt gave back. Then what Qt left in 'data'.
    """
    #  QString QNetworkInterfacePrivate::makeHwAddress(int len, uchar *data)
    data = ctypes.c_ubyte()
    given = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN24QNetworkInterfacePrivate13makeHwAddressEiPh',
        len, ctypes.addressof(data),
    )
    return given, data.value

  @staticmethod
  @overload(QNetworkAddressEntry, bool, bool)
  @overload(NoneType, bool, bool)
  def calculateDnsEligibility(
      entry: Optional[QNetworkAddressEntry],
      isTemporary: bool,
      isDeprecated: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QNetworkInterfacePrivate::calculateDnsEligibility(QNetworkAddressEntry
    *entry, bool isTemporary, bool isDeprecated)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkinterfaceprivate.html

    Parameters
    ----------

    entry : Optional[QNetworkAddressEntry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isTemporary : bool
      Passed on as it is.

    isDeprecated : bool
      Passed on as it is.
    """
    #  void QNetworkInterfacePrivate::calculateDnsEligibility(
    #      QNetworkAddressEntry *entry, bool isTemporary, bool isDeprecated)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN24QNetworkInterfacePrivate23calculateDnsEligibilityEP20QN'
        'etworkAddressEntrybb',
        CuteMixin._addressOf(entry), isTemporary, isDeprecated,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkInterfacePrivate'

  #  Qt's '~QNetworkInterfacePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QNetworkInterfacePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QNetworkInterfacePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkInterfacePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  index = Field()
  mtu = Field()
  flags = Field()
  type = Field()
  name = Field()
  friendlyName = Field()
  hardwareAddress = Field()
  addressEntries = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QNetworkInterfacePrivate::index'.
    """
    #  reads the data member int QNetworkInterfacePrivate::index
    return self.uglySide.call('ritual_get_24QNetworkInterfacePrivate5index')

  @mtu.GET
  def _getMtu(self) -> int:
    """
    Reads Qt's data member 'int QNetworkInterfacePrivate::mtu'.
    """
    #  reads the data member int QNetworkInterfacePrivate::mtu
    return self.uglySide.call('ritual_get_24QNetworkInterfacePrivate3mtu')

  @flags.GET
  def _getFlags(self) -> QNetworkInterface.InterfaceFlags:
    """
    Reads Qt's data member 'QNetworkInterface::InterfaceFlags
    QNetworkInterfacePrivate::flags'.
    """
    #  reads the data member QNetworkInterface::InterfaceFlags
    #      QNetworkInterfacePrivate::flags
    return QNetworkInterface.InterfaceFlags(self.uglySide.call(
        'ritual_get_24QNetworkInterfacePrivate5flags',
    ))

  @type.GET
  def _getType(self) -> QNetworkInterface.InterfaceType:
    """
    Reads Qt's data member 'QNetworkInterface::InterfaceType
    QNetworkInterfacePrivate::type'.
    """
    #  reads the data member QNetworkInterface::InterfaceType
    #      QNetworkInterfacePrivate::type
    return QNetworkInterface.InterfaceType(self.uglySide.call(
        'ritual_get_24QNetworkInterfacePrivate4type',
    ))

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QNetworkInterfacePrivate::name'.
    """
    #  reads the data member QString QNetworkInterfacePrivate::name
    return self.uglySide.call('ritual_get_24QNetworkInterfacePrivate4name')

  @friendlyName.GET
  def _getFriendlyName(self) -> str:
    """
    Reads Qt's data member 'QString QNetworkInterfacePrivate::friendlyName'.
    """
    #  reads the data member QString QNetworkInterfacePrivate::friendlyName
    return self.uglySide.call(
        'ritual_get_24QNetworkInterfacePrivate12friendlyName',
    )

  @hardwareAddress.GET
  def _getHardwareAddress(self) -> str:
    """
    Reads Qt's data member 'QString
    QNetworkInterfacePrivate::hardwareAddress'.
    """
    #  reads the data member QString
    #      QNetworkInterfacePrivate::hardwareAddress
    return self.uglySide.call(
        'ritual_get_24QNetworkInterfacePrivate15hardwareAddress',
    )

  @addressEntries.GET
  def _getAddressEntries(self) -> QList[QNetworkAddressEntry]:
    """
    Reads Qt's data member 'QList<QNetworkAddressEntry>
    QNetworkInterfacePrivate::addressEntries' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QNetworkInterfacePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QNetworkAddressEntry>
    #      QNetworkInterfacePrivate::addressEntries
    address = self.uglySide.call(
        'ritual_get_24QNetworkInterfacePrivate14addressEntries',
    )
    from . import QNetworkAddressEntry
    return QList[QNetworkAddressEntry]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QNetworkInterfacePrivate::index'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QNetworkInterfacePrivate::index
    self.uglySide.call('ritual_set_24QNetworkInterfacePrivate5index', value)

  @mtu.SET
  def _setMtu(self, value: int) -> None:
    """
    Writes Qt's data member 'int QNetworkInterfacePrivate::mtu'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mtu', value, int)
    #  writes the data member int QNetworkInterfacePrivate::mtu
    self.uglySide.call('ritual_set_24QNetworkInterfacePrivate3mtu', value)

  @flags.SET
  def _setFlags(self, value: QNetworkInterface.InterfaceFlags) -> None:
    """
    Writes Qt's data member 'QNetworkInterface::InterfaceFlags
    QNetworkInterfacePrivate::flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkInterface.InterfaceFlags):
      raise TypeException('flags', value, QNetworkInterface.InterfaceFlags)
    #  writes the data member QNetworkInterface::InterfaceFlags
    #      QNetworkInterfacePrivate::flags
    self.uglySide.call(
        'ritual_set_24QNetworkInterfacePrivate5flags', value.value,
    )

  @type.SET
  def _setType(self, value: QNetworkInterface.InterfaceType) -> None:
    """
    Writes Qt's data member 'QNetworkInterface::InterfaceType
    QNetworkInterfacePrivate::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkInterface.InterfaceType):
      raise TypeException('type', value, QNetworkInterface.InterfaceType)
    #  writes the data member QNetworkInterface::InterfaceType
    #      QNetworkInterfacePrivate::type
    self.uglySide.call(
        'ritual_set_24QNetworkInterfacePrivate4type', value.value,
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QNetworkInterfacePrivate::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QNetworkInterfacePrivate::name
    self.uglySide.call('ritual_set_24QNetworkInterfacePrivate4name', value)

  @friendlyName.SET
  def _setFriendlyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QNetworkInterfacePrivate::friendlyName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('friendlyName', value, str)
    #  writes the data member QString QNetworkInterfacePrivate::friendlyName
    self.uglySide.call(
        'ritual_set_24QNetworkInterfacePrivate12friendlyName', value,
    )

  @hardwareAddress.SET
  def _setHardwareAddress(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QNetworkInterfacePrivate::hardwareAddress'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('hardwareAddress', value, str)
    #  writes the data member QString
    #      QNetworkInterfacePrivate::hardwareAddress
    self.uglySide.call(
        'ritual_set_24QNetworkInterfacePrivate15hardwareAddress', value,
    )

  @addressEntries.SET
  def _setAddressEntries(self, value: QList[QNetworkAddressEntry]) -> None:
    """
    Writes Qt's data member 'QList<QNetworkAddressEntry>
    QNetworkInterfacePrivate::addressEntries'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QNetworkAddressEntry
    if isinstance(value, (list, tuple)):
      value = QList[QNetworkAddressEntry](value)
    if not isinstance(value, QList[QNetworkAddressEntry]):
      raise TypeException(
          'addressEntries', value, QList[QNetworkAddressEntry])
    #  writes the data member QList<QNetworkAddressEntry>
    #      QNetworkInterfacePrivate::addressEntries
    self.uglySide.call(
        'ritual_set_24QNetworkInterfacePrivate14addressEntries',
        self._valueOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkInterfacePrivate::QNetworkInterfacePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkinterfaceprivate.html
    """
    #  QNetworkInterfacePrivate::QNetworkInterfacePrivate()
    self._noteCreation(QNetworkInterfacePrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN24QNetworkInterfacePrivateC1Ev',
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


#  Qt's 'QList<QNetworkInterfacePrivate *>': the list of
#  QNetworkInterfacePrivate, which 'QList[QNetworkInterfacePrivate]' gives.
#  It is made here, so that there is one as soon as there can be a
#  QNetworkInterfacePrivate.
QList.createSpecialization(
    QNetworkInterfacePrivate, 'address',
    make='ritual_list_make_QNetworkInterfacePrivate_ptr',
    add='ritual_list_add_QNetworkInterfacePrivate_ptr',
    size='ritual_list_size_QNetworkInterfacePrivate_ptr',
    at='ritual_list_at_QNetworkInterfacePrivate_ptr',
    drop='ritual_list_drop_QNetworkInterfacePrivate_ptr',
)
