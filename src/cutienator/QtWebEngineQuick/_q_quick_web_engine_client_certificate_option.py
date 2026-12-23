"""
QQuickWebEngineClientCertificateOption binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares
#  QQuickWebEngineClientCertificateOption in
#  'QtWebEngineQuick/private/qquickwebengineclientcertificateselection_p.h',
#  a header ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDateTime
  from . import QQuickWebEngineClientCertificateSelection


class QQuickWebEngineClientCertificateOption(QObject):
  """
  The cute side of Qt's QQuickWebEngineClientCertificateOption: one
  certificate a server may be sent to say who the user is:

    for certificate in selection.certificates():
      print(certificate.subject(), certificate.issuer())

  It is built on the cute 'QObject', as Qt's
  QQuickWebEngineClientCertificateOption is built on Qt's QObject, and has
  everything that class has.

  An eldritch class: a program cannot make one by its name.
  'QQuickWebEngineClientCertificateSelection.certificates' hands them out.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/
  qml-qtwebengine-webengineclientcertificateoption.html

  What exists
  -----------

  Every function Qt's QQuickWebEngineClientCertificateOption offers a
  program, 6 names in all: 'issuer', 'subject', 'effectiveDate',
  'expiryDate', 'isSelfSigned' and 'select'.

  What to expect
  --------------

  - Qt removes the C++ object together with the selection it is in, so the
    cute object holds that. Qt would go on using one that went before:
    'deleteLater' raises 'RuntimeError'.
  - Every call on the cute object, and every use of it as an argument,
    raises 'RuntimeError' once the C++ object is gone, and nothing reaches
    C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineClientCertificateOption'

  #  A program may use a QQuickWebEngineClientCertificateOption and may not
  #  make one by its name. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater' is
  #  refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'its QQuickWebEngineClientCertificateSelection'

  #  Fallback Variables

  #  Private Variables
  #  The cute object of the selection it is in.
  __kept_selection__ = None  # type: Optional[QObject]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def issuer(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineClientCertificateOption::issuer()
    const': who signed the certificate.
    """
    #  QString QQuickWebEngineClientCertificateOption::issuer() const
    return self.uglySide.call('ritual_cute_web_certificate_issuer')

  def subject(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineClientCertificateOption::subject()
    const': who the certificate is for.
    """
    #  QString QQuickWebEngineClientCertificateOption::subject() const
    return self.uglySide.call('ritual_cute_web_certificate_subject')

  def effectiveDate(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime
    QQuickWebEngineClientCertificateOption::effectiveDate() const': from when
    on it is valid.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QQuickWebEngineClientCertificateOption::effectiveDate()
    #      const
    from ..QtCore import QDateTime
    address = self.uglySide.call(
        'ritual_cute_web_certificate_effective_date')
    return QDateTime._cuteOwning(address)

  def expiryDate(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime
    QQuickWebEngineClientCertificateOption::expiryDate() const': until when
    it is valid.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QQuickWebEngineClientCertificateOption::expiryDate() const
    from ..QtCore import QDateTime
    address = self.uglySide.call('ritual_cute_web_certificate_expiry_date')
    return QDateTime._cuteOwning(address)

  def isSelfSigned(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineClientCertificateOption::isSelfSigned()
    const': whether nobody but its own maker signed it.
    """
    #  bool QQuickWebEngineClientCertificateOption::isSelfSigned() const
    return self.uglySide.call('ritual_cute_web_certificate_is_self_signed')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _startStanding(self) -> None:
    """
    Holds the cute object of the selection it is in: Qt removes the two
    together.
    """
    self.__kept_selection__ = (
        QQuickWebEngineClientCertificateOption.parent(self))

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

  def select(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineClientCertificateOption::select()': sends
    the server this certificate, as 'select' of the selection does.
    """
    #  void QQuickWebEngineClientCertificateOption::select()
    self.uglySide.call('ritual_cute_web_certificate_select')
