"""
QSerialPortInfoPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialPort/6.12.0/QtSerialPort/private/qserialportinfo_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSerialPortInfoPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QSerialPortInfoPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSerialPortInfoPrivate: a plain Python object
  standing in front of one C++ QSerialPortInfoPrivate.

  C++ hands a QSerialPortInfoPrivate around as a copy, so every C++
  QSerialPortInfoPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSerialPortInfoPrivate yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSerialPortInfoPrivate
  that Python can read are attributes, 9 in all: 'portName', 'device',
  'description', 'manufacturer', 'serialNumber', 'vendorIdentifier',
  'productIdentifier', 'hasVendorIdentifier', 'hasProductIdentifier'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSerialPortInfoPrivate::~QSerialPortInfoPrivate()': the destructor:
    Python removes its C++ QSerialPortInfoPrivate by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QSerialPortInfoPrivate is created at the first use, not by
    'QSerialPortInfoPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSerialPortInfoPrivate back gives a copy the ritual
    made for Python, in a new cute QSerialPortInfoPrivate.
  - Each name of Qt's QSerialPortInfoPrivate that has no cute function yet,
    'portNameFromSystemLocation', 'portNameToSystemLocation', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSerialPortInfoPrivate'

  #  Qt's '~QSerialPortInfoPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QSerialPortInfoPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QSerialPortInfoPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSerialPortInfoPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  portName = Field()
  device = Field()
  description = Field()
  manufacturer = Field()
  serialNumber = Field()
  vendorIdentifier = Field()
  productIdentifier = Field()
  hasVendorIdentifier = Field()
  hasProductIdentifier = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @portName.GET
  def _getPortName(self) -> str:
    """
    Reads Qt's data member 'QString QSerialPortInfoPrivate::portName'.
    """
    #  reads the data member QString QSerialPortInfoPrivate::portName
    return self.uglySide.call('ritual_get_22QSerialPortInfoPrivate8portName')

  @device.GET
  def _getDevice(self) -> str:
    """
    Reads Qt's data member 'QString QSerialPortInfoPrivate::device'.
    """
    #  reads the data member QString QSerialPortInfoPrivate::device
    return self.uglySide.call('ritual_get_22QSerialPortInfoPrivate6device')

  @description.GET
  def _getDescription(self) -> str:
    """
    Reads Qt's data member 'QString QSerialPortInfoPrivate::description'.
    """
    #  reads the data member QString QSerialPortInfoPrivate::description
    return self.uglySide.call(
        'ritual_get_22QSerialPortInfoPrivate11description',
    )

  @manufacturer.GET
  def _getManufacturer(self) -> str:
    """
    Reads Qt's data member 'QString QSerialPortInfoPrivate::manufacturer'.
    """
    #  reads the data member QString QSerialPortInfoPrivate::manufacturer
    return self.uglySide.call(
        'ritual_get_22QSerialPortInfoPrivate12manufacturer',
    )

  @serialNumber.GET
  def _getSerialNumber(self) -> str:
    """
    Reads Qt's data member 'QString QSerialPortInfoPrivate::serialNumber'.
    """
    #  reads the data member QString QSerialPortInfoPrivate::serialNumber
    return self.uglySide.call(
        'ritual_get_22QSerialPortInfoPrivate12serialNumber',
    )

  @vendorIdentifier.GET
  def _getVendorIdentifier(self) -> int:
    """
    Reads Qt's data member 'quint16
    QSerialPortInfoPrivate::vendorIdentifier'.
    """
    #  reads the data member quint16 QSerialPortInfoPrivate::vendorIdentifier
    return self.uglySide.call(
        'ritual_get_22QSerialPortInfoPrivate16vendorIdentifier',
    )

  @productIdentifier.GET
  def _getProductIdentifier(self) -> int:
    """
    Reads Qt's data member 'quint16
    QSerialPortInfoPrivate::productIdentifier'.
    """
    #  reads the data member quint16
    #      QSerialPortInfoPrivate::productIdentifier
    return self.uglySide.call(
        'ritual_get_22QSerialPortInfoPrivate17productIdentifier',
    )

  @hasVendorIdentifier.GET
  def _getHasVendorIdentifier(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSerialPortInfoPrivate::hasVendorIdentifier'.
    """
    #  reads the data member bool QSerialPortInfoPrivate::hasVendorIdentifier
    return self.uglySide.call(
        'ritual_get_22QSerialPortInfoPrivate19hasVendorIdentifier',
    )

  @hasProductIdentifier.GET
  def _getHasProductIdentifier(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSerialPortInfoPrivate::hasProductIdentifier'.
    """
    #  reads the data member bool
    #      QSerialPortInfoPrivate::hasProductIdentifier
    return self.uglySide.call(
        'ritual_get_22QSerialPortInfoPrivate20hasProductIdentifier',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @portName.SET
  def _setPortName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSerialPortInfoPrivate::portName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('portName', value, str)
    #  writes the data member QString QSerialPortInfoPrivate::portName
    self.uglySide.call('ritual_set_22QSerialPortInfoPrivate8portName', value)

  @device.SET
  def _setDevice(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSerialPortInfoPrivate::device'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('device', value, str)
    #  writes the data member QString QSerialPortInfoPrivate::device
    self.uglySide.call('ritual_set_22QSerialPortInfoPrivate6device', value)

  @description.SET
  def _setDescription(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSerialPortInfoPrivate::description'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('description', value, str)
    #  writes the data member QString QSerialPortInfoPrivate::description
    self.uglySide.call(
        'ritual_set_22QSerialPortInfoPrivate11description', value,
    )

  @manufacturer.SET
  def _setManufacturer(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSerialPortInfoPrivate::manufacturer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('manufacturer', value, str)
    #  writes the data member QString QSerialPortInfoPrivate::manufacturer
    self.uglySide.call(
        'ritual_set_22QSerialPortInfoPrivate12manufacturer', value,
    )

  @serialNumber.SET
  def _setSerialNumber(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSerialPortInfoPrivate::serialNumber'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('serialNumber', value, str)
    #  writes the data member QString QSerialPortInfoPrivate::serialNumber
    self.uglySide.call(
        'ritual_set_22QSerialPortInfoPrivate12serialNumber', value,
    )

  @vendorIdentifier.SET
  def _setVendorIdentifier(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QSerialPortInfoPrivate::vendorIdentifier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vendorIdentifier', value, int)
    #  writes the data member quint16
    #      QSerialPortInfoPrivate::vendorIdentifier
    self.uglySide.call(
        'ritual_set_22QSerialPortInfoPrivate16vendorIdentifier', value,
    )

  @productIdentifier.SET
  def _setProductIdentifier(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QSerialPortInfoPrivate::productIdentifier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('productIdentifier', value, int)
    #  writes the data member quint16
    #      QSerialPortInfoPrivate::productIdentifier
    self.uglySide.call(
        'ritual_set_22QSerialPortInfoPrivate17productIdentifier', value,
    )

  @hasVendorIdentifier.SET
  def _setHasVendorIdentifier(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSerialPortInfoPrivate::hasVendorIdentifier'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasVendorIdentifier', value, bool)
    #  writes the data member bool
    #      QSerialPortInfoPrivate::hasVendorIdentifier
    self.uglySide.call(
        'ritual_set_22QSerialPortInfoPrivate19hasVendorIdentifier', value,
    )

  @hasProductIdentifier.SET
  def _setHasProductIdentifier(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSerialPortInfoPrivate::hasProductIdentifier'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasProductIdentifier', value, bool)
    #  writes the data member bool
    #      QSerialPortInfoPrivate::hasProductIdentifier
    self.uglySide.call(
        'ritual_set_22QSerialPortInfoPrivate20hasProductIdentifier', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSerialPortInfoPrivate:
    """
    Gives a new QSerialPortInfoPrivate made by Qt's copy constructor: a C++
    QSerialPortInfoPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QSerialPortInfoPrivate(self)

  def __deepcopy__(self, memo: dict) -> QSerialPortInfoPrivate:
    """As '__copy__': C++ copies a QSerialPortInfoPrivate whole."""
    return QSerialPortInfoPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSerialPortInfoPrivate::QSerialPortInfoPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportinfoprivate.html#QSerialPortInfoPrivate
    """
    #  QSerialPortInfoPrivate::QSerialPortInfoPrivate()
    self._noteCreation(QSerialPortInfoPrivate, lambda: Rituals.callFrom(
        'QtSerialPort', 'ritual_ZN22QSerialPortInfoPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSerialPortInfoPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSerialPortInfoPrivate::QSerialPortInfoPrivate(const
    QSerialPortInfoPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportinfoprivate.html#QSerialPortInfoPrivate

    Parameters
    ----------

    other : QSerialPortInfoPrivate
      Passed on as a value: Qt reads the C++ QSerialPortInfoPrivate, which
      stays Python's own.
    """
    #  QSerialPortInfoPrivate::QSerialPortInfoPrivate(const
    #      QSerialPortInfoPrivate &other)
    self._noteCreation(QSerialPortInfoPrivate, lambda: Rituals.callFrom(
        'QtSerialPort', 'ritual_ZN22QSerialPortInfoPrivateC1ERKS_',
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

  @staticmethod
  def portNameFromSystemLocation(*__, **_) -> Never:
    """
    Qt's 'QString QSerialPortInfoPrivate::portNameFromSystemLocation(const
    QString &source)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortInfoPrivate.portNameFromSystemLocation' has no cute "
        "function yet. Qt's 'QString "
        "QSerialPortInfoPrivate::portNameFromSystemLocation(const QString "
        "&source)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def portNameToSystemLocation(*__, **_) -> Never:
    """
    Qt's 'QString QSerialPortInfoPrivate::portNameToSystemLocation(const
    QString &source)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortInfoPrivate.portNameToSystemLocation' has no cute "
        "function yet. Qt's 'QString "
        "QSerialPortInfoPrivate::portNameToSystemLocation(const QString "
        "&source)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
