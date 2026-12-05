"""
QOcspResponsePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qocspresponse_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QOcspResponsePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData
from . import QOcspCertificateStatus, QOcspRevocationReason


class QOcspResponsePrivate(QSharedData):
  """
  The cute side of Qt's QOcspResponsePrivate: a plain Python object standing
  in front of one C++ QOcspResponsePrivate.

  It is built on the cute 'QSharedData', as Qt's QOcspResponsePrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QOcspResponsePrivate around as a copy, so every C++
  QOcspResponsePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QOcspResponsePrivate yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QOcspResponsePrivate
  that Python can read are attributes, 4 in all: 'certificateStatus',
  'revocationReason', 'signerCert', 'subjectCert'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOcspResponsePrivate::~QOcspResponsePrivate()': the destructor:
    Python removes its C++ QOcspResponsePrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QOcspResponsePrivate is created at the first use, not by
    'QOcspResponsePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOcspResponsePrivate back gives a copy the ritual
    made for Python, in a new cute QOcspResponsePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOcspResponsePrivate'

  #  Qt's '~QOcspResponsePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QOcspResponsePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QOcspResponsePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOcspResponsePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  certificateStatus = Field()
  revocationReason = Field()
  signerCert = Field()
  subjectCert = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @certificateStatus.GET
  def _getCertificateStatus(self) -> QOcspCertificateStatus:
    """
    Reads Qt's data member 'QOcspCertificateStatus
    QOcspResponsePrivate::certificateStatus'.
    """
    #  reads the data member QOcspCertificateStatus
    #      QOcspResponsePrivate::certificateStatus
    return QOcspCertificateStatus(self.uglySide.call(
        'ritual_get_20QOcspResponsePrivate17certificateStatus',
    ))

  @revocationReason.GET
  def _getRevocationReason(self) -> QOcspRevocationReason:
    """
    Reads Qt's data member 'QOcspRevocationReason
    QOcspResponsePrivate::revocationReason'.
    """
    #  reads the data member QOcspRevocationReason
    #      QOcspResponsePrivate::revocationReason
    return QOcspRevocationReason(self.uglySide.call(
        'ritual_get_20QOcspResponsePrivate16revocationReason',
    ))

  @signerCert.GET
  def _getSignerCert(self) -> QSslCertificate:
    """
    Reads Qt's data member 'QSslCertificate QOcspResponsePrivate::signerCert'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QOcspResponsePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSslCertificate QOcspResponsePrivate::signerCert
    address = self.uglySide.call(
        'ritual_get_20QOcspResponsePrivate10signerCert',
    )
    from . import QSslCertificate
    return QSslCertificate._cuteInside(address, self)

  @subjectCert.GET
  def _getSubjectCert(self) -> QSslCertificate:
    """
    Reads Qt's data member 'QSslCertificate
    QOcspResponsePrivate::subjectCert' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QOcspResponsePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSslCertificate
    #      QOcspResponsePrivate::subjectCert
    address = self.uglySide.call(
        'ritual_get_20QOcspResponsePrivate11subjectCert',
    )
    from . import QSslCertificate
    return QSslCertificate._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @certificateStatus.SET
  def _setCertificateStatus(self, value: QOcspCertificateStatus) -> None:
    """
    Writes Qt's data member 'QOcspCertificateStatus
    QOcspResponsePrivate::certificateStatus'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOcspCertificateStatus):
      raise TypeException('certificateStatus', value, QOcspCertificateStatus)
    #  writes the data member QOcspCertificateStatus
    #      QOcspResponsePrivate::certificateStatus
    self.uglySide.call(
        'ritual_set_20QOcspResponsePrivate17certificateStatus', value.value,
    )

  @revocationReason.SET
  def _setRevocationReason(self, value: QOcspRevocationReason) -> None:
    """
    Writes Qt's data member 'QOcspRevocationReason
    QOcspResponsePrivate::revocationReason'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOcspRevocationReason):
      raise TypeException('revocationReason', value, QOcspRevocationReason)
    #  writes the data member QOcspRevocationReason
    #      QOcspResponsePrivate::revocationReason
    self.uglySide.call(
        'ritual_set_20QOcspResponsePrivate16revocationReason', value.value,
    )

  @signerCert.SET
  def _setSignerCert(self, value: QSslCertificate) -> None:
    """
    Writes Qt's data member 'QSslCertificate
    QOcspResponsePrivate::signerCert'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSslCertificate
    if not isinstance(value, QSslCertificate):
      raise TypeException('signerCert', value, QSslCertificate)
    #  writes the data member QSslCertificate
    #      QOcspResponsePrivate::signerCert
    self.uglySide.call(
        'ritual_set_20QOcspResponsePrivate10signerCert',
        self._valueOf(value),
    )

  @subjectCert.SET
  def _setSubjectCert(self, value: QSslCertificate) -> None:
    """
    Writes Qt's data member 'QSslCertificate
    QOcspResponsePrivate::subjectCert'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSslCertificate
    if not isinstance(value, QSslCertificate):
      raise TypeException('subjectCert', value, QSslCertificate)
    #  writes the data member QSslCertificate
    #      QOcspResponsePrivate::subjectCert
    self.uglySide.call(
        'ritual_set_20QOcspResponsePrivate11subjectCert',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOcspResponsePrivate:
    """
    Gives a new QOcspResponsePrivate made by Qt's copy constructor: a C++
    QOcspResponsePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QOcspResponsePrivate(self)

  def __deepcopy__(self, memo: dict) -> QOcspResponsePrivate:
    """As '__copy__': C++ copies a QOcspResponsePrivate whole."""
    return QOcspResponsePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOcspResponsePrivate::QOcspResponsePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qocspresponseprivate.html#QOcspResponsePrivate
    """
    #  QOcspResponsePrivate::QOcspResponsePrivate()
    self._noteCreation(QOcspResponsePrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN20QOcspResponsePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QOcspResponsePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QOcspResponsePrivate::QOcspResponsePrivate(const QOcspResponsePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qocspresponseprivate.html#QOcspResponsePrivate

    Parameters
    ----------

    other : QOcspResponsePrivate
      Passed on as a value: Qt reads the C++ QOcspResponsePrivate, which
      stays Python's own.
    """
    #  QOcspResponsePrivate::QOcspResponsePrivate(const QOcspResponsePrivate
    #      &other)
    self._noteCreation(QOcspResponsePrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN20QOcspResponsePrivateC1ERKS_',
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
