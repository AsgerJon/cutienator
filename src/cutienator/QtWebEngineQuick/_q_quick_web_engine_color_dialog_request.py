"""
QQuickWebEngineColorDialogRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineColorDialogRequest
#  in 'QtWebEngineQuick/private/qquickwebenginedialogrequests_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtCore import QObject
from ._web_request import WebRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QColor
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QColor = WAIT['QColor']


class QQuickWebEngineColorDialogRequest(QObject):
  """
  The cute side of Qt's QQuickWebEngineColorDialogRequest: the user clicked
  on a field of color, '<input type="color">', in a page of Qt Quick's web
  view. A program shows a dialog of its own, and answers then or later:

    waiting = []

    def asked(request):
      request.setAccepted(True)
      waiting.append(request)

    view.colorDialogRequested.connect(asked)
    #  Later, as the user has chosen:
    waiting.pop().dialogAccept(QColor('red'))

  It is built on the cute 'QObject', as Qt's
  QQuickWebEngineColorDialogRequest is built on Qt's QObject, and has
  everything that class has.

  An eldritch class: a program cannot make one by its name. A
  QQuickWebEngineView hands them out, by its signal 'colorDialogRequested'.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/qml-qtwebengine-colordialogrequest.html

  What exists
  -----------

  Every function Qt's QQuickWebEngineColorDialogRequest offers a program, 5
  names in all: 'color', 'isAccepted', 'setAccepted', 'dialogAccept' and
  'dialogReject'.

  What to expect
  --------------

  - Qt leaves the C++ object to the garbage collector of QML. The cute
    object holds it, as a variable of QML does: keep the request until it is
    answered, as the list above does. A connection to its 'dialogAccept'
    does not keep it.
  - As long as a request that was taken on is not answered, a click on that
    field asks for nothing.
  - A second answer does nothing, and neither does one that comes after the
    page or the view is gone.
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
  __qt_class__ = 'QQuickWebEngineColorDialogRequest'

  #  A program may use a QQuickWebEngineColorDialogRequest and may not make
  #  one by its name. So calling the class raises 'EldritchError'; see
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

  def color(self) -> QColor:
    """
    Calls Qt's 'QColor QQuickWebEngineColorDialogRequest::color() const': the
    color the page has now.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuickWebEngineColorDialogRequest::color() const
    from ..QtGui import QColor
    address = self.uglySide.call('ritual_cute_web_color_dialog_color')
    return QColor._cuteOwning(address)

  def isAccepted(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineColorDialogRequest::isAccepted() const':
    whether the program answers this one itself. False at first, and then Qt
    shows its own dialog once the functions connected to the signal have run.
    """
    #  bool QQuickWebEngineColorDialogRequest::isAccepted() const
    return self.uglySide.call('ritual_cute_web_color_dialog_is_accepted')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setAccepted(self, accepted: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineColorDialogRequest::setAccepted(bool
    accepted)': says in a function connected to the signal that the program
    shows the dialog itself, so that Qt does not. Said later, it changes
    nothing: Qt looks once the functions connected have run. A page whose
    request was taken on waits for 'dialogAccept' or 'dialogReject'.

    Parameters
    ----------

    accepted : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineColorDialogRequest::setAccepted(bool accepted)
    self.uglySide.call('ritual_cute_web_color_dialog_set_accepted', accepted)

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

  @overload(QColor)
  def dialogAccept(self, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickWebEngineColorDialogRequest::dialogAccept(const
    QColor &color)': gives the page the color the user chose.

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt takes a copy of the C++ QColor, which
      stays Python's own. An invalid one, as 'QColorDialog.getColor'
      gives where the user chose none, is black to the page:
      'dialogReject' is for that.
    """
    #  void QQuickWebEngineColorDialogRequest::dialogAccept(const QColor
    #      &color)
    self.uglySide.call(
        'ritual_cute_web_color_dialog_dialog_accept', self._valueOf(color))

  def dialogReject(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineColorDialogRequest::dialogReject()':
    leaves the color of the page as it is.
    """
    #  void QQuickWebEngineColorDialogRequest::dialogReject()
    self.uglySide.call('ritual_cute_web_color_dialog_dialog_reject')
