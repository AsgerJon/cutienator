"""
TestWindowOfQml calls the functions Qt calls itself on a window that QML
made, and looks at what its content heard. By hand: Charon has no window
that Qt made.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, Dict, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QEvent, QObject, QPointF, QRectF
from cutienator.QtCore import QSize, QSizeF, QUrl
from cutienator.QtGui import QAccessibleInterface, QGuiApplication
from cutienator.QtGui import QResizeEvent
from cutienator.QtQml import QQmlComponent, QQmlEngine
from cutienator.QtQuick import QQuickItem, QQuickWindow
from cutienator.QtQuick import QSGRendererInterface

from tests.handed_on import HandedOn

CONTENT = b"""import QtQuick
import QtQuick.Window
Window {
  id: top; width: 120; height: 80; title: "hay"; property string said: ""
  Rectangle {
    objectName: "root"
    id: root; width: 120; height: 80; color: "#204080"; focus: true
    Keys.onPressed: (e) => { top.said += "key " + e.text + ";"; }
    Keys.onReleased: (e) => { top.said += "up " + e.text + ";"; }
    onActiveFocusChanged: top.said += "focus " + activeFocus + ";"
    MouseArea {
      anchors.fill: parent
      onPressed: (e) => { top.said += "press " + e.x + ";"; }
      onPositionChanged: (e) => { top.said += "move " + e.x + ";"; }
      onReleased: (e) => { top.said += "release " + e.x + ";"; }
      onDoubleClicked: (e) => { top.said += "double " + e.x + ";"; }
      onWheel: (e) => { top.said += "wheel " + e.angleDelta.y + ";"; }
    }
  }
}
"""


class TestWindowOfQml(HandedOn):
  """The functions of QQuickWindow and QQuickItem Qt calls itself."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and no graphics card."""
    super().setUpClass()
    if 'QtQuick' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Software)

  def make(self) -> Any:
    """Gives the window QML made. What it needs is kept in the test."""
    self.engine = QQmlEngine()
    self.component = QQmlComponent(self.engine)
    self.component.setData(QByteArray(CONTENT), QUrl('file:///Own.qml'))
    self.assertEqual(self.component.errorString(), '')
    one = self.component.create()
    self.assertIsInstance(one, QQuickWindow)
    self.addCleanup(one.hide)
    return one

  def heard(self, one: Any, name: str, events: Dict[str, List[Any]]) -> str:
    """Hands a function its events, and gives what the content heard."""
    before = one.property('said').value()
    for create in events[name]:
      getattr(one, name)(create())
    after = one.property('said').value()
    self.assertTrue(after.startswith(before))
    return after[len(before):]

  def test_events(self) -> None:
    """Each function does with an event what Qt does."""
    one, held = self.make(), []  # type: Any
    events = self.events(QPointF(20.0, 15.0), held)
    for name, wanted in (
        ('focusInEvent', 'focus true;'),
        ('mousePressEvent', 'press 20;'),
        ('mouseReleaseEvent', 'release 20;'),
        ('wheelEvent', 'wheel 120;'),
        ('keyPressEvent', 'key a;'),
        ('keyReleaseEvent', 'up a;')):
      with self.subTest(name=name):
        self.assertEqual(self.heard(one, name, events), wanted)

  def test_double(self) -> None:
    """The second press of two is told of as one of both."""
    one, held = self.make(), []  # type: Any
    events = self.events(QPointF(20.0, 15.0), held)
    said = ''
    for name in ('mousePressEvent', 'mouseReleaseEvent', 'mousePressEvent',
                 'mouseDoubleClickEvent'):
      said += self.heard(one, name, events)
    self.assertIn('double 20;', said)

  def test_moved(self) -> None:
    """A pressed mouse is followed."""
    one, held = self.make(), []  # type: Any
    here = self.events(QPointF(20.0, 15.0), held)
    there = self.events(QPointF(60.0, 40.0), held)
    self.assertEqual(self.heard(one, 'mousePressEvent', here), 'press 20;')
    self.assertEqual(self.heard(one, 'mouseMoveEvent', there), 'move 60;')
    self.assertEqual(
        self.heard(one, 'mouseReleaseEvent', there), 'release 60;')

  def test_pen(self) -> None:
    """A pen is taken for a mouse only where nobody takes the pen."""
    one, held = self.make(), []  # type: Any
    make = self.events(QPointF(20.0, 15.0), held)['tabletEvent']
    for create in make:
      event = create()
      event.accept()
      one.tabletEvent(event)
      self.assertFalse(event.isAccepted())
    self.assertEqual(one.property('said').value(), '')

  def test_shown(self) -> None:
    """Shown, drawn, hidden, made larger and closed."""
    one, held, told, frames = self.make(), [], [], []  # type: Any
    events = self.events(QPointF(20.0, 15.0), held)
    one.resizeEvent(QResizeEvent(QSize(90, 70), QSize(9, 9)))
    self.assertEqual(one.contentItem().size(), QSizeF(90., 70.))
    for takes in (True, False):
      event = events['closeEvent'][0]()
      event.accept()

      def answer(close: Any) -> None:
        """Lets it close, or not."""
        close.setAccepted(takes)

      one.closing.connect(answer)
      one.closeEvent(event)
      self.assertEqual(event.isAccepted(), takes)
      one.closing.disconnect(answer)
    one.show()
    one.frameSwapped.connect(lambda: frames.append(1))
    one.update()
    self.until(lambda: frames)
    self.assertTrue(one.isSceneGraphInitialized())
    one.sceneGraphAboutToStop.connect(lambda: told.append('stop'))
    count = len(frames)
    one.exposeEvent(events['exposeEvent'][0]())
    self.assertEqual(len(frames), count + 1)
    one.hideEvent(events['hideEvent'][0]())
    self.assertEqual(told, ['stop'])
    count = len(frames)
    one.showEvent(events['showEvent'][0]())
    self.until(lambda: len(frames) > count)

  def test_any_event(self) -> None:
    """The one function all events come through."""
    one, held = self.make(), []  # type: Any
    events = self.events(QPointF(20.0, 15.0), held)
    for name in ('mousePressEvent', 'mouseReleaseEvent'):
      self.assertTrue(one.event(events[name][0]()))
    self.assertEqual(
        one.property('said').value(), 'press 20;release 20;')
    self.assertFalse(one.event(QEvent(QEvent.Type.EnterWhatsThisMode)))

  def test_asked(self) -> None:
    """Who has the keys, and what is read aloud."""
    one, held = self.make(), []  # type: Any
    root = one.findChild(QObject, 'root')
    self.assertIs(one.focusObject(), one)
    self.heard(one, 'focusInEvent', self.events(QPointF(), held))
    self.assertIs(one.focusObject(), root)
    self.heard(one, 'focusOutEvent', self.events(QPointF(), held))
    self.assertEqual(
        one.property('said').value(), 'focus true;focus false;')
    self.assertIs(one.focusObject(), one)
    aloud = one.accessibleRoot()
    self.assertIsInstance(aloud, QAccessibleInterface)
    self.assertIs(aloud.object(), one)

  def test_item(self) -> None:
    """An item QML made is told by hand what Qt tells it."""
    one, told = self.make(), []  # type: Any
    root = one.findChild(QObject, 'root')
    self.assertIsInstance(root, QQuickItem)
    #  Of all changes Qt's own function tells of one: another window.
    root.windowChanged.connect(told.append)
    changes = QQuickItem.ItemChange
    root.itemChange(
        changes.ItemOpacityHasChanged, QQuickItem.ItemChangeData(.5))
    self.assertEqual(told, [])
    root.itemChange(
        changes.ItemSceneChange, QQuickItem.ItemChangeData(one))
    self.assertEqual(told, [one])
    del told[:]
    root.widthChanged.connect(lambda: told.append('width'))
    root.heightChanged.connect(lambda: told.append('height'))
    root.geometryChange(QRectF(0., 0., 5., 80.), QRectF(0., 0., 120., 80.))
    self.assertEqual(told, ['width'])
    self.assertEqual(root.size(), QSizeF(120., 80.))
    self.assertEqual(root.opacity(), 1.)
