"""
QDnsTlsAssociationRecordPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDnsTlsAssociationRecordPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QDnsRecordPrivate, QDnsTlsAssociationRecord


class QDnsTlsAssociationRecordPrivate(QDnsRecordPrivate):
  """
  The cute side of Qt's QDnsTlsAssociationRecordPrivate: a plain Python
  object standing in front of one C++ QDnsTlsAssociationRecordPrivate.

  It is built on the cute 'QDnsRecordPrivate', as Qt's
  QDnsTlsAssociationRecordPrivate is built on Qt's QDnsRecordPrivate, and has
  everything that class has.

  C++ hands a QDnsTlsAssociationRecordPrivate around as a copy, so every C++
  QDnsTlsAssociationRecordPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QDnsTlsAssociationRecordPrivate yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QDnsTlsAssociationRecordPrivate that Python can read are attributes, 4 in
  all: 'usage', 'selector', 'matchType', 'value'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QDnsTlsAssociationRecordPrivate::~QDnsTlsAssociationRecordPrivate()':
    the destructor: Python removes its C++ QDnsTlsAssociationRecordPrivate by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDnsTlsAssociationRecordPrivate is created at the first use, not
    by 'QDnsTlsAssociationRecordPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDnsTlsAssociationRecordPrivate back gives a copy the
    ritual made for Python, in a new cute QDnsTlsAssociationRecordPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDnsTlsAssociationRecordPrivate'

  #  Qt's '~QDnsTlsAssociationRecordPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QDnsTlsAssociationRecordPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QDnsTlsAssociationRecordPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDnsTlsAssociationRecordPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  usage = Field()
  selector = Field()
  matchType = Field()
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @usage.GET
  def _getUsage(self) -> QDnsTlsAssociationRecord.CertificateUsage:
    """
    Reads Qt's data member 'QDnsTlsAssociationRecord::CertificateUsage
    QDnsTlsAssociationRecordPrivate::usage'.
    """
    #  reads the data member QDnsTlsAssociationRecord::CertificateUsage
    #      QDnsTlsAssociationRecordPrivate::usage
    return QDnsTlsAssociationRecord.CertificateUsage(self.uglySide.call(
        'ritual_get_31QDnsTlsAssociationRecordPrivate5usage',
    ))

  @selector.GET
  def _getSelector(self) -> QDnsTlsAssociationRecord.Selector:
    """
    Reads Qt's data member 'QDnsTlsAssociationRecord::Selector
    QDnsTlsAssociationRecordPrivate::selector'.
    """
    #  reads the data member QDnsTlsAssociationRecord::Selector
    #      QDnsTlsAssociationRecordPrivate::selector
    return QDnsTlsAssociationRecord.Selector(self.uglySide.call(
        'ritual_get_31QDnsTlsAssociationRecordPrivate8selector',
    ))

  @matchType.GET
  def _getMatchType(self) -> QDnsTlsAssociationRecord.MatchingType:
    """
    Reads Qt's data member 'QDnsTlsAssociationRecord::MatchingType
    QDnsTlsAssociationRecordPrivate::matchType'.
    """
    #  reads the data member QDnsTlsAssociationRecord::MatchingType
    #      QDnsTlsAssociationRecordPrivate::matchType
    return QDnsTlsAssociationRecord.MatchingType(self.uglySide.call(
        'ritual_get_31QDnsTlsAssociationRecordPrivate9matchType',
    ))

  @value.GET
  def _getValue(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QDnsTlsAssociationRecordPrivate::value' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QDnsTlsAssociationRecordPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QDnsTlsAssociationRecordPrivate::value
    address = self.uglySide.call(
        'ritual_get_31QDnsTlsAssociationRecordPrivate5value',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @usage.SET
  def _setUsage(
      self,
      value: QDnsTlsAssociationRecord.CertificateUsage,
  ) -> None:
    """
    Writes Qt's data member 'QDnsTlsAssociationRecord::CertificateUsage
    QDnsTlsAssociationRecordPrivate::usage'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDnsTlsAssociationRecord.CertificateUsage):
      raise TypeException(
          'usage', value, QDnsTlsAssociationRecord.CertificateUsage)
    #  writes the data member QDnsTlsAssociationRecord::CertificateUsage
    #      QDnsTlsAssociationRecordPrivate::usage
    self.uglySide.call(
        'ritual_set_31QDnsTlsAssociationRecordPrivate5usage', value.value,
    )

  @selector.SET
  def _setSelector(self, value: QDnsTlsAssociationRecord.Selector) -> None:
    """
    Writes Qt's data member 'QDnsTlsAssociationRecord::Selector
    QDnsTlsAssociationRecordPrivate::selector'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDnsTlsAssociationRecord.Selector):
      raise TypeException(
          'selector', value, QDnsTlsAssociationRecord.Selector)
    #  writes the data member QDnsTlsAssociationRecord::Selector
    #      QDnsTlsAssociationRecordPrivate::selector
    self.uglySide.call(
        'ritual_set_31QDnsTlsAssociationRecordPrivate8selector', value.value,
    )

  @matchType.SET
  def _setMatchType(
      self,
      value: QDnsTlsAssociationRecord.MatchingType,
  ) -> None:
    """
    Writes Qt's data member 'QDnsTlsAssociationRecord::MatchingType
    QDnsTlsAssociationRecordPrivate::matchType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDnsTlsAssociationRecord.MatchingType):
      raise TypeException(
          'matchType', value, QDnsTlsAssociationRecord.MatchingType)
    #  writes the data member QDnsTlsAssociationRecord::MatchingType
    #      QDnsTlsAssociationRecordPrivate::matchType
    self.uglySide.call(
        'ritual_set_31QDnsTlsAssociationRecordPrivate9matchType',
        value.value,
    )

  @value.SET
  def _setValue(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QDnsTlsAssociationRecordPrivate::value'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('value', value, QByteArray)
    #  writes the data member QByteArray
    #      QDnsTlsAssociationRecordPrivate::value
    self.uglySide.call(
        'ritual_set_31QDnsTlsAssociationRecordPrivate5value',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDnsTlsAssociationRecordPrivate:
    """
    Gives a new QDnsTlsAssociationRecordPrivate made by Qt's copy
    constructor: a C++ QDnsTlsAssociationRecordPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QDnsTlsAssociationRecordPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDnsTlsAssociationRecordPrivate:
    """As '__copy__': C++ copies a QDnsTlsAssociationRecordPrivate whole."""
    return QDnsTlsAssociationRecordPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDnsTlsAssociationRecordPrivate::QDnsTlsAssociationRecordPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnstlsassociationrecordprivate.html
    """
    #  QDnsTlsAssociationRecordPrivate::QDnsTlsAssociationRecordPrivate()
    self._noteCreation(
        QDnsTlsAssociationRecordPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN31QDnsTlsAssociationRecordPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QDnsTlsAssociationRecordPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDnsTlsAssociationRecordPrivate::QDnsTlsAssociationRecordPrivate(const
    QDnsTlsAssociationRecordPrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnstlsassociationrecordprivate.html

    Parameters
    ----------

    other : QDnsTlsAssociationRecordPrivate
      Passed on as a value: Qt reads the C++ QDnsTlsAssociationRecordPrivate,
      which stays Python's own.
    """
    #  QDnsTlsAssociationRecordPrivate::QDnsTlsAssociationRecordPrivate(const
    #      QDnsTlsAssociationRecordPrivate &other)
    self._noteCreation(
        QDnsTlsAssociationRecordPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN31QDnsTlsAssociationRecordPrivateC1ERKS_',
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
