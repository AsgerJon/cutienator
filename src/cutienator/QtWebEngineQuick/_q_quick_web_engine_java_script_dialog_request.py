"""
QQuickWebEngineJavaScriptDialogRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares
#  QQuickWebEngineJavaScriptDialogRequest in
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


class QQuickWebEngineJavaScriptDialogRequest(QObject):
  """
  The cute side of Qt's QQuickWebEngineJavaScriptDialogRequest: a page of Qt
  Quick's web view wants to tell the user something or to ask, by 'alert',
  'confirm' or 'prompt' of its scripts, or before it is left. A program shows
  a dialog of its own, and answers then or later:

    waiting = []

    def asked(request):
      request.setAccepted(True)
      waiting.append(request)

    view.javaScriptDialogRequested.connect(asked)
    #  Later, as the user has answered:
    waiting.pop().dialogAccept('what the user typed')

  It is built on the cute 'QObject', as Qt's
  QQuickWebEngineJavaScriptDialogRequest is built on Qt's QObject, and has
  everything that class has.

  An eldritch class: a program cannot make one by its name. A
  QQuickWebEngineView hands them out, by its signal
  'javaScriptDialogRequested'.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/qml-qtwebengine-javascriptdialogrequest.html

  What exists
  -----------

  Every function Qt's QQuickWebEngineJavaScriptDialogRequest offers a
  program, 9 names in all: 'message', 'defaultText', 'title', 'type',
  'securityOrigin', 'isAccepted', 'setAccepted', 'dialogAccept' and
  'dialogReject', and the enumerating class 'DialogType'.

  What to expect
  --------------

  - Qt leaves the C++ object to the garbage collector of QML. The cute
    object holds it, as a variable of QML does: keep the request until it is
    answered, as the list above does. A connection to its 'dialogAccept'
    does not keep it.
  - A request that was taken on and never answered leaves the page standing
    still for good: its scripts wait, and it loads nothing else.
  - A second answer does nothing, and neither does one that comes after the
    page or the view is gone.
  - Qt removes the C++ object with its engine of QML. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enumerating class Qt writes inside
  #  QQuickWebEngineJavaScriptDialogRequest.

  class DialogType(CuteNum):
    """
    The enum 'QQuickWebEngineJavaScriptDialogRequest::DialogType' of Qt, with
    the 4 names Qt gives in it.
    """

    DialogTypeAlert = Kee[int](0)
    DialogTypeConfirm = Kee[int](1)
    DialogTypePrompt = Kee[int](2)
    DialogTypeBeforeUnload = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineJavaScriptDialogRequest'

  #  A program may use a QQuickWebEngineJavaScriptDialogRequest and may not
  #  make one by its name. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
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

  def message(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineJavaScriptDialogRequest::message()
    const': what the page says to the user.
    """
    #  QString QQuickWebEngineJavaScriptDialogRequest::message() const
    return self.uglySide.call('ritual_cute_web_java_script_dialog_message')

  def defaultText(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineJavaScriptDialogRequest::defaultText()
    const': the text the page's 'prompt' offers, empty for another dialog.
    """
    #  QString QQuickWebEngineJavaScriptDialogRequest::defaultText() const
    return self.uglySide.call(
        'ritual_cute_web_java_script_dialog_default_text')

  def title(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineJavaScriptDialogRequest::title()
    const': a title for the dialog, as Qt's own one has it.
    """
    #  QString QQuickWebEngineJavaScriptDialogRequest::title() const
    return self.uglySide.call('ritual_cute_web_java_script_dialog_title')

  def type(self) -> QQuickWebEngineJavaScriptDialogRequest.DialogType:
    """
    Calls Qt's 'DialogType QQuickWebEngineJavaScriptDialogRequest::type()
    const': which dialog the page asks for: an 'alert', a 'confirm', a
    'prompt', or whether it may be left.

    Returns
    -------

    QQuickWebEngineJavaScriptDialogRequest.DialogType
      The member standing for the number Qt gave back.
    """
    #  DialogType QQuickWebEngineJavaScriptDialogRequest::type() const
    number = self.uglySide.call('ritual_cute_web_java_script_dialog_type')
    return QQuickWebEngineJavaScriptDialogRequest.DialogType(number)

  def securityOrigin(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickWebEngineJavaScriptDialogRequest::securityOrigin()
    const': where the page that asks comes from.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickWebEngineJavaScriptDialogRequest::securityOrigin() const
    from ..QtCore import QUrl
    address = self.uglySide.call(
        'ritual_cute_web_java_script_dialog_security_origin')
    return QUrl._cuteOwning(address)

  def isAccepted(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineJavaScriptDialogRequest::isAccepted()
    const': whether the program answers this one itself. False at first, and
    then Qt shows its own dialog once the functions connected to the signal
    have run.
    """
    #  bool QQuickWebEngineJavaScriptDialogRequest::isAccepted() const
    return self.uglySide.call(
        'ritual_cute_web_java_script_dialog_is_accepted')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setAccepted(self, accepted: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineJavaScriptDialogRequest::setAccepted(bool
    accepted)': says in a function connected to the signal that the program
    shows the dialog itself, so that Qt does not. Said later, it changes
    nothing: Qt looks once the functions connected have run. A page whose
    request was taken on waits for 'dialogAccept' or 'dialogReject'.

    Parameters
    ----------

    accepted : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineJavaScriptDialogRequest::setAccepted(bool
    #      accepted)
    self.uglySide.call(
        'ritual_cute_web_java_script_dialog_set_accepted', accepted)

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

  @overload()
  @overload(str)
  def dialogAccept(self, text: str = '') -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineJavaScriptDialogRequest::dialogAccept(const QString &text
    = QString())': answers as the 'OK' of a dialog: 'confirm' of the page
    gives true, 'prompt' gives the text, and a page that asked before it is
    left goes. The page goes on.

    Parameters
    ----------

    text : str
      What a 'prompt' gives the page. Passed on as it is: a QString is
      made of it for the call.
    """
    #  void QQuickWebEngineJavaScriptDialogRequest::dialogAccept(const
    #      QString &text = QString())
    self.uglySide.call(
        'ritual_cute_web_java_script_dialog_dialog_accept', text)

  def dialogReject(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineJavaScriptDialogRequest::dialogReject()':
    answers as the 'Cancel' of a dialog: 'confirm' of the page gives false,
    'prompt' gives null, and a page that asked before it is left stays.
    """
    #  void QQuickWebEngineJavaScriptDialogRequest::dialogReject()
    self.uglySide.call('ritual_cute_web_java_script_dialog_dialog_reject')
