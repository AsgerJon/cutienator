"""
QQuickCloseEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickCloseEvent in
#  'QtQuick/private/qquickevents_p_p.h', a header ClassGenerator writes no
#  class file for.
from __future__ import annotations

from worktoy.dispatch import overload

from ..QtCore import QObject


class QQuickCloseEvent(QObject):
  """
  The cute side of Qt's QQuickCloseEvent: what the signal
  'QQuickWindow.closing' hands over as a window of Qt Quick is about to
  close. A function connected to the signal keeps the window open by it:

    def askFirst(close: QQuickCloseEvent) -> None:
      close.setAccepted(False)

    window.closing.connect(askFirst)

  It is built on the cute 'QObject', as Qt's QQuickCloseEvent is built on
  Qt's QObject, and has everything that class has. It is no 'QEvent': the
  'QCloseEvent' of Qt is, which 'QQuickWindow.closeEvent' takes.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  its public signal 'QQuickWindow::closing'. In QML it is the 'close' of
  'onClosing', whose 'accepted' is what 'isAccepted' gives here.

  What exists
  -----------

  Every function Qt's QQuickCloseEvent has of its own, 2 in all:
  'isAccepted' and 'setAccepted'.

  What is left out, and why
  -------------------------

  - The constructor: nothing of Qt takes a QQuickCloseEvent but the signal,
    and Qt's library offers it to Qt itself alone.
  - The 'tr' and the 'staticMetaObject' of the class, for the same reason:
    'tr' here is that of QObject. 'metaObject()' gives the list of the
    class itself.

  What to expect
  --------------

  - 'isAccepted()' is True at first: the window closes unless a function
    connected to the signal says otherwise. With several, the last word
    said counts.
  - Qt removes the C++ QQuickCloseEvent as the signal returns. Every call on
    a cute object kept longer, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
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
  __qt_class__ = 'QQuickCloseEvent'

  #  A program may use a QQuickCloseEvent and may not make one: a
  #  QQuickWindow alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isAccepted(self) -> bool:
    """
    Calls Qt's 'bool QQuickCloseEvent::isAccepted()': whether the window is
    going to close, as it stands now.
    """
    #  bool QQuickCloseEvent::isAccepted()
    return self.uglySide.call('ritual_cute_quick_close_event_is_accepted')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setAccepted(self, accepted: bool) -> None:
    """
    Calls Qt's 'void QQuickCloseEvent::setAccepted(bool accepted)': False
    keeps the window open, True lets it close.

    Parameters
    ----------

    accepted : bool
      Passed on as it is.
    """
    #  void QQuickCloseEvent::setAccepted(bool accepted)
    self.uglySide.call(
        'ritual_cute_quick_close_event_set_accepted', accepted)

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
