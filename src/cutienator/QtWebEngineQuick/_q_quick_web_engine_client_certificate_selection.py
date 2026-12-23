"""
QQuickWebEngineClientCertificateSelection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares
#  QQuickWebEngineClientCertificateSelection in
#  'QtWebEngineQuick/private/qquickwebengineclientcertificateselection_p.h',
#  a header ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtCore import QObject
from ._web_request import WebRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QUrl
  from ..QtQml import QQmlListProperty
  from . import QQuickWebEngineClientCertificateOption
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QQuickWebEngineClientCertificateOption = WAIT[
      'QQuickWebEngineClientCertificateOption']


class QQuickWebEngineClientCertificateSelection(QObject):
  """
  The cute side of Qt's QQuickWebEngineClientCertificateSelection: a server
  wants to know who the user is by a certificate, and this computer has one
  or more to choose from:

    def asked(selection):
      for certificate in selection.certificates():
        if certificate.subject() == 'alice':
          certificate.select()
          break
      else:
        selection.selectNone()

    view.selectClientCertificate.connect(asked)

  It is built on the cute 'QObject', as Qt's
  QQuickWebEngineClientCertificateSelection is built on Qt's QObject, and has
  everything that class has.

  An eldritch class: a program cannot make one by its name. A
  QQuickWebEngineView hands them out, by its signal
  'selectClientCertificate'.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/
  qml-qtwebengine-webengineclientcertificateselection.html

  What exists
  -----------

  Every function Qt's QQuickWebEngineClientCertificateSelection offers a
  program, 4 names in all: 'host', 'certificates', 'select' and 'selectNone'.

  What to expect
  --------------

  - Nothing is sent as long as the cute object is there and nothing is
    chosen, and the page waits. Once the program lets go of it, the page
    goes on with no certificate as soon as QML's garbage collector has run.
  - The first answer counts; a second one does nothing, and neither does one
    that comes after the view is gone.
  - Qt removes the C++ object with its engine of QML. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineClientCertificateSelection'

  #  A program may use a QQuickWebEngineClientCertificateSelection and may
  #  not make one by its name. So calling the class raises 'EldritchError';
  #  see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  A value of QML has the C++ object for as long as Python has the cute
  #  one, so what that is handed to, as 'QJSEngine.newQObject', does not keep
  #  it for good; see 'CuteMixin._isLentClass'.
  __lent_by_address__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def host(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickWebEngineClientCertificateSelection::host()
    const': the server that wants a certificate, with its port.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickWebEngineClientCertificateSelection::host() const
    from ..QtCore import QUrl
    address = self.uglySide.call('ritual_cute_web_certificates_host')
    return QUrl._cuteOwning(address)

  def certificates(self) -> QQmlListProperty:
    """
    Calls Qt's 'QQmlListProperty<QQuickWebEngineClientCertificateOption>
    QQuickWebEngineClientCertificateSelection::certificates()': the
    certificates there are to choose from, those of the
    'clientCertificateStore()' of the profile and those of this computer.

    Returns
    -------

    QQmlListProperty
      A new cute QQmlListProperty of QQuickWebEngineClientCertificateOption
      around the copy Qt gave back, which Python owns. It holds this
      object.
    """
    #  QQmlListProperty<QQuickWebEngineClientCertificateOption>
    #      QQuickWebEngineClientCertificateSelection::certificates()
    from ..QtQml import QQmlListProperty
    from . import QQuickWebEngineClientCertificateOption
    address = self.uglySide.call('ritual_cute_web_certificates_certificates')
    return QQmlListProperty._cuteListOf(
        address, self, QQuickWebEngineClientCertificateOption,
        'QtWebEngineQuick', 'ritual_cute_web_certificates_drop_list')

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
    Holds the C++ object as a variable of QML does, for as long as Python has
    this one; see 'WebRequest.hold'.
    """
    WebRequest.hold(self)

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

  @overload(int)
  def select(self, idx: int) -> None:
    """
    Calls Qt's 'void QQuickWebEngineClientCertificateSelection::select(int
    idx)': sends the server the certificate at a place of 'certificates()'.
    The page goes on. The first answer counts, and a second one does nothing.

    Parameters
    ----------

    idx : int
      The place, 0 for the first.

    Raises
    ------

    IndexError
      There is none at that place. Qt left the page waiting for good.
    """
    #  void QQuickWebEngineClientCertificateSelection::select(int idx)
    self._checkPart(idx, 1,
        QQuickWebEngineClientCertificateSelection.certificates(self).count())
    self.uglySide.call('ritual_cute_web_certificates_select', idx)

  @overload(QQuickWebEngineClientCertificateOption)
  def select(
      self,
      certificate: QQuickWebEngineClientCertificateOption,
  ) -> None:
    """
    Calls Qt's 'void QQuickWebEngineClientCertificateSelection::select(const
    QQuickWebEngineClientCertificateOption *certificate)': sends the server
    one of the 'certificates()'.

    Parameters
    ----------

    certificate : QQuickWebEngineClientCertificateOption
      Passed on as the address of its C++ object.

    Raises
    ------

    ValueError
      It is one of another selection.
    """
    #  void QQuickWebEngineClientCertificateSelection::select(const
    #      QQuickWebEngineClientCertificateOption *certificate)
    if QObject.parent(certificate) is not self:
      info = """The certificate is none of these: it is one of another
      'QQuickWebEngineClientCertificateSelection'."""
      raise ValueError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_cute_web_certificates_select_option',
        self._lentAddressOf(certificate))

  def selectNone(self) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineClientCertificateSelection::selectNone()': sends the
    server no certificate. The page goes on with what the server says to
    that.
    """
    #  void QQuickWebEngineClientCertificateSelection::selectNone()
    self.uglySide.call('ritual_cute_web_certificates_select_none')
