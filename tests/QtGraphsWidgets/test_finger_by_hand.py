"""
TestFingerByHand tells a graph in a widget of what comes to it, as Qt tells
one it made: a finger is its own, and all else is not. By hand: Charon has
no graph in a widget, and without one Qt ends the program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QEvent, QPointF, QTimerEvent
from cutienator.QtGui import QTouchEvent
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest
from tests.handed_on import HandedOn

for part in ('QtGraphs', 'QtGraphsWidgets', 'QtQuickWidgets'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator import QtGraphsWidgets
from cutienator.QtQuickWidgets import QQuickWidget


class TestFingerByHand(HandedOn, CharonTest):
  """Q3DGraphsWidgetItem, on each of the three graphs."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_events(self) -> None:
    """It says of each event whether it has taken it."""
    base = QtGraphsWidgets.Q3DGraphsWidgetItem
    for make in ('Bars', 'Scatter', 'Surface'):
      widget = QQuickWidget()
      one = getattr(QtGraphsWidgets, 'Q3D%sWidgetItem' % make)()
      self.takeForQts(one)
      widget.resize(200, 160)
      one.setWidget(widget)
      self.addCleanup(widget.hide)
      held = []  # type: list
      events = self.events(QPointF(20., 15.), held)
      for event, wanted in (
          *[(create(), True) for create in events['touchEvent']],
          (QTimerEvent(12345), True), (QEvent(QEvent.Type.User), True),
          (QEvent(QEvent.Type.Show), False),
          (events['wheelEvent'][0](), False),
          (events['mousePressEvent'][0](), False)):
        with self.subTest(make=make, kind=event.type().name):
          for ask in (base.event, type(one).event):
            event.setAccepted(True)
            self.assertIs(ask(one, event), wanted)
            #  A finger it shows to the graph, which has no use for it and
            #  leaves it to others.
            self.assertIs(
                event.isAccepted(), not isinstance(event, QTouchEvent))
