"""
TestPostedEvents tests the events a program posts that Qt copies none of,
and texts asked for in the context of classes that have none. The everyday
use is in 'test_ledger_posted_events'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEvent, QMetaObject
from cutienator.QtCore import QObject, QPointF, Qt
from cutienator.cute._posted_events import PostedEvents
from cutienator.cute._program_tr import ProgramTr
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestPostedEvents(BaseTest):
  """Tests of 'PostedEvents' and 'ProgramTr'."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  def test_event_of_a_scene_that_is_qts(self) -> None:
    """The event a scene is handed is Qt's own and is not copied: posting it
    is refused, as Qt would remove it twice, and the press goes on."""
    from cutienator.QtGui import QMouseEvent
    from cutienator.QtWidgets import QGraphicsScene, QGraphicsView
    heard, target = [], QObject()

    class Scene(QGraphicsScene):
      """Posts what it is handed."""

      def mousePressEvent(self, event: Any) -> None:
        """Tries."""
        try:
          QCoreApplication.postEvent(target, event)
        except ValueError as valueError:
          heard.append(str(valueError))

    scene = Scene()
    view = QGraphicsView(scene)
    view.resize(50, 50)
    where = QPointF(10.0, 10.0)
    QCoreApplication.sendEvent(view.viewport(), QMouseEvent(
        QEvent.Type.MouseButtonPress, where, where,
        Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier))
    self.assertEqual(len(heard), 1)
    self.assertIn("is Qt's own", heard[0])
    self.assertIn('QGraphicsSceneMouseEvent', heard[0])

  def test_event_of_the_program_lent(self) -> None:
    """The event of the program a function is handed is the very one it
    posted; where nobody settles the loan, none is noted."""

    class Own(QEvent):
      """An event with something of Python."""
      word = 'mine'

    target, event = QObject(), Own(QEvent.Type.User)
    address = PostedEvents.hand(event, 'postEvent')
    lent = []
    self.assertIs(PostedEvents.lend(address, QEvent, lent), event)
    self.assertEqual(len(lent), 1)
    self.assertIs(PostedEvents.lend(address, QEvent), event)
    self.assertIsNone(PostedEvents.lend(None, QEvent))
    self.assertIs(PostedEvents._findQtClass(event), QEvent)
    #  Qt takes the copy over, and removes it once delivered.
    Rituals.callFrom(
        'QtCore', 'ritual_ZN16QCoreApplication9postEventEP7QObjectP6QEventi',
        target._addressAs('QObject'), address, 0)
    QCoreApplication.sendPostedEvents(target, 0)

  def test_texts_of_a_meta_object(self) -> None:
    """'tr' of a QMetaObject asks in the context of the class it describes:
    a class of the program built on it keeps that, where any other gets one
    that asks in its own."""

    class Meta(QMetaObject):
      """A meta-object of the program."""

    class Thing(QObject):
      """A QObject of the program."""

    self.assertNotIsInstance(vars(Meta).get('tr', None), ProgramTr)
    self.assertIsInstance(vars(Thing)['tr'], ProgramTr)
    self.assertEqual(Thing.tr('a text'), 'a text')

  def test_contexts(self) -> None:
    """A class of the program is asked first, then each class of Qt that has
    texts: QPaintDevice, which QWidget is built on too, has none."""
    from cutienator.QtWidgets import QWidget

    class Own(QWidget):
      """A widget of the program."""

    self.assertEqual(
        [name for name, _ in ProgramTr._contextsOf(Own)],
        ['Own', 'QWidget', 'QObject'])
    self.assertEqual(Own.tr('%n files', '', 3), '3 files')
