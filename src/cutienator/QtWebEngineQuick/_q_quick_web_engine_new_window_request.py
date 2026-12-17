"""
QQuickWebEngineNewWindowRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineNewWindowRequest
#  in 'QtWebEngineQuick/private/qquickwebenginenewwindowrequest_p.h', a
#  header ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtWebEngineCore import QWebEngineNewWindowRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QQuickWebEngineView
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QQuickWebEngineView = WAIT['QQuickWebEngineView']


class QQuickWebEngineNewWindowRequest(QWebEngineNewWindowRequest):
  """
  The cute side of Qt's QQuickWebEngineNewWindowRequest: a page of Qt Quick's
  web view wants to open a window or a tab. A program shows it in another
  view:

    def asked(request):
      request.openIn(other)

    view.newWindowRequested.connect(asked)

  It is built on the cute 'QWebEngineNewWindowRequest', as Qt's
  QQuickWebEngineNewWindowRequest is built on Qt's
  QWebEngineNewWindowRequest, and has everything that class has.

  An eldritch class: a program cannot make one by its name. A
  QQuickWebEngineView hands them out, by its signal 'newWindowRequested'.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/qml-qtwebengine-webenginenewwindowrequest.html

  What exists
  -----------

  The one function Qt's QQuickWebEngineNewWindowRequest adds to
  'QWebEngineNewWindowRequest', 'openIn'.

  What to expect
  --------------

  - The window is opened in a function connected to the signal, not after
    it: Qt removes the C++ object as soon as those have run. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'openIn' with a QWebEnginePage, of the class this one is built on, is
    for the views of Qt Widgets: Qt says that it can not adopt content from
    a different profile, and opens nothing.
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
  __qt_class__ = 'QQuickWebEngineNewWindowRequest'

  #  A program may use a QQuickWebEngineNewWindowRequest and may not make one
  #  by its name. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload(QQuickWebEngineView)
  def openIn(self, view: QQuickWebEngineView) -> None:
    """
    Calls Qt's 'void
    QQuickWebEngineNewWindowRequest::openIn(QQuickWebEngineView *view)':
    shows in a view what the page opens the window for, as
    'QQuickWebEngineView.acceptAsNewWindow' does. What the view showed before
    is gone.

    Parameters
    ----------

    view : QQuickWebEngineView
      Passed on as the address of its C++ object.
    """
    #  void QQuickWebEngineNewWindowRequest::openIn(QQuickWebEngineView
    #      *view)
    self.uglySide.call(
        'ritual_cute_web_new_window_open_in', self._lentAddressOf(view))
