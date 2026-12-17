"""
QQuickWebEngineAction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineAction in
#  'QtWebEngineQuick/private/qquickwebengineaction_p.h', a header
#  ClassGenerator writes no class file for.
from __future__ import annotations

from ..cute import Signal
from ..QtCore import QObject


class QQuickWebEngineAction(QObject):
  """
  The cute side of Qt's QQuickWebEngineAction: one thing a web view of Qt
  Quick can do with its page, with the words and the icon for a button or a
  menu:

    back = view.action(QQuickWebEngineView.Back)
    button.setText(back.text())
    button.setEnabled(back.isEnabled())
    back.enabledChanged.connect(
        lambda: button.setEnabled(back.isEnabled()))
    button.clicked.connect(back.trigger)

  It is built on the cute 'QObject', as Qt's QQuickWebEngineAction is built
  on Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one by its name.
  'QQuickWebEngineView.action' hands them out.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/qml-qtwebengine-webengineaction.html

  What exists
  -----------

  Every function Qt's QQuickWebEngineAction offers a program, 6 names in all:
  'text', 'iconName', 'isEnabled', 'trigger', 'triggered' and
  'enabledChanged'.

  What to expect
  --------------

  - 'QQuickWebEngineView.action' gives the same one each time it is asked
    for an action.
  - Qt removes the C++ object together with the view. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++. Qt would go on using one that went before:
    'deleteLater' raises 'RuntimeError'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineAction'
  #  The signals Qt declares in QQuickWebEngineAction, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('triggered', 'enabledChanged')

  #  A program may use a QQuickWebEngineAction and may not make one by its
  #  name. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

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

  def text(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineAction::text() const': what it does,
    in the words for a button or a menu.
    """
    #  QString QQuickWebEngineAction::text() const
    return self.uglySide.call('ritual_cute_web_action_text')

  def iconName(self) -> str:
    """
    Calls Qt's 'QString QQuickWebEngineAction::iconName() const': the name of
    an icon for it, as 'QIcon.fromTheme' takes one; empty where Qt has none.
    """
    #  QString QQuickWebEngineAction::iconName() const
    return self.uglySide.call('ritual_cute_web_action_icon_name')

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineAction::isEnabled() const': whether it
    can be done now.
    """
    #  bool QQuickWebEngineAction::isEnabled() const
    return self.uglySide.call('ritual_cute_web_action_is_enabled')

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

  def trigger(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineAction::trigger()': does it, as
    'QQuickWebEngineView.triggerWebAction' does.
    """
    #  void QQuickWebEngineAction::trigger()
    self.uglySide.call('ritual_cute_web_action_trigger')

  def triggered(self) -> None:
    """
    Qt's 'void QQuickWebEngineAction::triggered()': the signal sent as
    'trigger' is called.
    """
    Signal.emitThroughMeta(self, 'triggered')

  def enabledChanged(self) -> None:
    """
    Qt's 'void QQuickWebEngineAction::enabledChanged()': the signal sent as
    'isEnabled()' is another one.
    """
    Signal.emitThroughMeta(self, 'enabledChanged')
