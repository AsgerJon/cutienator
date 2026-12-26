"""
TestOneQtMade has Qt itself make a QQuickWidget, as for a form with one in
it, and calls each function Qt calls of it by its name: what lies in it has
to hear the same. By hand: Python goes another way for an object Qt made, and
Charon has none.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QEvent, QSize, Qt, QUrl
from cutienator.QtGui import QFocusEvent, QWindow

from tests.called_by_name import CalledByName, Handing
from tests.in_folder import InFolder
from tests.QtQuickWidgets.test_own_widget import CONTENT, EVENTS

#  The same content, which says that the mouse moves too.
MOVING = CONTENT.replace(b'    onReleased', b'''    onPositionChanged: (e) =>
      { root.said += "move " + e.x + ";"; }
    onReleased''')


class TestOneQtMade(CalledByName, InFolder):
  """QQuickWidget."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and no graphics card."""
    super().setUpClass()
    if 'QtQuickWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuickWidgets is not installed here')
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Software)

  def setUp(self) -> None:
    """The content lies in a file."""
    super().setUp()
    self.write('Own.qml', MOVING)
    self.path = QUrl.fromLocalFile(os.path.abspath('Own.qml'))

  def ready(self, source: str = 'Own.qml') -> Any:
    """Gives a widget Qt made with the content in it, on the screen."""
    from cutienator.QtQuickWidgets import QQuickWidget
    one = self.made('QQuickWidget')
    self.assertIs(type(one), QQuickWidget)
    self.assertFalse(one.uglySide.isOurs())
    one.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)
    one.setSource(QUrl.fromLocalFile(os.path.abspath(source)))
    self.assertEqual([*one.errors()], [])
    one.resize(120, 80)
    one.show()
    self.work()
    return one

  @staticmethod
  def look(one: Any) -> Any:
    """What a widget stands at, and what its content has heard; whether the
    keys go to that, and whether what it lies in is shown."""
    item = one.rootObject()
    return (item.width(), item.height(), item.property('said').value(),
            item.hasActiveFocus(),
            one.quickWindow().visibility() != QWindow.Visibility.Hidden)

  def test_events(self) -> None:
    """Each event, by the function it comes to."""
    names = tuple(name for name in dict.fromkeys(EVENTS)
                  if name not in ('dragLeaveEvent', 'hideEvent'))
    stood = self.assertByName(
        self.ready, names, self.look, self.stepsOf(names) + [
            ('larger', lambda one, _: one.resize(140, 90))])
    #  A MouseArea takes the second press for one too, before it is twice.
    self.assertEqual(stood['dropEvent'][2], (
        'press 20;move 20;release 20;press 20;double 20;release 20;'
        'wheel 120;key a;up a;enter needle;drop needle;'))
    self.assertEqual(stood['resizeEvent'][:2], (120.0, 80.0))
    self.assertEqual(stood['larger'][:2], (140.0, 90.0))
    self.assertEqual([stood[name][3] for name in (
        'focusInEvent', 'focusOutEvent')], [True, False])

  def test_a_drag_that_leaves(self) -> None:
    """It comes in, and goes out again; and the widget is hidden, and
    shown once more."""
    stood = self.assertByName(
        self.ready, ('dragEnterEvent', 'dragLeaveEvent', 'hideEvent',
                     'showEvent'), self.look)
    self.assertEqual(stood['hideEvent'][2], 'enter needle;exit;')
    self.assertEqual([stood[name][4] for name in (
        'dragLeaveEvent', 'hideEvent', 'showEvent')], [True, False, True])

  def test_as_large_as_its_content(self) -> None:
    """A widget that goes by its content does so a moment later, as a timer
    of it runs out."""
    from cutienator.QtQuickWidgets import QQuickWidget
    one = self.ready()
    one.setResizeMode(QQuickWidget.ResizeMode.SizeViewToRootObject)
    hand = Handing(one, one, QQuickWidget, 'timerEvent')
    one.rootObject().setWidth(155.0)
    self.assertEqual(one.width(), 120)
    self.until(lambda: one.width() == 155)
    self.assertIn('timerEvent', hand.taken)
    one.hide()

  def test_all_through_one(self) -> None:
    """The function that takes every event hands each on itself."""
    stood = self.assertByName(
        self.ready, ('event',), self.look,
        self.stepsOf(('focusInEvent', 'mousePressEvent', 'keyPressEvent')))
    self.assertEqual(stood['keyPressEvent'][2], 'press 20;key a;')

  def test_size(self) -> None:
    """It wants to be as large as what lies in it, and is as large."""
    self.write('Large.qml', b'import QtQuick\nItem { width: 77; height: 55;'
                            b' property string said: "" }')
    for name, size in (('Own.qml', QSize(120, 80)),
                       ('Large.qml', QSize(77, 55))):
      one = self.made('QQuickWidget')
      one.setSource(QUrl.fromLocalFile(os.path.abspath(name)))
      self.assertEqual(one.initialSize(), size)
      self.assertEqual(one.sizeHint(), size)
      one.rootObject().setWidth(99.0)
      self.assertEqual(one.sizeHint(), QSize(99, size.height()))

  def test_the_next_one(self) -> None:
    """The keys go from one thing to the next inside, and then out."""
    self.write('Two.qml', b"""import QtQuick
Item { width: 50; height: 50
  property string said: (a.activeFocus ? "a" : "") +
    (b.activeFocus ? "b" : "")
  Item { id: a; focus: true; activeFocusOnTab: true }
  Item { id: b; activeFocusOnTab: true } }
""")
    one = self.ready('Two.qml')
    QCoreApplication.sendEvent(one, QEvent(QEvent.Type.WindowActivate))
    one.setFocus()
    one.quickWindow().contentItem().forceActiveFocus()
    one.rootObject().childItems()[0].forceActiveFocus()
    self.assertEqual(self.look(one)[2], 'a')
    self.assertTrue(one.focusNextPrevChild(True))
    self.assertEqual(self.look(one)[2], 'b')
    self.assertTrue(one.focusNextPrevChild(False))
    self.assertEqual(self.look(one)[2], 'a')
    #  From outside the keys come to the first, or backwards to the last.
    reason = Qt.FocusReason
    for each, wanted in ((reason.BacktabFocusReason, 'b'),
                         (reason.TabFocusReason, 'a')):
      one.focusInEvent(QFocusEvent(QEvent.Type.FocusIn, each))
      self.assertEqual(self.look(one)[2], wanted)
    one.hide()
