"""
QDnsLookupReply binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDnsLookupReply to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QDnsLookup

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QDnsLookupReply(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDnsLookupReply: a plain Python object standing in
  front of one C++ QDnsLookupReply.

  C++ hands a QDnsLookupReply around as a copy, so every C++ QDnsLookupReply
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDnsLookupReply that has a ritual and that Python
  can call so far, 4 names in all: 'makeResolverSystemError',
  'makeTimeoutError', 'makeDnsRcodeError', 'allAreEmpty'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QDnsLookupReply
  that Python can read are attributes, 12 in all: 'error', 'authenticData',
  'errorString', 'canonicalNameRecords', 'hostAddressRecords',
  'mailExchangeRecords', 'nameServerRecords', 'pointerRecords',
  'serviceRecords', 'tlsAssociationRecords', 'textRecords',
  'sslConfiguration'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QDnsLookupReply::setError(QDnsLookup::Error err, QString
    &&msg)': takes a type Python has no way to hand over yet.
  - Qt's 'void QDnsLookupReply::makeInvalidReplyError(QString &&msg)': takes
    a type Python has no way to hand over yet.
  - Qt's 'QDnsLookupReply::~QDnsLookupReply()': the destructor: Python
    removes its C++ QDnsLookupReply by it, and has no other use for it.
  - Qt's 'writes the data member std::optional<QSslConfiguration>
    QDnsLookupReply::sslConfiguration': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QDnsLookupReply is created at the first use, not by
    'QDnsLookupReply(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDnsLookupReply back gives a copy the ritual made for
    Python, in a new cute QDnsLookupReply.
  - Each name of Qt's QDnsLookupReply that has no cute function yet,
    'makeInvalidReplyError', 'setError', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDnsLookupReply'

  #  Qt's '~QDnsLookupReply()'. Naming it makes this a value class: Python
  #  owns every C++ QDnsLookupReply behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QDnsLookupReplyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDnsLookupReply, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  error = Field()
  authenticData = Field()
  errorString = Field()
  canonicalNameRecords = Field()
  hostAddressRecords = Field()
  mailExchangeRecords = Field()
  nameServerRecords = Field()
  pointerRecords = Field()
  serviceRecords = Field()
  tlsAssociationRecords = Field()
  textRecords = Field()
  sslConfiguration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.GET
  def _getError(self) -> QDnsLookup.Error:
    """
    Reads Qt's data member 'QDnsLookup::Error QDnsLookupReply::error'.
    """
    #  reads the data member QDnsLookup::Error QDnsLookupReply::error
    return QDnsLookup.Error(self.uglySide.call(
        'ritual_get_15QDnsLookupReply5error',
    ))

  @authenticData.GET
  def _getAuthenticData(self) -> bool:
    """
    Reads Qt's data member 'bool QDnsLookupReply::authenticData'.
    """
    #  reads the data member bool QDnsLookupReply::authenticData
    return self.uglySide.call('ritual_get_15QDnsLookupReply13authenticData')

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QDnsLookupReply::errorString'.
    """
    #  reads the data member QString QDnsLookupReply::errorString
    return self.uglySide.call('ritual_get_15QDnsLookupReply11errorString')

  @canonicalNameRecords.GET
  def _getCanonicalNameRecords(self) -> QList[QDnsDomainNameRecord]:
    """
    Reads Qt's data member 'QList<QDnsDomainNameRecord>
    QDnsLookupReply::canonicalNameRecords' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QDnsLookupReply. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDnsDomainNameRecord>
    #      QDnsLookupReply::canonicalNameRecords
    address = self.uglySide.call(
        'ritual_get_15QDnsLookupReply20canonicalNameRecords',
    )
    from . import QDnsDomainNameRecord
    return QList[QDnsDomainNameRecord]._cuteInside(address, self)

  @hostAddressRecords.GET
  def _getHostAddressRecords(self) -> QList[QDnsHostAddressRecord]:
    """
    Reads Qt's data member 'QList<QDnsHostAddressRecord>
    QDnsLookupReply::hostAddressRecords' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QDnsLookupReply. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDnsHostAddressRecord>
    #      QDnsLookupReply::hostAddressRecords
    address = self.uglySide.call(
        'ritual_get_15QDnsLookupReply18hostAddressRecords',
    )
    from . import QDnsHostAddressRecord
    return QList[QDnsHostAddressRecord]._cuteInside(address, self)

  @mailExchangeRecords.GET
  def _getMailExchangeRecords(self) -> QList[QDnsMailExchangeRecord]:
    """
    Reads Qt's data member 'QList<QDnsMailExchangeRecord>
    QDnsLookupReply::mailExchangeRecords' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QDnsLookupReply. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDnsMailExchangeRecord>
    #      QDnsLookupReply::mailExchangeRecords
    address = self.uglySide.call(
        'ritual_get_15QDnsLookupReply19mailExchangeRecords',
    )
    from . import QDnsMailExchangeRecord
    return QList[QDnsMailExchangeRecord]._cuteInside(address, self)

  @nameServerRecords.GET
  def _getNameServerRecords(self) -> QList[QDnsDomainNameRecord]:
    """
    Reads Qt's data member 'QList<QDnsDomainNameRecord>
    QDnsLookupReply::nameServerRecords' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QDnsLookupReply. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDnsDomainNameRecord>
    #      QDnsLookupReply::nameServerRecords
    address = self.uglySide.call(
        'ritual_get_15QDnsLookupReply17nameServerRecords',
    )
    from . import QDnsDomainNameRecord
    return QList[QDnsDomainNameRecord]._cuteInside(address, self)

  @pointerRecords.GET
  def _getPointerRecords(self) -> QList[QDnsDomainNameRecord]:
    """
    Reads Qt's data member 'QList<QDnsDomainNameRecord>
    QDnsLookupReply::pointerRecords' in place: what it gives stands for the
    member itself, and a change made through it changes this QDnsLookupReply.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDnsDomainNameRecord>
    #      QDnsLookupReply::pointerRecords
    address = self.uglySide.call(
        'ritual_get_15QDnsLookupReply14pointerRecords',
    )
    from . import QDnsDomainNameRecord
    return QList[QDnsDomainNameRecord]._cuteInside(address, self)

  @serviceRecords.GET
  def _getServiceRecords(self) -> QList[QDnsServiceRecord]:
    """
    Reads Qt's data member 'QList<QDnsServiceRecord>
    QDnsLookupReply::serviceRecords' in place: what it gives stands for the
    member itself, and a change made through it changes this QDnsLookupReply.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDnsServiceRecord>
    #      QDnsLookupReply::serviceRecords
    address = self.uglySide.call(
        'ritual_get_15QDnsLookupReply14serviceRecords',
    )
    from . import QDnsServiceRecord
    return QList[QDnsServiceRecord]._cuteInside(address, self)

  @tlsAssociationRecords.GET
  def _getTlsAssociationRecords(self) -> QList[QDnsTlsAssociationRecord]:
    """
    Reads Qt's data member 'QList<QDnsTlsAssociationRecord>
    QDnsLookupReply::tlsAssociationRecords' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QDnsLookupReply. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDnsTlsAssociationRecord>
    #      QDnsLookupReply::tlsAssociationRecords
    address = self.uglySide.call(
        'ritual_get_15QDnsLookupReply21tlsAssociationRecords',
    )
    from . import QDnsTlsAssociationRecord
    return QList[QDnsTlsAssociationRecord]._cuteInside(address, self)

  @textRecords.GET
  def _getTextRecords(self) -> QList[QDnsTextRecord]:
    """
    Reads Qt's data member 'QList<QDnsTextRecord>
    QDnsLookupReply::textRecords' in place: what it gives stands for the
    member itself, and a change made through it changes this QDnsLookupReply.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDnsTextRecord>
    #      QDnsLookupReply::textRecords
    address = self.uglySide.call('ritual_get_15QDnsLookupReply11textRecords')
    from . import QDnsTextRecord
    return QList[QDnsTextRecord]._cuteInside(address, self)

  @sslConfiguration.GET
  def _getSslConfiguration(self) -> Optional[QSslConfiguration]:
    """
    Reads Qt's data member 'std::optional<QSslConfiguration>
    QDnsLookupReply::sslConfiguration'.
    """
    #  reads the data member std::optional<QSslConfiguration>
    #      QDnsLookupReply::sslConfiguration
    address = self.uglySide.call(
        'ritual_get_15QDnsLookupReply16sslConfiguration',
    )
    if address is None:
      return None
    from . import QSslConfiguration
    return QSslConfiguration._cuteOwning(address)

  def allAreEmpty(self) -> bool:
    """
    Calls Qt's 'bool QDnsLookupReply::allAreEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdnslookupreply.html#allAreEmpty
    """
    #  bool QDnsLookupReply::allAreEmpty() const
    return self.uglySide.call('ritual_ZNK15QDnsLookupReply11allAreEmptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @error.SET
  def _setError(self, value: QDnsLookup.Error) -> None:
    """
    Writes Qt's data member 'QDnsLookup::Error QDnsLookupReply::error'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDnsLookup.Error):
      raise TypeException('error', value, QDnsLookup.Error)
    #  writes the data member QDnsLookup::Error QDnsLookupReply::error
    self.uglySide.call('ritual_set_15QDnsLookupReply5error', value.value)

  @authenticData.SET
  def _setAuthenticData(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDnsLookupReply::authenticData'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('authenticData', value, bool)
    #  writes the data member bool QDnsLookupReply::authenticData
    self.uglySide.call('ritual_set_15QDnsLookupReply13authenticData', value)

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDnsLookupReply::errorString'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QDnsLookupReply::errorString
    self.uglySide.call('ritual_set_15QDnsLookupReply11errorString', value)

  @canonicalNameRecords.SET
  def _setCanonicalNameRecords(
      self,
      value: QList[QDnsDomainNameRecord],
  ) -> None:
    """
    Writes Qt's data member 'QList<QDnsDomainNameRecord>
    QDnsLookupReply::canonicalNameRecords'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QDnsDomainNameRecord
    if isinstance(value, (list, tuple)):
      value = QList[QDnsDomainNameRecord](value)
    if not isinstance(value, QList[QDnsDomainNameRecord]):
      raise TypeException(
          'canonicalNameRecords', value, QList[QDnsDomainNameRecord])
    #  writes the data member QList<QDnsDomainNameRecord>
    #      QDnsLookupReply::canonicalNameRecords
    self.uglySide.call(
        'ritual_set_15QDnsLookupReply20canonicalNameRecords',
        self._valueOf(value),
    )

  @hostAddressRecords.SET
  def _setHostAddressRecords(
      self,
      value: QList[QDnsHostAddressRecord],
  ) -> None:
    """
    Writes Qt's data member 'QList<QDnsHostAddressRecord>
    QDnsLookupReply::hostAddressRecords'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QDnsHostAddressRecord
    if isinstance(value, (list, tuple)):
      value = QList[QDnsHostAddressRecord](value)
    if not isinstance(value, QList[QDnsHostAddressRecord]):
      raise TypeException(
          'hostAddressRecords', value, QList[QDnsHostAddressRecord])
    #  writes the data member QList<QDnsHostAddressRecord>
    #      QDnsLookupReply::hostAddressRecords
    self.uglySide.call(
        'ritual_set_15QDnsLookupReply18hostAddressRecords',
        self._valueOf(value),
    )

  @mailExchangeRecords.SET
  def _setMailExchangeRecords(
      self,
      value: QList[QDnsMailExchangeRecord],
  ) -> None:
    """
    Writes Qt's data member 'QList<QDnsMailExchangeRecord>
    QDnsLookupReply::mailExchangeRecords'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QDnsMailExchangeRecord
    if isinstance(value, (list, tuple)):
      value = QList[QDnsMailExchangeRecord](value)
    if not isinstance(value, QList[QDnsMailExchangeRecord]):
      raise TypeException(
          'mailExchangeRecords', value, QList[QDnsMailExchangeRecord])
    #  writes the data member QList<QDnsMailExchangeRecord>
    #      QDnsLookupReply::mailExchangeRecords
    self.uglySide.call(
        'ritual_set_15QDnsLookupReply19mailExchangeRecords',
        self._valueOf(value),
    )

  @nameServerRecords.SET
  def _setNameServerRecords(
      self,
      value: QList[QDnsDomainNameRecord],
  ) -> None:
    """
    Writes Qt's data member 'QList<QDnsDomainNameRecord>
    QDnsLookupReply::nameServerRecords'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QDnsDomainNameRecord
    if isinstance(value, (list, tuple)):
      value = QList[QDnsDomainNameRecord](value)
    if not isinstance(value, QList[QDnsDomainNameRecord]):
      raise TypeException(
          'nameServerRecords', value, QList[QDnsDomainNameRecord])
    #  writes the data member QList<QDnsDomainNameRecord>
    #      QDnsLookupReply::nameServerRecords
    self.uglySide.call(
        'ritual_set_15QDnsLookupReply17nameServerRecords',
        self._valueOf(value),
    )

  @pointerRecords.SET
  def _setPointerRecords(self, value: QList[QDnsDomainNameRecord]) -> None:
    """
    Writes Qt's data member 'QList<QDnsDomainNameRecord>
    QDnsLookupReply::pointerRecords'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDnsDomainNameRecord
    if isinstance(value, (list, tuple)):
      value = QList[QDnsDomainNameRecord](value)
    if not isinstance(value, QList[QDnsDomainNameRecord]):
      raise TypeException(
          'pointerRecords', value, QList[QDnsDomainNameRecord])
    #  writes the data member QList<QDnsDomainNameRecord>
    #      QDnsLookupReply::pointerRecords
    self.uglySide.call(
        'ritual_set_15QDnsLookupReply14pointerRecords', self._valueOf(value),
    )

  @serviceRecords.SET
  def _setServiceRecords(self, value: QList[QDnsServiceRecord]) -> None:
    """
    Writes Qt's data member 'QList<QDnsServiceRecord>
    QDnsLookupReply::serviceRecords'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDnsServiceRecord
    if isinstance(value, (list, tuple)):
      value = QList[QDnsServiceRecord](value)
    if not isinstance(value, QList[QDnsServiceRecord]):
      raise TypeException('serviceRecords', value, QList[QDnsServiceRecord])
    #  writes the data member QList<QDnsServiceRecord>
    #      QDnsLookupReply::serviceRecords
    self.uglySide.call(
        'ritual_set_15QDnsLookupReply14serviceRecords', self._valueOf(value),
    )

  @tlsAssociationRecords.SET
  def _setTlsAssociationRecords(
      self,
      value: QList[QDnsTlsAssociationRecord],
  ) -> None:
    """
    Writes Qt's data member 'QList<QDnsTlsAssociationRecord>
    QDnsLookupReply::tlsAssociationRecords'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QDnsTlsAssociationRecord
    if isinstance(value, (list, tuple)):
      value = QList[QDnsTlsAssociationRecord](value)
    if not isinstance(value, QList[QDnsTlsAssociationRecord]):
      raise TypeException(
          'tlsAssociationRecords', value, QList[QDnsTlsAssociationRecord])
    #  writes the data member QList<QDnsTlsAssociationRecord>
    #      QDnsLookupReply::tlsAssociationRecords
    self.uglySide.call(
        'ritual_set_15QDnsLookupReply21tlsAssociationRecords',
        self._valueOf(value),
    )

  @textRecords.SET
  def _setTextRecords(self, value: QList[QDnsTextRecord]) -> None:
    """
    Writes Qt's data member 'QList<QDnsTextRecord>
    QDnsLookupReply::textRecords'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDnsTextRecord
    if isinstance(value, (list, tuple)):
      value = QList[QDnsTextRecord](value)
    if not isinstance(value, QList[QDnsTextRecord]):
      raise TypeException('textRecords', value, QList[QDnsTextRecord])
    #  writes the data member QList<QDnsTextRecord>
    #      QDnsLookupReply::textRecords
    self.uglySide.call(
        'ritual_set_15QDnsLookupReply11textRecords', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDnsLookupReply:
    """
    Gives a new QDnsLookupReply made by Qt's copy constructor: a C++
    QDnsLookupReply of its own, which Python owns, holding what this one
    holds.
    """
    return QDnsLookupReply(self)

  def __deepcopy__(self, memo: dict) -> QDnsLookupReply:
    """As '__copy__': C++ copies a QDnsLookupReply whole."""
    return QDnsLookupReply(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDnsLookupReply::QDnsLookupReply()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnslookupreply.html#QDnsLookupReply
    """
    #  QDnsLookupReply::QDnsLookupReply()
    self._noteCreation(QDnsLookupReply, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN15QDnsLookupReplyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDnsLookupReply) -> None:
    """
    Notes what was given, for Qt's 'QDnsLookupReply::QDnsLookupReply(const
    QDnsLookupReply &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnslookupreply.html#QDnsLookupReply

    Parameters
    ----------

    other : QDnsLookupReply
      Passed on as a value: Qt reads the C++ QDnsLookupReply, which stays
      Python's own.
    """
    #  QDnsLookupReply::QDnsLookupReply(const QDnsLookupReply &other)
    self._noteCreation(QDnsLookupReply, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN15QDnsLookupReplyC1ERKS_',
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

  @overload()
  @overload(int)
  def makeResolverSystemError(self, code: int = -1) -> None:
    """
    Calls Qt's 'void QDnsLookupReply::makeResolverSystemError(int code)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnslookupreply.html#makeResolverSystemError

    Parameters
    ----------

    code : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void QDnsLookupReply::makeResolverSystemError(int code)
    self.uglySide.call(
        'ritual_ZN15QDnsLookupReply23makeResolverSystemErrorEi', code,
    )

  def makeTimeoutError(self) -> None:
    """
    Calls Qt's 'void QDnsLookupReply::makeTimeoutError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnslookupreply.html#makeTimeoutError
    """
    #  void QDnsLookupReply::makeTimeoutError()
    self.uglySide.call('ritual_ZN15QDnsLookupReply16makeTimeoutErrorEv')

  @overload(int)
  def makeDnsRcodeError(self, rcode: int) -> None:
    """
    Calls Qt's 'void QDnsLookupReply::makeDnsRcodeError(quint8 rcode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnslookupreply.html#makeDnsRcodeError

    Parameters
    ----------

    rcode : int
      Passed on as it is.
    """
    #  void QDnsLookupReply::makeDnsRcodeError(quint8 rcode)
    self.uglySide.call(
        'ritual_ZN15QDnsLookupReply17makeDnsRcodeErrorEh', rcode,
    )

  @staticmethod
  def makeInvalidReplyError(*__, **_) -> Never:
    """
    Qt's 'void QDnsLookupReply::makeInvalidReplyError(QString &&msg)': takes
    a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QDnsLookupReply.makeInvalidReplyError' has no cute function yet. "
        "Qt's 'void QDnsLookupReply::makeInvalidReplyError(QString &&msg)': "
        "takes a type Python has no way to hand over yet.")

  @staticmethod
  def setError(*__, **_) -> Never:
    """
    Qt's 'void QDnsLookupReply::setError(QDnsLookup::Error err, QString
    &&msg)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QDnsLookupReply.setError' has no cute function yet. Qt's 'void "
        "QDnsLookupReply::setError(QDnsLookup::Error err, QString &&msg)': "
        "takes a type Python has no way to hand over yet.")
