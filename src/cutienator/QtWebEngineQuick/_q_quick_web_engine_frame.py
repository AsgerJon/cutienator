"""
QQuickWebEngineFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineFrame in
#  'QtWebEngineQuick/private/qquickwebengineframe_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtWebEngineCore import QWebEngineFrame

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtQml import QJSValue
else:
  #  The cute class this file names and is not built on, brought in by the
  #  program that uses it; see 'WAIT'.
  QJSValue = WAIT['QJSValue']


class QQuickWebEngineFrame(QWebEngineFrame):
  """
  The cute side of Qt's QQuickWebEngineFrame: one frame of a page that a view
  of Qt Quick shows, the whole page or an 'iframe' in it:

    frame = view.mainFrame()
    frame.runJavaScript('document.title', lambda result: ...)

  It is built on the cute 'QWebEngineFrame', as Qt's QQuickWebEngineFrame is
  built on Qt's QWebEngineFrame, and has everything that class has: the two
  differ in nothing but how a function of JavaScript is called.

  An eldritch class: a program cannot make one by its name. Qt hands them
  out, by 'mainFrame', 'findFrameByName' and the signal
  'printRequestedByFrame' of QQuickWebEngineView.

  C++ hands a QQuickWebEngineFrame around as a copy, so every one behind a
  cute object is Python's own: it is removed when the cute object goes.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/qml-qtwebengine-webengineframe.html

  What to expect
  --------------

  - A frame that has gone from its page stays a frame: 'isValid()' is False
    then, and it has no name, no address and no size.
  - 'children' gives each frame inside of this one as a QWebEngineFrame.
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
  __qt_class__ = 'QQuickWebEngineFrame'

  #  Qt's '~QQuickWebEngineFrame()', by its QMetaType.
  __delete_ritual__ = 'ritual_cute_quick_web_frame_remove'

  #  A program may use a QQuickWebEngineFrame and may not make one by its
  #  name: a view hands them out. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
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

  def __copy__(self) -> QQuickWebEngineFrame:
    """Gives a new QQuickWebEngineFrame made by C++'s copy constructor: the
    same frame of the same page."""
    return QQuickWebEngineFrame._cuteOwning(Rituals.callFrom(
        'QtWebEngineQuick', 'ritual_cute_quick_web_frame_copy',
        self._valueOf(self)))

  def __deepcopy__(self, memo: dict) -> QQuickWebEngineFrame:
    """As '__copy__': C++ copies a QQuickWebEngineFrame whole."""
    return self.__copy__()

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

  @overload(str, QJSValue)
  def runJavaScript(self, script: str, callback: QJSValue) -> None:
    """
    Calls Qt's 'void QQuickWebEngineFrame::runJavaScript(const QString
    &script, const QJSValue &callback)', in the world of the number 0.

    Parameters
    ----------

    script : str
      Passed on as it is: a QString is made of it for the call.

    callback : QJSValue
      A function of JavaScript, called with the result. A function of Python
      is taken too; see 'QWebEngineFrame.runJavaScript'.
    """
    self.runJavaScript(script, 0, callback)

  @overload(str, int, QJSValue)
  def runJavaScript(
      self,
      script: str,
      worldId: int,
      callback: QJSValue,
  ) -> None:
    """
    Calls Qt's 'void QQuickWebEngineFrame::runJavaScript(const QString
    &script, quint32 worldId, const QJSValue &callback)'.

    Parameters
    ----------

    script : str
      Passed on as it is: a QString is made of it for the call.

    worldId : int
      Passed on as it is: the world of scripts this one runs in, as a member
      of QWebEngineScript.ScriptWorldId.

    callback : QJSValue
      A function of JavaScript, called with the result.

    Raises
    ------

    OverflowError
      'worldId' is below 0 or above 2 ** 32 - 1.

    ValueError
      'worldId' is above 255; see 'QWebEngineProfile._checkWorld'. Written
      by hand on 2026-12-20.
    """
    #  void QQuickWebEngineFrame::runJavaScript(const QString &script,
    #      quint32 worldId, const QJSValue &callback)
    from ..QtWebEngineCore import QWebEngineProfile
    QWebEngineProfile._checkWorld(worldId)
    self.uglySide.call(
        'ritual_cute_quick_web_frame_run_java_script', script, worldId,
        self._valueOf(callback),
    )

  @overload(QJSValue)
  def printToPdf(self, callback: QJSValue) -> None:
    """
    Calls Qt's 'void QQuickWebEngineFrame::printToPdf(const QJSValue
    &callback)'.

    Parameters
    ----------

    callback : QJSValue
      A function of JavaScript, called with the document, an ArrayBuffer. A
      function of Python is taken too; see 'QWebEngineFrame.printToPdf'.
    """
    #  void QQuickWebEngineFrame::printToPdf(const QJSValue &callback)
    self.uglySide.call(
        'ritual_cute_quick_web_frame_print_to_pdf',
        self._valueOf(callback),
    )
