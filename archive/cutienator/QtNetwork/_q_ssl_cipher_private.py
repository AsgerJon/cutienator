"""
QSslCipherPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qsslcipher_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSslCipherPrivate to be private: it declares the class in a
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
from . import QSsl


class QSslCipherPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSslCipherPrivate: a plain Python object standing in
  front of one C++ QSslCipherPrivate.

  C++ hands a QSslCipherPrivate around as a copy, so every C++
  QSslCipherPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSslCipherPrivate yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSslCipherPrivate that
  Python can read are attributes, 10 in all: 'isNull', 'name',
  'supportedBits', 'bits', 'keyExchangeMethod', 'authenticationMethod',
  'encryptionMethod', 'exportable', 'protocolString', 'protocol'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSslCipherPrivate::~QSslCipherPrivate()': the destructor: Python
    removes its C++ QSslCipherPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSslCipherPrivate is created at the first use, not by
    'QSslCipherPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSslCipherPrivate back gives a copy the ritual made
    for Python, in a new cute QSslCipherPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSslCipherPrivate'

  #  Qt's '~QSslCipherPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QSslCipherPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QSslCipherPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSslCipherPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  isNull = Field()
  name = Field()
  supportedBits = Field()
  bits = Field()
  keyExchangeMethod = Field()
  authenticationMethod = Field()
  encryptionMethod = Field()
  exportable = Field()
  protocolString = Field()
  protocol = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isNull.GET
  def _getIsNull(self) -> bool:
    """
    Reads Qt's data member 'bool QSslCipherPrivate::isNull'.
    """
    #  reads the data member bool QSslCipherPrivate::isNull
    return self.uglySide.call('ritual_get_17QSslCipherPrivate6isNull')

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QSslCipherPrivate::name'.
    """
    #  reads the data member QString QSslCipherPrivate::name
    return self.uglySide.call('ritual_get_17QSslCipherPrivate4name')

  @supportedBits.GET
  def _getSupportedBits(self) -> int:
    """
    Reads Qt's data member 'int QSslCipherPrivate::supportedBits'.
    """
    #  reads the data member int QSslCipherPrivate::supportedBits
    return self.uglySide.call(
        'ritual_get_17QSslCipherPrivate13supportedBits',
    )

  @bits.GET
  def _getBits(self) -> int:
    """
    Reads Qt's data member 'int QSslCipherPrivate::bits'.
    """
    #  reads the data member int QSslCipherPrivate::bits
    return self.uglySide.call('ritual_get_17QSslCipherPrivate4bits')

  @keyExchangeMethod.GET
  def _getKeyExchangeMethod(self) -> str:
    """
    Reads Qt's data member 'QString QSslCipherPrivate::keyExchangeMethod'.
    """
    #  reads the data member QString QSslCipherPrivate::keyExchangeMethod
    return self.uglySide.call(
        'ritual_get_17QSslCipherPrivate17keyExchangeMethod',
    )

  @authenticationMethod.GET
  def _getAuthenticationMethod(self) -> str:
    """
    Reads Qt's data member 'QString QSslCipherPrivate::authenticationMethod'.
    """
    #  reads the data member QString QSslCipherPrivate::authenticationMethod
    return self.uglySide.call(
        'ritual_get_17QSslCipherPrivate20authenticationMethod',
    )

  @encryptionMethod.GET
  def _getEncryptionMethod(self) -> str:
    """
    Reads Qt's data member 'QString QSslCipherPrivate::encryptionMethod'.
    """
    #  reads the data member QString QSslCipherPrivate::encryptionMethod
    return self.uglySide.call(
        'ritual_get_17QSslCipherPrivate16encryptionMethod',
    )

  @exportable.GET
  def _getExportable(self) -> bool:
    """
    Reads Qt's data member 'bool QSslCipherPrivate::exportable'.
    """
    #  reads the data member bool QSslCipherPrivate::exportable
    return self.uglySide.call('ritual_get_17QSslCipherPrivate10exportable')

  @protocolString.GET
  def _getProtocolString(self) -> str:
    """
    Reads Qt's data member 'QString QSslCipherPrivate::protocolString'.
    """
    #  reads the data member QString QSslCipherPrivate::protocolString
    return self.uglySide.call(
        'ritual_get_17QSslCipherPrivate14protocolString',
    )

  @protocol.GET
  def _getProtocol(self) -> QSsl.SslProtocol:
    """
    Reads Qt's data member 'QSsl::SslProtocol QSslCipherPrivate::protocol'.
    """
    #  reads the data member QSsl::SslProtocol QSslCipherPrivate::protocol
    return QSsl.SslProtocol(self.uglySide.call(
        'ritual_get_17QSslCipherPrivate8protocol',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isNull.SET
  def _setIsNull(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSslCipherPrivate::isNull'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isNull', value, bool)
    #  writes the data member bool QSslCipherPrivate::isNull
    self.uglySide.call('ritual_set_17QSslCipherPrivate6isNull', value)

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSslCipherPrivate::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QSslCipherPrivate::name
    self.uglySide.call('ritual_set_17QSslCipherPrivate4name', value)

  @supportedBits.SET
  def _setSupportedBits(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSslCipherPrivate::supportedBits'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('supportedBits', value, int)
    #  writes the data member int QSslCipherPrivate::supportedBits
    self.uglySide.call(
        'ritual_set_17QSslCipherPrivate13supportedBits', value,
    )

  @bits.SET
  def _setBits(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSslCipherPrivate::bits'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bits', value, int)
    #  writes the data member int QSslCipherPrivate::bits
    self.uglySide.call('ritual_set_17QSslCipherPrivate4bits', value)

  @keyExchangeMethod.SET
  def _setKeyExchangeMethod(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSslCipherPrivate::keyExchangeMethod'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('keyExchangeMethod', value, str)
    #  writes the data member QString QSslCipherPrivate::keyExchangeMethod
    self.uglySide.call(
        'ritual_set_17QSslCipherPrivate17keyExchangeMethod', value,
    )

  @authenticationMethod.SET
  def _setAuthenticationMethod(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QSslCipherPrivate::authenticationMethod'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('authenticationMethod', value, str)
    #  writes the data member QString QSslCipherPrivate::authenticationMethod
    self.uglySide.call(
        'ritual_set_17QSslCipherPrivate20authenticationMethod', value,
    )

  @encryptionMethod.SET
  def _setEncryptionMethod(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSslCipherPrivate::encryptionMethod'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('encryptionMethod', value, str)
    #  writes the data member QString QSslCipherPrivate::encryptionMethod
    self.uglySide.call(
        'ritual_set_17QSslCipherPrivate16encryptionMethod', value,
    )

  @exportable.SET
  def _setExportable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSslCipherPrivate::exportable'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('exportable', value, bool)
    #  writes the data member bool QSslCipherPrivate::exportable
    self.uglySide.call('ritual_set_17QSslCipherPrivate10exportable', value)

  @protocolString.SET
  def _setProtocolString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSslCipherPrivate::protocolString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('protocolString', value, str)
    #  writes the data member QString QSslCipherPrivate::protocolString
    self.uglySide.call(
        'ritual_set_17QSslCipherPrivate14protocolString', value,
    )

  @protocol.SET
  def _setProtocol(self, value: QSsl.SslProtocol) -> None:
    """
    Writes Qt's data member 'QSsl::SslProtocol QSslCipherPrivate::protocol'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSsl.SslProtocol):
      raise TypeException('protocol', value, QSsl.SslProtocol)
    #  writes the data member QSsl::SslProtocol QSslCipherPrivate::protocol
    self.uglySide.call(
        'ritual_set_17QSslCipherPrivate8protocol', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSslCipherPrivate:
    """
    Gives a new QSslCipherPrivate made by Qt's copy constructor: a C++
    QSslCipherPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QSslCipherPrivate(self)

  def __deepcopy__(self, memo: dict) -> QSslCipherPrivate:
    """As '__copy__': C++ copies a QSslCipherPrivate whole."""
    return QSslCipherPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSslCipherPrivate::QSslCipherPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslcipherprivate.html#QSslCipherPrivate
    """
    #  QSslCipherPrivate::QSslCipherPrivate()
    self._noteCreation(QSslCipherPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslCipherPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSslCipherPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSslCipherPrivate::QSslCipherPrivate(const QSslCipherPrivate &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslcipherprivate.html#QSslCipherPrivate

    Parameters
    ----------

    other : QSslCipherPrivate
      Passed on as a value: Qt reads the C++ QSslCipherPrivate, which stays
      Python's own.
    """
    #  QSslCipherPrivate::QSslCipherPrivate(const QSslCipherPrivate &other)
    self._noteCreation(QSslCipherPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslCipherPrivateC1ERKS_',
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
