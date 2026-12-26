"""
TestOwnWidget has a program's QQuickWidget take every event Qt sends it, and
hand it on: what lies in it has to hear the same. By hand: Charon sends no
events to a widget.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QMap, QSize, QUrl, QVariant
from cutienator.QtGui import QColor
from cutienator.QtWidgets import QApplication

from tests.handed_on import HandedOn
from tests.in_folder import InFolder

CONTENT = b"""import QtQuick
Rectangle {
  id: root; width: 120; height: 80; color: "#204080"; focus: true
  property string said: ""
  property int given: 1
  Keys.onPressed: (e) => { said += "key " + e.text + ";"; }
  Keys.onReleased: (e) => { said += "up " + e.text + ";"; }
  MouseArea {
    anchors.fill: parent
    onPressed: (e) => { root.said += "press " + e.x + ";"; }
    onReleased: (e) => { root.said += "release " + e.x + ";"; }
    onDoubleClicked: (e) => { root.said += "double " + e.x + ";"; }
    onWheel: (e) => { root.said += "wheel " + e.angleDelta.y + ";"; }
  }
  DropArea {
    anchors.fill: parent
    onEntered: (e) => { root.said += "enter " + e.text + ";"; }
    onExited: { root.said += "exit;"; }
    onDropped: (e) => { root.said += "drop " + e.text + ";"; }
  }
}
"""
EVENTS = (
    'showEvent', 'focusInEvent', 'mousePressEvent', 'mouseMoveEvent',
    'mouseReleaseEvent', 'mouseDoubleClickEvent', 'wheelEvent',
    'keyPressEvent', 'keyReleaseEvent', 'dragEnterEvent', 'dragMoveEvent',
    'dropEvent', 'dragEnterEvent', 'dragLeaveEvent', 'timerEvent',
    'resizeEvent', 'paintEvent', 'focusOutEvent', 'hideEvent')


class TestOwnWidget(HandedOn, InFolder):
  """QQuickWidget."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and no graphics card."""
    super().setUpClass()
    if 'QtQuickWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuickWidgets is not installed here')
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('a widget needs a QApplication')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Software)

  def setUp(self) -> None:
    """The content lies in a file."""
    super().setUp()
    self.write('Own.qml', CONTENT)
    self.path = QUrl.fromLocalFile(os.path.abspath('Own.qml'))

  def make(self, kind: type) -> Any:
    """Gives a widget with the content in it, on the screen."""
    from cutienator.QtQuickWidgets import QQuickWidget
    one = kind()
    one.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)
    one.setSource(self.path)
    self.assertEqual([*one.errors()], [])
    self.assertEqual(one.status(), QQuickWidget.Status.Ready)
    one.resize(120, 80)
    one.show()
    self.work()
    return one

  @staticmethod
  def look(one: Any) -> Any:
    """What a widget stands at, and what its content has heard."""
    item = one.rootObject()
    return (one.isVisible(), item.width(), item.height(),
            item.property('said').value())

  def test_events(self) -> None:
    """Each event comes to its function, and to what lies in the widget."""
    from cutienator.QtQuickWidgets import QQuickWidget
    self.assertHandedOn(QQuickWidget, EVENTS, self.make, self.look)

  def test_heard(self) -> None:
    """What lies in it hears a drop and a press."""
    from cutienator.QtCore import QPointF
    from cutienator.QtQuickWidgets import QQuickWidget
    one, held = self.make(QQuickWidget), []  # type: Any
    events = self.events(QPointF(20.0, 15.0), held)
    for name in ('mousePressEvent', 'mouseReleaseEvent', 'dragEnterEvent',
                 'dragMoveEvent', 'dropEvent'):
      for create in events[name]:
        QCoreApplication.sendEvent(one, create())
    self.assertEqual(self.look(one)[3],
                     'press 20;release 20;enter needle;drop needle;')

  def test_settings(self) -> None:
    """How large it wants to be, its color, and what its content is given."""
    from cutienator.QtQuickWidgets import QQuickWidget
    one = QQuickWidget()
    one.setInitialProperties(QMap[str, QVariant]({'given': QVariant(7)}))
    one.setClearColor(QColor('red'))
    one.setSource(self.path)
    self.assertEqual(one.rootObject().property('given').value(), 7)
    self.assertEqual(one.initialSize(), QSize(120, 80))
    self.assertEqual(one.sizeHint(), QSize(120, 80))
    self.assertIs(one.rootContext(), one.engine().rootContext())
    one.show()
    self.work()
    picture = one.grabFramebuffer()
    self.assertEqual(picture.pixelColor(5, 5), QColor('#204080'))
    self.assertFalse(one.focusNextPrevChild(True))
    other = QQuickWidget()
    other.loadFromModule('no.such.module', 'Own')
    self.assertEqual(other.status(), QQuickWidget.Status.Error)
    self.assertGreater(len(other.errors()), 0)
