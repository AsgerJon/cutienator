"""
TestWindowsAndGrabs is about a widget as a window: who holds the mouse and
the keys, by which number it is known, where it stands, on which screen; a
pen over it, and the links in a label. By hand: Charon leaves what other
tests may have changed to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from typing import Any, List

from cutienator.QtCore import QByteArray, QEvent, QPointF, QRect, Qt, QTimer
from cutienator.QtGui import QAccessible, QAccessibleActionInterface
from cutienator.QtGui import QColor, QIcon, QMouseEvent, QPixmap
from cutienator.QtWidgets import QApplication, QDialog, QLabel, QPushButton
from cutienator.QtWidgets import QWidget
from cutienator.occult import Rituals

from tests.handed_on import HandedOn

LINK = '<a href="far:away">needle needle needle</a>'
#  Two screens that only Qt has, and a program with something on the second.
SCREENS = '''{"screens": [
  {"name": "left", "x": 0, "y": 0, "width": 800, "height": 600},
  {"name": "right", "x": 800, "y": 0, "width": 700, "height": 600}]}'''
MOVED = '''
import sys
from cutienator.QtGui import QColor, QPixmap
from cutienator.QtWidgets import QApplication, QSplashScreen, QWidget

app = QApplication(sys.argv[:1])
left, right = app.screens()
one, picture = QWidget(), QPixmap(40, 20)
print(one.screen() is left)
one.setScreen(right)
print(one.screen() is right)
picture.fill(QColor(1, 2, 3))
for screen in (right, left):
  splash = QSplashScreen(screen, picture)
  middle = splash.geometry().center() - screen.geometry().center()
  print(splash.screen() is screen, middle.manhattanLength() < 4)
'''


class Listening(QWidget):
  """Takes what the system says itself, and hands it on."""

  def __init__(self) -> None:
    """It has heard nothing."""
    self.said = []  # type: List[Any]
    super().__init__()

  def nativeEvent(self, kind: QByteArray, message: Any) -> Any:
    """Notes what Qt makes of it."""
    self.said.append((bytes(kind), super().nativeEvent(kind, message)))
    return self.said[-1][1]


class TestWindowsAndGrabs(HandedOn):
  """QWidget, QLabel, QDialog and QUiLoader."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def shown(self, one: QWidget) -> QWidget:
    """Gives it on the screen."""
    one.resize(200, 100)
    one.show()
    self.addCleanup(one.hide)
    self.until(one.isVisible)
    return one

  def test_who_holds_them(self) -> None:
    """The mouse and the keys, held and let go of."""
    window = self.shown(QWidget())
    one, two = QPushButton('one', window), QPushButton('two', window)
    for each in (one, two):
      each.show()
    for name in ('Mouse', 'Keyboard'):
      ask = getattr(QWidget, '%sGrabber' % name.lower())
      with self.subTest(name=name):
        self.assertIsNone(ask())
        for each in (one, two):
          getattr(each, 'grab%s' % name)()
          self.addCleanup(getattr(each, 'release%s' % name))
          self.assertIs(ask(), each)
        two.releaseMouse() if name == 'Mouse' else two.releaseKeyboard()
        self.assertIsNone(ask())

  def test_known_by_a_number(self) -> None:
    """A window has a number, and is found by it."""
    one, two = QWidget(), QWidget()
    numbers = [int(each.winId()) for each in (one, two)]
    self.assertIs(QWidget.find(numbers[0]), one)
    self.assertIs(QWidget.find(numbers[1]), two)

    class Early(QWidget):
      """Asks for its window before it is shown."""

      def early(self) -> bool:
        """Says whether it has one."""
        self.create()
        return self.testAttribute(Qt.WidgetAttribute.WA_WState_Created)

    three = Early()
    self.assertFalse(
        three.testAttribute(Qt.WidgetAttribute.WA_WState_Created))
    self.assertTrue(three.early())
    self.assertIsNotNone(three.windowHandle())

  def test_where_it_stood(self) -> None:
    """Another window comes to stand where one stood."""
    one, two = self.shown(QWidget()), QWidget()
    one.setGeometry(QRect(40, 50, 210, 120))
    self.until(lambda: one.width() == 210)
    kept = one.saveGeometry()
    self.assertGreater(len(kept), 20)
    self.assertTrue(two.restoreGeometry(kept))
    self.assertEqual((two.width(), two.height()), (210, 120))
    self.assertFalse(two.restoreGeometry(QByteArray(b'hay')))

  def test_on_the_other_screen(self) -> None:
    """A widget goes to another screen, and a picture at the start stands in
    the middle of the one it is given: in a program of its own, as no
    machine has to have two."""
    with tempfile.TemporaryDirectory() as folder:
      with open(os.path.join(folder, 'two.json'), 'w') as file:
        file.write(SCREENS)
      out = subprocess.run(
          [sys.executable, '-c', MOVED], stdout=subprocess.PIPE,
          stderr=subprocess.PIPE, timeout=100, cwd=folder, env=dict(
              os.environ, PYTHONPATH=os.pathsep.join(
                  os.path.abspath(each) for each in sys.path),
              QT_QPA_PLATFORM='offscreen:configfile=two.json'))
    self.assertEqual(out.returncode, 0, out.stderr.decode())
    self.assertEqual(out.stdout.decode().splitlines(), [
        'True', 'True', 'True True', 'True True'])

  def test_its_picture(self) -> None:
    """The icon of a window that is changed is told."""
    one, heard, picture = QWidget(), [], QPixmap(16, 16)
    picture.fill(QColor('red'))
    one.windowIconChanged.connect(
        lambda icon: heard.append(icon.pixmap(16, 16).toImage()))
    one.setWindowIcon(QIcon(picture))
    self.assertEqual(len(heard), 1)
    self.assertEqual(heard[0].pixelColor(5, 5), QColor('red'))
    picture.fill(QColor('blue'))
    one.windowIconChanged.emit(QIcon(picture))
    self.assertEqual(heard[1].pixelColor(5, 5), QColor('blue'))

  def test_a_pen(self) -> None:
    """A widget that wants no pen leaves the event to the mouse."""
    self.assertHandedOn(
        QWidget, ('tabletEvent',), self.make, lambda one: one.isVisible())

  def make(self, kind: type) -> QWidget:
    """Gives one, on the screen."""
    one = kind()
    one.show()
    self.work()
    return one

  def test_what_the_system_says(self) -> None:
    """Qt takes none of it by itself."""
    one = Listening()
    self.assertEqual(one.nativeEvent(QByteArray(b'hay'), None), (False, 0))
    self.assertEqual(one.said, [(b'hay', (False, 0))])
    del one.said[:]
    self.shown(one)
    if self.app.platformName() == 'xcb':
      self.until(lambda: one.said)
    for kind, answer in one.said:
      self.assertIn(b'event', kind)
      self.assertEqual(answer, (False, 0))

  def test_links(self) -> None:
    """A link in a label tells that the mouse is over it, and pressed it."""
    one, over, pressed = QLabel(LINK), [], []
    one.linkHovered.connect(over.append)
    one.linkActivated.connect(pressed.append)
    self.shown(one)
    middle = QPointF(30.0, one.height() / 2)
    left, none = Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton
    kinds = QEvent.Type
    for kind, button, held in ((kinds.MouseMove, none, none),
                               (kinds.MouseButtonPress, left, left),
                               (kinds.MouseButtonRelease, left, none)):
      self.app.sendEvent(one, QMouseEvent(
          kind, middle, one.mapToGlobal(middle), button, held,
          Qt.KeyboardModifier.NoModifier))
    self.assertEqual(over[:1], ['far:away'])
    self.assertEqual(pressed, ['far:away'])
    one.linkHovered.emit('one')
    one.linkActivated.emit('two')
    self.assertEqual((over[-1], pressed[-1]), ('one', 'two'))

  def test_made_by_the_loader(self) -> None:
    """A dialog that waits, a number of folders, and what a button says to
    those who cannot see."""
    if 'QtUiTools' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtUiTools is not installed')
    from cutienator.QtUiTools import QUiLoader
    loader = QUiLoader()
    one = loader.createWidget('QDialog')
    self.assertIs(type(one), QDialog)
    for result in (1, 0):
      QTimer.singleShot(0, lambda end=result: one.done(end))
      self.assertEqual(one.exec(), result)
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.realpath(folder)
      loader.addPluginPath(path)
      self.assertIn(path, [os.path.realpath(each)
                           for each in loader.pluginPaths()])
      loader.clearPluginPaths()
      self.assertEqual([*loader.pluginPaths()], [])
    button, pressed = loader.createWidget('QPushButton'), []
    button.clicked.connect(lambda *_: pressed.append(1))
    self.shown(button)
    said = QAccessible.queryAccessibleInterface(button)
    self.assertFalse(said.state().disabled)
    self.assertEqual(said.indexOfChild(said), -1)
    self.assertTrue(said.interface_cast(
        QAccessible.InterfaceType.ActionInterface))
    self.assertFalse(said.interface_cast(
        QAccessible.InterfaceType.TableInterface))
    said.actionInterface().doAction(
        QAccessibleActionInterface.pressAction())
    self.until(lambda: pressed)
