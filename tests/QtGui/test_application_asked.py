"""
TestApplicationAsked asks the application what it stands for, sets what all
of it shares, runs it, and speaks with the desktop about the end of the
session. By hand: Charon leaves the program it runs in alone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys

from cutienator.QtCore import QByteArray, QCoreApplication, QEvent, QObject
from cutienator.QtCore import QPoint, QStringList, QTimer, Qt
from cutienator.QtGui import QAccessibilityHints, QColor, QGuiApplication
from cutienator.QtGui import QIcon, QNativeInterface, QPixmap
from cutienator.QtGui import QSessionManager, QWindow

from tests.kept_test import KeptTest

#  An application of a program, which hands on what comes to it.
OWN = '''
import sys
from cutienator.QtCore import QCoreApplication, QEvent, QObject, QTimer
from cutienator.QtGui import QGuiApplication

KINDS = QEvent.Type


class Own(QGuiApplication):
  """Notes each event, and hands it on."""

  def __init__(self, args):
    self.told, self.own = [], []
    super().__init__(args)

  def notify(self, who, event):
    """Comes for each event of each object."""
    self.told.append((who, event.type()))
    return super().notify(who, event)

  def event(self, event):
    """Comes for those of the application."""
    self.own.append(event.type())
    return super().event(event)


class Hearer(QObject):
  """Takes one."""

  def event(self, event):
    """Says that it did."""
    return event.type() == KINDS.User


app, one = Own(sys.argv[:1]), Hearer()
del app.told[:], app.own[:]
print(QCoreApplication.sendEvent(one, QEvent(KINDS.User)),
      QCoreApplication.sendEvent(one, QEvent(KINDS.MaxUser)),
      app.told == [(one, KINDS.User), (one, KINDS.MaxUser)], app.own)
turned = []
app.layoutDirectionChanged.connect(turned.append)
QCoreApplication.sendEvent(app, QEvent(KINDS.LanguageChange))
print(KINDS.LanguageChange in app.own, (app, KINDS.LanguageChange) in
      app.told)
app.setQuitOnLastWindowClosed(False)
QTimer.singleShot(0, lambda: app.postEvent(app, QEvent(KINDS.Quit)))
print(app.exec(), KINDS.Quit in app.own)
'''


class TestApplicationAsked(KeptTest):
  """QGuiApplication, QSessionManager and QStyleHints."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application is what is asked."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_own(self) -> None:
    """The application of a program hands on every event, and Qt goes on as
    it would without it."""
    out = subprocess.run(
        [sys.executable, '-c', OWN], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, timeout=100, env=dict(
            os.environ, PYTHONPATH=os.pathsep.join(sys.path)))
    self.assertEqual(out.returncode, 0, out.stderr.decode())
    self.assertEqual(out.stdout.decode().splitlines(), [
        'True False True []', 'True True', '0 True'])

  def test_run(self) -> None:
    """It runs until it is told to leave, and says with what."""
    seen = []
    QTimer.singleShot(0, lambda: seen.append('ran'))
    QTimer.singleShot(1, lambda: QCoreApplication.exit(7))
    self.assertEqual(QGuiApplication.exec(), 7)
    self.assertEqual(seen, ['ran'])

  def test_sync(self) -> None:
    """All that waits is done once it comes back."""

    class Hearer(QObject):
      """Counts what comes."""

      count = 0

      def event(self, event: QEvent) -> bool:
        """Takes one."""
        self.count += event.type() == QEvent.Type.User
        return True

    one = Hearer()
    QCoreApplication.postEvent(one, QEvent(QEvent.Type.User))
    self.assertEqual(one.count, 0)
    QGuiApplication.sync()
    self.assertEqual(one.count, 1)

  def test_icon(self) -> None:
    """A window that has no icon shows that of the application."""
    before, window = QGuiApplication.windowIcon(), QWindow()
    self.addCleanup(QGuiApplication.setWindowIcon, before)
    picture = QPixmap(8, 8)
    picture.fill(QColor(9, 8, 7))
    QGuiApplication.setWindowIcon(QIcon(picture))
    for icon in (QGuiApplication.windowIcon(), window.icon()):
      self.assertEqual(icon.pixmap(8, 8).toImage().pixelColor(4, 4),
                       QColor(9, 8, 7))
    QGuiApplication.setWindowIcon(QIcon())
    self.assertTrue(QGuiApplication.windowIcon().isNull())
    self.assertTrue(QWindow().icon().isNull())
    #  A window that was there already has taken it for its own.
    self.assertFalse(window.icon().isNull())

  def test_window_at(self) -> None:
    """Which window lies at a place."""
    if QGuiApplication.platformName() not in ('offscreen', 'xcb'):
      self.skipTest('other windows may lie there')
    window = QWindow()
    window.setFlags(Qt.WindowType.FramelessWindowHint)
    window.setGeometry(300, 200, 90, 70)
    window.show()
    self.until(window.isExposed)
    self.until(lambda: QGuiApplication.topLevelAt(QPoint(340, 230)))
    self.assertIs(QGuiApplication.topLevelAt(QPoint(340, 230)), window)
    self.assertIsNone(QGuiApplication.topLevelAt(QPoint(600, 500)))
    window.hide()

  def test_shared(self) -> None:
    """What all of the program shares is given back as it was set."""
    app, way = QGuiApplication, Qt.HighDpiScaleFactorRoundingPolicy
    before = app.desktopSettingsAware()
    self.addCleanup(app.setDesktopSettingsAware, before)
    for value in (not before, before):
      app.setDesktopSettingsAware(value)
      self.assertIs(app.desktopSettingsAware(), value)
    before = app.highDpiScaleFactorRoundingPolicy()
    self.addCleanup(app.setHighDpiScaleFactorRoundingPolicy, before)
    for value in (way.Floor, way.Ceil):
      app.setHighDpiScaleFactorRoundingPolicy(value)
      self.assertEqual(app.highDpiScaleFactorRoundingPolicy(), value)

  def test_beneath(self) -> None:
    """What only one window system has is there on that one alone."""
    app = self.app
    self.assertIsNone(app.platformFunction(QByteArray(b'NoSuchFunction')))
    self.assertIsNone(app.resolveInterface('QNoSuchApplication', 1))
    found = app.resolveInterface('QX11Application', 1)
    if app.platformName() == 'xcb':
      self.assertTrue(found)
      #  One of another version is not the one asked for.
      self.assertIsNone(app.resolveInterface('QX11Application', 77))
      native = app.nativeInterface(QNativeInterface.QX11Application)
      self.assertIsInstance(native, QNativeInterface.QX11Application)
      self.assertTrue(native.connection())
    elif app.platformName() == 'offscreen':
      self.assertIsNone(app.resolveInterface('QWaylandApplication', 1))
    if app.platformName() == 'offscreen':
      self.assertEqual(
          app.queryKeyboardModifiers(), Qt.KeyboardModifier.NoModifier)
    else:
      self.assertIsInstance(
          app.queryKeyboardModifiers(), Qt.KeyboardModifiers)

  def session(self) -> QSessionManager:
    """Gives what speaks with the desktop about the session."""
    for each in self.app.children():
      if isinstance(each, QSessionManager):
        return each
    return self.skipTest('Qt is here without the management of sessions')

  def test_session(self) -> None:
    """How the program is to be started again next time."""
    one, hint = self.session(), QSessionManager.RestartHint
    self.assertEqual(one.sessionId(), self.app.sessionId())
    self.assertEqual(one.sessionKey(), self.app.sessionKey())
    before = one.restartHint()
    self.addCleanup(one.setRestartHint, before)
    for value in (hint.RestartNever, hint.RestartIfRunning):
      one.setRestartHint(value)
      self.assertEqual(one.restartHint(), value)
    self.addCleanup(one.setRestartCommand, one.restartCommand())
    self.addCleanup(one.setDiscardCommand, one.discardCommand())
    one.setRestartCommand(QStringList(['hay', '--again']))
    one.setDiscardCommand(QStringList(['rake', 'hay']))
    self.assertEqual([*one.restartCommand()], ['hay', '--again'])
    self.assertEqual([*one.discardCommand()], ['rake', 'hay'])

  def test_nobody_manages(self) -> None:
    """Where the desktop manages no sessions a program may ask nobody, and
    nothing it says of the end counts."""
    if self.app.platformName() != 'offscreen':
      self.skipTest('there may be somebody who does')
    one = self.session()
    one.setRestartCommand(QStringList(['hay']))
    self.assertFalse(one.allowsInteraction())
    self.assertFalse(one.allowsErrorInteraction())
    self.assertFalse(one.isPhase2())
    one.requestPhase2()
    self.assertFalse(one.isPhase2())
    one.setManagerProperty('hay', 'stack')
    one.setManagerProperty('hay', QStringList(['a', 'b']))
    one.cancel()
    one.release()
    self.assertFalse(self.app.isSavingSession())
    self.assertEqual([*one.restartCommand()], ['hay'])
    one.setRestartCommand(QStringList())

  def test_hints(self) -> None:
    """When a menu comes, and what people who see badly asked for."""
    one, when = QGuiApplication.styleHints(), Qt.ContextMenuTrigger
    before = one.contextMenuTrigger()
    self.assertIn(before, [*when])
    others = [each for each in when if each != before]
    self.assertKept(one, 'contextMenuTrigger', *others, before)
    self.assertIsInstance(one.accessibility(), QAccessibilityHints)
    self.assertIs(one.accessibility(), one.accessibility())
    delay = one.toolTipWakeUpDelayAsMSec()
    self.addCleanup(one.setToolTipWakeUpDelay, delay)
    one.setToolTipWakeUpDelay(delay + 123)
    self.assertEqual(one.toolTipWakeUpDelayAsMSec(), delay + 123)
