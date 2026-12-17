"""
QQuickWebEngineAuthenticationDialogRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares
#  QQuickWebEngineAuthenticationDialogRequest in
#  'QtWebEngineQuick/private/qquickwebenginedialogrequests_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum
from ..QtCore import QObject
from ._web_request import WebRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QUrl


class QQuickWebEngineAuthenticationDialogRequest(QObject):
  """
  The cute side of Qt's QQuickWebEngineAuthenticationDialogRequest: a server,
  or a proxy on the way to it, wants a name and a password before a page of
  Qt Quick's web view is shown:

    waiting = []

    def asked(request):
      request.setAccepted(True)
      waiting.append(request)

    view.authenticationDialogRequested.connect(asked)
    #  Later, as the user has answered:
    waiting.pop().dialogAccept('name', 'password')

  It is built on the cute 'QObject', as Qt's
  QQuickWebEngineAuthenticationDialogRequest is built on Qt's QObject, and
  has everything that class has.

  An eldritch class: a program cannot make one by its name. A
  QQuickWebEngineView hands them out, by its signal
  'authenticationDialogRequested'.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/qml-qtwebengine-authenticationdialogrequest.html

  What exists
  -----------

  Every function Qt's QQuickWebEngineAuthenticationDialogRequest offers a
  program, 8 names in all: 'url', 'realm', 'proxyHost', 'type', 'isAccepted',
  'setAccepted', 'dialogAccept' and 'dialogReject', and the enumerating class
  'AuthenticationType'.

  What to expect
  --------------

  - Qt leaves the C++ object to the garbage collector of QML. The cute
    object holds it, as a variable of QML does: keep the request until it is
    answered, as the list above does. A connection to its 'dialogAccept'
    does not keep it.
  - A request that was taken on and never answered leaves the page unloaded
    until the view is sent to another one.
  - A second answer does nothing, and neither does one that comes after the
    page or the view is gone.
  - Qt removes the C++ object with its engine of QML. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enumerating class Qt writes inside
  #  QQuickWebEngineAuthenticationDialogRequest.

  class AuthenticationType(CuteNum):
    """
    The enum 'QQuickWebEngineAuthenticationDialogRequest::AuthenticationType'
    of Qt, with the 2 names Qt gives in it.
    """

    AuthenticationTypeHTTP = Kee[int](0)
    AuthenticationTypeProxy = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineAuthenticationDialogRequest'

  #  A program may use a QQuickWebEngineAuthenticationDialogRequest and may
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

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickWebEngineAuthenticationDialogRequest::url()
    const': the address that wants a name and a password.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickWebEngineAuthenticationDialogRequest::url() const
    from ..QtCore import QUrl
    address = self.uglySide.call('ritual_cute_web_authentication_url')
    return QUrl._cuteOwning(address)

  def realm(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineAuthenticationDialogRequest::realm()
    const': what the server calls the place they are for: the 'realm' it
    sends.
    """
    #  QString QQuickWebEngineAuthenticationDialogRequest::realm() const
    return self.uglySide.call('ritual_cute_web_authentication_realm')

  def proxyHost(self) -> str:
    """
    Calls Qt's 'QString
    QQuickWebEngineAuthenticationDialogRequest::proxyHost() const': the
    computer that asks. Where a proxy asks it is the proxy; for a page it is
    the server of the page, where Qt's own words say it is empty.
    """
    #  QString QQuickWebEngineAuthenticationDialogRequest::proxyHost() const
    return self.uglySide.call('ritual_cute_web_authentication_proxy_host')

  def type(
      self,
  ) -> QQuickWebEngineAuthenticationDialogRequest.AuthenticationType:
    """
    Calls Qt's 'AuthenticationType
    QQuickWebEngineAuthenticationDialogRequest::type() const': whether the
    server of the page asks, or a proxy on the way to it.

    Returns
    -------

    QQuickWebEngineAuthenticationDialogRequest.AuthenticationType
      The member standing for the number Qt gave back.
    """
    #  AuthenticationType QQuickWebEngineAuthenticationDialogRequest::type()
    #      const
    number = self.uglySide.call('ritual_cute_web_authentication_type')
    cls = QQuickWebEngineAuthenticationDialogRequest
    return cls.AuthenticationType(number)

  def isAccepted(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineAuthenticationDialogRequest::isAccepted()
    const': whether the program answers this one itself. False at first, and
    then Qt shows its own dialog once the functions connected to the signal
    have run.
    """
    #  bool QQuickWebEngineAuthenticationDialogRequest::isAccepted() const
    return self.uglySide.call('ritual_cute_web_authentication_is_accepted')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setAccepted(self, accepted: bool) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineAuthenticationDialogRequest::setAccepted(bool accepted)':
    says in a function connected to the signal that the program shows the
    dialog itself, so that Qt does not. Said later, it changes nothing: Qt
    looks once the functions connected have run. A page whose request was
    taken on waits for 'dialogAccept' or 'dialogReject'.

    Parameters
    ----------

    accepted : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineAuthenticationDialogRequest::setAccepted(bool
    #      accepted)
    self.uglySide.call(
        'ritual_cute_web_authentication_set_accepted', accepted)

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

  @overload(str, str)
  def dialogAccept(self, user: str, password: str) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineAuthenticationDialogRequest::dialogAccept(const QString
    &user, const QString &password)': gives the server a name and a password.
    Where it does not take them, the signal 'authenticationDialogRequested'
    is sent again, with another request.

    Parameters
    ----------

    user : str
      The name. Passed on as it is: a QString is made of it for the
      call.

    password : str
      The password. Passed on the same way.
    """
    #  void QQuickWebEngineAuthenticationDialogRequest::dialogAccept(const
    #      QString &user, const QString &password)
    self.uglySide.call(
        'ritual_cute_web_authentication_dialog_accept', user, password)

  def dialogReject(self) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineAuthenticationDialogRequest::dialogReject()': gives no
    name and no password: the page shows what the server sends to one who has
    none.
    """
    #  void QQuickWebEngineAuthenticationDialogRequest::dialogReject()
    self.uglySide.call('ritual_cute_web_authentication_dialog_reject')
