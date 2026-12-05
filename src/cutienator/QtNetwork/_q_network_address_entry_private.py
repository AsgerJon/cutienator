"""
QNetworkAddressEntryPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkinterface_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNetworkAddressEntryPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QNetworkAddressEntry


class QNetworkAddressEntryPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNetworkAddressEntryPrivate: a plain Python object
  standing in front of one C++ QNetworkAddressEntryPrivate.

  C++ hands a QNetworkAddressEntryPrivate around as a copy, so every C++
  QNetworkAddressEntryPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QNetworkAddressEntryPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QNetworkAddressEntryPrivate that Python can read are attributes, 7 in all:
  'address', 'broadcast', 'preferredLifetime', 'validityLifetime', 'netmask',
  'lifetimeKnown', 'dnsEligibility'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNetworkAddressEntryPrivate::~QNetworkAddressEntryPrivate()': the
    destructor: Python removes its C++ QNetworkAddressEntryPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QNetworkAddressEntryPrivate is created at the first use, not by
    'QNetworkAddressEntryPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNetworkAddressEntryPrivate back gives a copy the
    ritual made for Python, in a new cute QNetworkAddressEntryPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkAddressEntryPrivate'

  #  Qt's '~QNetworkAddressEntryPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QNetworkAddressEntryPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QNetworkAddressEntryPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkAddressEntryPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  address = Field()
  broadcast = Field()
  preferredLifetime = Field()
  validityLifetime = Field()
  netmask = Field()
  lifetimeKnown = Field()
  dnsEligibility = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @address.GET
  def _getAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress
    QNetworkAddressEntryPrivate::address' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QNetworkAddressEntryPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHostAddress
    #      QNetworkAddressEntryPrivate::address
    address = self.uglySide.call(
        'ritual_get_27QNetworkAddressEntryPrivate7address',
    )
    from . import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @broadcast.GET
  def _getBroadcast(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress
    QNetworkAddressEntryPrivate::broadcast' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QNetworkAddressEntryPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHostAddress
    #      QNetworkAddressEntryPrivate::broadcast
    address = self.uglySide.call(
        'ritual_get_27QNetworkAddressEntryPrivate9broadcast',
    )
    from . import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @preferredLifetime.GET
  def _getPreferredLifetime(self) -> QDeadlineTimer:
    """
    Reads Qt's data member 'QDeadlineTimer
    QNetworkAddressEntryPrivate::preferredLifetime' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNetworkAddressEntryPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QDeadlineTimer
    #      QNetworkAddressEntryPrivate::preferredLifetime
    address = self.uglySide.call(
        'ritual_get_27QNetworkAddressEntryPrivate17preferredLifetime',
    )
    from ..QtCore import QDeadlineTimer
    return QDeadlineTimer._cuteInside(address, self)

  @validityLifetime.GET
  def _getValidityLifetime(self) -> QDeadlineTimer:
    """
    Reads Qt's data member 'QDeadlineTimer
    QNetworkAddressEntryPrivate::validityLifetime' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNetworkAddressEntryPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QDeadlineTimer
    #      QNetworkAddressEntryPrivate::validityLifetime
    address = self.uglySide.call(
        'ritual_get_27QNetworkAddressEntryPrivate16validityLifetime',
    )
    from ..QtCore import QDeadlineTimer
    return QDeadlineTimer._cuteInside(address, self)

  @netmask.GET
  def _getNetmask(self) -> QNetmask:
    """
    Reads Qt's data member 'QNetmask QNetworkAddressEntryPrivate::netmask' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QNetworkAddressEntryPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QNetmask QNetworkAddressEntryPrivate::netmask
    address = self.uglySide.call(
        'ritual_get_27QNetworkAddressEntryPrivate7netmask',
    )
    from . import QNetmask
    return QNetmask._cuteInside(address, self)

  @lifetimeKnown.GET
  def _getLifetimeKnown(self) -> bool:
    """
    Reads Qt's data member 'bool QNetworkAddressEntryPrivate::lifetimeKnown'.
    """
    #  reads the data member bool QNetworkAddressEntryPrivate::lifetimeKnown
    return self.uglySide.call(
        'ritual_get_27QNetworkAddressEntryPrivate13lifetimeKnown',
    )

  @dnsEligibility.GET
  def _getDnsEligibility(self) -> QNetworkAddressEntry.DnsEligibilityStatus:
    """
    Reads Qt's data member 'QNetworkAddressEntry::DnsEligibilityStatus
    QNetworkAddressEntryPrivate::dnsEligibility'.
    """
    #  reads the data member QNetworkAddressEntry::DnsEligibilityStatus
    #      QNetworkAddressEntryPrivate::dnsEligibility
    return QNetworkAddressEntry.DnsEligibilityStatus(self.uglySide.call(
        'ritual_get_27QNetworkAddressEntryPrivate14dnsEligibility',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @address.SET
  def _setAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress
    QNetworkAddressEntryPrivate::address'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('address', value, QHostAddress)
    #  writes the data member QHostAddress
    #      QNetworkAddressEntryPrivate::address
    self.uglySide.call(
        'ritual_set_27QNetworkAddressEntryPrivate7address',
        self._valueOf(value),
    )

  @broadcast.SET
  def _setBroadcast(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress
    QNetworkAddressEntryPrivate::broadcast'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('broadcast', value, QHostAddress)
    #  writes the data member QHostAddress
    #      QNetworkAddressEntryPrivate::broadcast
    self.uglySide.call(
        'ritual_set_27QNetworkAddressEntryPrivate9broadcast',
        self._valueOf(value),
    )

  @preferredLifetime.SET
  def _setPreferredLifetime(self, value: QDeadlineTimer) -> None:
    """
    Writes Qt's data member 'QDeadlineTimer
    QNetworkAddressEntryPrivate::preferredLifetime'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QDeadlineTimer
    if not isinstance(value, QDeadlineTimer):
      raise TypeException('preferredLifetime', value, QDeadlineTimer)
    #  writes the data member QDeadlineTimer
    #      QNetworkAddressEntryPrivate::preferredLifetime
    self.uglySide.call(
        'ritual_set_27QNetworkAddressEntryPrivate17preferredLifetime',
        self._valueOf(value),
    )

  @validityLifetime.SET
  def _setValidityLifetime(self, value: QDeadlineTimer) -> None:
    """
    Writes Qt's data member 'QDeadlineTimer
    QNetworkAddressEntryPrivate::validityLifetime'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QDeadlineTimer
    if not isinstance(value, QDeadlineTimer):
      raise TypeException('validityLifetime', value, QDeadlineTimer)
    #  writes the data member QDeadlineTimer
    #      QNetworkAddressEntryPrivate::validityLifetime
    self.uglySide.call(
        'ritual_set_27QNetworkAddressEntryPrivate16validityLifetime',
        self._valueOf(value),
    )

  @netmask.SET
  def _setNetmask(self, value: QNetmask) -> None:
    """
    Writes Qt's data member 'QNetmask QNetworkAddressEntryPrivate::netmask'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QNetmask
    if not isinstance(value, QNetmask):
      raise TypeException('netmask', value, QNetmask)
    #  writes the data member QNetmask QNetworkAddressEntryPrivate::netmask
    self.uglySide.call(
        'ritual_set_27QNetworkAddressEntryPrivate7netmask',
        self._valueOf(value),
    )

  @lifetimeKnown.SET
  def _setLifetimeKnown(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNetworkAddressEntryPrivate::lifetimeKnown'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lifetimeKnown', value, bool)
    #  writes the data member bool QNetworkAddressEntryPrivate::lifetimeKnown
    self.uglySide.call(
        'ritual_set_27QNetworkAddressEntryPrivate13lifetimeKnown', value,
    )

  @dnsEligibility.SET
  def _setDnsEligibility(
      self,
      value: QNetworkAddressEntry.DnsEligibilityStatus,
  ) -> None:
    """
    Writes Qt's data member 'QNetworkAddressEntry::DnsEligibilityStatus
    QNetworkAddressEntryPrivate::dnsEligibility'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkAddressEntry.DnsEligibilityStatus):
      raise TypeException(
          'dnsEligibility', value, QNetworkAddressEntry.DnsEligibilityStatus)
    #  writes the data member QNetworkAddressEntry::DnsEligibilityStatus
    #      QNetworkAddressEntryPrivate::dnsEligibility
    self.uglySide.call(
        'ritual_set_27QNetworkAddressEntryPrivate14dnsEligibility',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNetworkAddressEntryPrivate:
    """
    Gives a new QNetworkAddressEntryPrivate made by Qt's copy constructor: a
    C++ QNetworkAddressEntryPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QNetworkAddressEntryPrivate(self)

  def __deepcopy__(self, memo: dict) -> QNetworkAddressEntryPrivate:
    """As '__copy__': C++ copies a QNetworkAddressEntryPrivate whole."""
    return QNetworkAddressEntryPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkAddressEntryPrivate::QNetworkAddressEntryPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaddressentryprivate.html
    """
    #  QNetworkAddressEntryPrivate::QNetworkAddressEntryPrivate()
    self._noteCreation(QNetworkAddressEntryPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN27QNetworkAddressEntryPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QNetworkAddressEntryPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkAddressEntryPrivate::QNetworkAddressEntryPrivate(const
    QNetworkAddressEntryPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaddressentryprivate.html

    Parameters
    ----------

    other : QNetworkAddressEntryPrivate
      Passed on as a value: Qt reads the C++ QNetworkAddressEntryPrivate,
      which stays Python's own.
    """
    #  QNetworkAddressEntryPrivate::QNetworkAddressEntryPrivate(const
    #      QNetworkAddressEntryPrivate &other)
    self._noteCreation(QNetworkAddressEntryPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN27QNetworkAddressEntryPrivateC1ERKS_',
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
