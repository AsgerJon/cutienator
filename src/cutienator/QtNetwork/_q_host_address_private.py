"""
QHostAddressPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhostaddress_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QHostAddressPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QSharedData
from . import AddressClassification

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QHostAddress, QIPv6Address
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHostAddress = WAIT['QHostAddress']
  QIPv6Address = WAIT['QIPv6Address']


class QHostAddressPrivate(QSharedData):
  """
  The cute side of Qt's QHostAddressPrivate: a plain Python object standing
  in front of one C++ QHostAddressPrivate.

  It is built on the cute 'QSharedData', as Qt's QHostAddressPrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QHostAddressPrivate around as a copy, so every C++
  QHostAddressPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHostAddressPrivate that has a ritual and that
  Python can call so far, 4 names in all: 'setAddress', 'parse', 'clear',
  'classify'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QHostAddressPrivate that Python can read are attributes, 3
  in all: 'scopeId', 'a', 'protocol'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHostAddressPrivate::~QHostAddressPrivate()': the destructor:
    Python removes its C++ QHostAddressPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QHostAddressPrivate is created at the first use, not by
    'QHostAddressPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHostAddressPrivate back gives a copy the ritual made
    for Python, in a new cute QHostAddressPrivate.
  - Qt's QHostAddressPrivate has static functions beside functions of the
    object at 'classify'. Through an object, as in C++, a call only a static
    function takes is handed to it, through the class.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHostAddressPrivate'

  #  Qt's '~QHostAddressPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QHostAddressPrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QHostAddressPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHostAddressPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  scopeId = Field()
  a = Field()
  protocol = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @scopeId.GET
  def _getScopeId(self) -> str:
    """
    Reads Qt's data member 'QString QHostAddressPrivate::scopeId'.
    """
    #  reads the data member QString QHostAddressPrivate::scopeId
    return self.uglySide.call('ritual_get_19QHostAddressPrivate7scopeId')

  @a.GET
  def _getA(self) -> int:
    """
    Reads Qt's data member 'quint32 QHostAddressPrivate::a'.
    """
    #  reads the data member quint32 QHostAddressPrivate::a
    return self.uglySide.call('ritual_get_19QHostAddressPrivate1a')

  @protocol.GET
  def _getProtocol(self) -> int:
    """
    Reads Qt's data member 'qint8 QHostAddressPrivate::protocol'.
    """
    #  reads the data member qint8 QHostAddressPrivate::protocol
    return self.uglySide.call('ritual_get_19QHostAddressPrivate8protocol')

  @overload()
  def classify(self) -> AddressClassification:
    """
    Calls Qt's 'AddressClassification QHostAddressPrivate::classify() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhostaddressprivate.html#classify

    Returns
    -------

    AddressClassification
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'AddressClassification(number)' gives.
    """
    #  AddressClassification QHostAddressPrivate::classify() const
    return AddressClassification(self.uglySide.call(
        'ritual_ZNK19QHostAddressPrivate8classifyEv',
    ))

  @staticmethod
  @overload(QHostAddress)
  def classify(address: QHostAddress) -> AddressClassification:
    """
    Calls Qt's 'AddressClassification QHostAddressPrivate::classify(const
    QHostAddress &address)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostaddressprivate.html#classify

    Parameters
    ----------

    address : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    Returns
    -------

    AddressClassification
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'AddressClassification(number)' gives.
    """
    #  AddressClassification QHostAddressPrivate::classify(const QHostAddress
    #      &address)
    return AddressClassification(Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN19QHostAddressPrivate8classifyERK12QHostAddress',
        CuteMixin._valueOf(address),
    ))

  @overload(QHostAddress)
  def classify(
      self,
      *args: object,
      **kwargs: object,
  ) -> AddressClassification:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QHostAddressPrivate.classify(...)',
    which calls Qt's 'static AddressClassification
    QHostAddressPrivate::classify(const QHostAddress &address)'.
    """
    return QHostAddressPrivate.classify(*args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @scopeId.SET
  def _setScopeId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QHostAddressPrivate::scopeId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('scopeId', value, str)
    #  writes the data member QString QHostAddressPrivate::scopeId
    self.uglySide.call('ritual_set_19QHostAddressPrivate7scopeId', value)

  @a.SET
  def _setA(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QHostAddressPrivate::a'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('a', value, int)
    #  writes the data member quint32 QHostAddressPrivate::a
    self.uglySide.call('ritual_set_19QHostAddressPrivate1a', value)

  @protocol.SET
  def _setProtocol(self, value: int) -> None:
    """
    Writes Qt's data member 'qint8 QHostAddressPrivate::protocol'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('protocol', value, int)
    #  writes the data member qint8 QHostAddressPrivate::protocol
    self.uglySide.call('ritual_set_19QHostAddressPrivate8protocol', value)

  @overload()
  @overload(int)
  def setAddress(self, a_: int = 0) -> None:
    """
    Calls Qt's 'void QHostAddressPrivate::setAddress(quint32 a_)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhostaddressprivate.html#setAddress

    Parameters
    ----------

    a_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QHostAddressPrivate::setAddress(quint32 a_)
    self.uglySide.call('ritual_ZN19QHostAddressPrivate10setAddressEj', a_)

  @overload(QIPv6Address)
  def setAddress(self, a_: QIPv6Address) -> None:
    """
    Calls Qt's 'void QHostAddressPrivate::setAddress(const Q_IPV6ADDR &a_)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhostaddressprivate.html#setAddress

    Parameters
    ----------

    a_ : QIPv6Address
      Passed on as a value: Qt reads the C++ QIPv6Address, which stays
      Python's own.
    """
    #  void QHostAddressPrivate::setAddress(const Q_IPV6ADDR &a_)
    self.uglySide.call(
        'ritual_ZN19QHostAddressPrivate10setAddressERK12QIPv6Address',
        self._valueOf(a_),
    )

  @overload(object)
  def setAddress(self, a_: object) -> None:
    """
    Calls Qt's 'void QHostAddressPrivate::setAddress(const quint8 *a_)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhostaddressprivate.html#setAddress

    Parameters
    ----------

    a_ : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QHostAddressPrivate::setAddress(const quint8 *a_)
    a_ = self._memoryOf(a_, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN19QHostAddressPrivate10setAddressEPKh', a_[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHostAddressPrivate:
    """
    Gives a new QHostAddressPrivate made by Qt's copy constructor: a C++
    QHostAddressPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QHostAddressPrivate(self)

  def __deepcopy__(self, memo: dict) -> QHostAddressPrivate:
    """As '__copy__': C++ copies a QHostAddressPrivate whole."""
    return QHostAddressPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QHostAddressPrivate::QHostAddressPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhostaddressprivate.html#QHostAddressPrivate
    """
    #  QHostAddressPrivate::QHostAddressPrivate()
    self._noteCreation(QHostAddressPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN19QHostAddressPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHostAddressPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QHostAddressPrivate::QHostAddressPrivate(const QHostAddressPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhostaddressprivate.html#QHostAddressPrivate

    Parameters
    ----------

    other : QHostAddressPrivate
      Passed on as a value: Qt reads the C++ QHostAddressPrivate, which stays
      Python's own.
    """
    #  QHostAddressPrivate::QHostAddressPrivate(const QHostAddressPrivate
    #      &other)
    self._noteCreation(QHostAddressPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN19QHostAddressPrivateC1ERKS_',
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

  @overload(str)
  def parse(self, ipString: str) -> bool:
    """
    Calls Qt's 'bool QHostAddressPrivate::parse(const QString &ipString)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostaddressprivate.html#parse

    Parameters
    ----------

    ipString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QHostAddressPrivate::parse(const QString &ipString)
    return self.uglySide.call(
        'ritual_ZN19QHostAddressPrivate5parseERK7QString', ipString,
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QHostAddressPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qhostaddressprivate.html#clear
    """
    #  void QHostAddressPrivate::clear()
    self.uglySide.call('ritual_ZN19QHostAddressPrivate5clearEv')
