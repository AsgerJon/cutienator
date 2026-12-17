"""
QQuickWebEngineTooltipRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineTooltipRequest in
#  'QtWebEngineQuick/private/qquickwebenginedialogrequests_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum
from ..QtCore import QObject
from ._web_request import WebRequest


class QQuickWebEngineTooltipRequest(QObject):
  """
  The cute side of Qt's QQuickWebEngineTooltipRequest: a page of Qt Quick's
  web view wants a tooltip shown, or the one shown hidden:

    def asked(request):
      request.setAccepted(True)
      if request.type() is QQuickWebEngineTooltipRequest.Show:
        label.setText(request.text())
      else:
        label.clear()

    view.tooltipRequested.connect(asked)

  It is built on the cute 'QObject', as Qt's QQuickWebEngineTooltipRequest is
  built on Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one by its name. A
  QQuickWebEngineView hands them out, by its signal 'tooltipRequested'.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/qml-qtwebengine-tooltiprequest.html

  What exists
  -----------

  Every function Qt's QQuickWebEngineTooltipRequest offers a program, 6 names
  in all: 'x', 'y', 'text', 'type', 'isAccepted' and 'setAccepted', and the
  enumerating class 'RequestType'.

  What to expect
  --------------

  - 'setAccepted' counts in a function connected to the signal, not after
    it.
  - Qt sends a tooltip to be shown again at each move of the mouse over the
    same element.
  - Qt removes the C++ object together with the view. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  #  The enumerating class Qt writes inside
  #  QQuickWebEngineTooltipRequest.

  class RequestType(CuteNum):
    """
    The enum 'QQuickWebEngineTooltipRequest::RequestType' of Qt, with the 2
    names Qt gives in it.
    """

    Show = Kee[int](0)
    Hide = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineTooltipRequest'

  #  A program may use a QQuickWebEngineTooltipRequest and may not make one
  #  by its name. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  A value of QML has the C++ object for as long as Python has the cute
  #  one, so what that is handed to, as 'QJSEngine.newQObject', does not keep
  #  it for good; see 'CuteMixin._isLentClass'.
  __lent_by_address__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater' is
  #  refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'its QQuickWebEngineView'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def x(self) -> int:
    """
    Calls Qt's 'int QQuickWebEngineTooltipRequest::x() const': how far from
    the left of the view it belongs.
    """
    #  int QQuickWebEngineTooltipRequest::x() const
    return self.uglySide.call('ritual_cute_web_tooltip_x')

  def y(self) -> int:
    """
    Calls Qt's 'int QQuickWebEngineTooltipRequest::y() const': how far from
    the top of the view it belongs.
    """
    #  int QQuickWebEngineTooltipRequest::y() const
    return self.uglySide.call('ritual_cute_web_tooltip_y')

  def text(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineTooltipRequest::text() const': what it
    says, empty where one is to be hidden.
    """
    #  QString QQuickWebEngineTooltipRequest::text() const
    return self.uglySide.call('ritual_cute_web_tooltip_text')

  def type(self) -> QQuickWebEngineTooltipRequest.RequestType:
    """
    Calls Qt's 'RequestType QQuickWebEngineTooltipRequest::type() const':
    whether one is to be shown, or the one shown is to be hidden.

    Returns
    -------

    QQuickWebEngineTooltipRequest.RequestType
      The member standing for the number Qt gave back.
    """
    #  RequestType QQuickWebEngineTooltipRequest::type() const
    number = self.uglySide.call('ritual_cute_web_tooltip_type')
    return QQuickWebEngineTooltipRequest.RequestType(number)

  def isAccepted(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineTooltipRequest::isAccepted() const':
    whether the program shows it itself. False at first, and then Qt shows
    its own once the functions connected to the signal have run.
    """
    #  bool QQuickWebEngineTooltipRequest::isAccepted() const
    return self.uglySide.call('ritual_cute_web_tooltip_is_accepted')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setAccepted(self, accepted: bool) -> None:
    """
    Calls Qt's 'void QQuickWebEngineTooltipRequest::setAccepted(bool
    accepted)': says in a function connected to the signal that the program
    shows the tooltip itself, so that Qt does not. Said later, it changes
    nothing: Qt looks once the functions connected have run.

    Parameters
    ----------

    accepted : bool
      Passed on as it is.
    """
    #  void QQuickWebEngineTooltipRequest::setAccepted(bool accepted)
    self.uglySide.call('ritual_cute_web_tooltip_set_accepted', accepted)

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
