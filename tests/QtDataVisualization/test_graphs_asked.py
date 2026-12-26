"""
TestGraphsAsked tells graphs of each event by hand, as Qt tells one it made:
what the mouse and the finger do comes to the handler of the program, and
what has to be drawn is drawn at once. By hand: Charon makes no graph, as
each draws.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List, Tuple
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QEvent, QPoint, QPointF, QRect, QSize
from cutienator.QtGui import QExposeEvent, QOpenGLContext, QRegion
from cutienator.QtGui import QResizeEvent
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest
from tests.handed_on import HandedOn

if 'QtDataVisualization' not in Rituals.getInstalledParts():
  raise SkipTest('QtDataVisualization is not installed here')

from cutienator.QtDataVisualization import Q3DBars, Q3DScatter, Q3DSurface
from cutienator.QtDataVisualization import QAbstract3DGraph
from cutienator.QtDataVisualization import QAbstract3DInputHandler
from cutienator.QtDataVisualization import QValue3DAxisFormatter

ALL = (Q3DBars, Q3DScatter, Q3DSurface)
PLACE = QPointF(20., 15.)
#  The functions of a graph that hand what comes to the handler.
MOUSE = ('mousePressEvent', 'mouseMoveEvent', 'mouseReleaseEvent')
OTHER = ('mouseDoubleClickEvent', 'touchEvent', 'wheelEvent')


class Hand(QAbstract3DInputHandler):
  """Notes what comes to it, and where."""

  def __init__(self) -> None:
    """Nothing came yet."""
    super().__init__()
    self.came = []  # type: List[Any]


def takes(name: str, hasPlace: bool) -> None:
  """Writes a function of the handler that notes."""

  def own(self, event: Any, *at: QPoint) -> None:
    """Notes the event, and the place beside it."""
    self.came.append((name, event.type(), *[QPoint(one) for one in at]))

  def ownWithPlace(self, event: Any, at: QPoint) -> None:
    """The same, for one with a place."""
    own(self, event, at)

  def ownAlone(self, event: Any) -> None:
    """The same, for one without."""
    own(self, event)

  space[name] = ownWithPlace if hasPlace else ownAlone


space = {'__module__': __name__, '__qualname__': 'Noting'}  # type: Any
for word in MOUSE:
  takes(word, True)
for word in OTHER:
  takes(word, False)
Noting = type(Hand)('Noting', (Hand,), space)


class Words(QValue3DAxisFormatter):
  """Writes the numbers beside an axis, and notes when a graph that draws
  makes one more of it."""

  def __init__(self) -> None:
    """None was made."""
    super().__init__()
    self.made = []  # type: List[Any]

  def createNewInstance(self) -> QValue3DAxisFormatter:
    """Makes one."""
    self.made.append(QValue3DAxisFormatter())
    return self.made[-1]


class TestGraphsAsked(HandedOn, CharonTest):
  """QAbstract3DGraph, on each of the three graphs."""

  @classmethod
  def setUpClass(cls) -> None:
    """A window needs an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def graph(self, make: type) -> Tuple[Any, Any]:
    """Gives a graph that passes for one of Qt, where there is OpenGL to
    draw it with, and the handler it has."""
    one, hand = make(), Noting()
    if not one.hasContext():
      self.skipTest('there is no OpenGL here')
    self.takeForQts(one)
    self.addCleanup(one.hide)
    one.setActiveInputHandler(hand)
    self.assertIs(one.activeInputHandler(), hand)
    return one, hand

  def test_mouse_and_finger(self) -> None:
    """Each goes to the handler, with the place where the mouse has one."""
    for make in ALL:
      one, hand = self.graph(make)
      held = []  # type: List[Any]
      events = self.events(PLACE, held)
      for name in MOUSE + OTHER:
        with self.subTest(make=make.__name__, name=name):
          del hand.came[:]
          event = events[name][0]()
          getattr(QAbstract3DGraph, name)(one, event)
          wanted = (name, event.type())
          if name in MOUSE:
            wanted += (PLACE.toPoint(),)
          self.assertEqual(hand.came, [wanted])

  def test_event(self) -> None:
    """Of all that comes to a graph it takes what a finger does itself, and
    sends the rest where it belongs."""
    for make in ALL:
      with self.subTest(make=make.__name__):
        one, hand = self.graph(make)
        held = []  # type: List[Any]
        events = self.events(PLACE, held)
        for create in events['touchEvent'] + events['wheelEvent']:
          event = create()
          self.assertIs(QAbstract3DGraph.event(one, event), True)
        self.assertEqual(hand.came, [
            ('touchEvent', QEvent.Type.TouchBegin),
            ('touchEvent', QEvent.Type.TouchEnd),
            ('wheelEvent', QEvent.Type.Wheel)])
        #  It is asked to draw: there is nothing to see yet, and it has
        #  taken the event all the same. A plain window does not take it.
        self.assertIs(QAbstract3DGraph.event(
            one, QEvent(QEvent.Type.UpdateRequest)), True)
        self.assertIs(QAbstract3DGraph.event(
            one, QEvent(QEvent.Type.Clipboard)), False)

  def test_resized(self) -> None:
    """What is drawn is as large as the window, whatever the event says."""
    for make in ALL:
      with self.subTest(make=make.__name__):
        one, _ = self.graph(make)
        for size in (QSize(300, 200), QSize(120, 240)):
          one.resize(size)
          QAbstract3DGraph.resizeEvent(
              one, QResizeEvent(QSize(50, 50), QSize(9, 9)))
          self.assertEqual(
              one.scene().viewport(),
              QRect(0, 0, size.width(), size.height()))

  def test_drawn(self) -> None:
    """Told that it has come into sight, or that it is to draw anew, a
    graph draws at once, and nothing as long as nobody sees it."""
    for make in (Q3DScatter, Q3DSurface):
      for name, create in (
          ('exposeEvent', lambda: QExposeEvent(QRegion(0, 0, 200, 160))),
          ('event', lambda: QEvent(QEvent.Type.UpdateRequest))):
        with self.subTest(make=make.__name__, name=name):
          one, _ = self.graph(make)
          words = [Words(), Words()]
          tell = getattr(QAbstract3DGraph, name)
          one.axisX().setFormatter(words[0])
          tell(one, create())
          self.assertEqual(words[0].made, [])
          one.resize(200, 160)
          one.show()
          self.until(lambda: words[0].made and one.isExposed())
          one.axisX().setFormatter(words[1])
          self.assertEqual(words[1].made, [])
          tell(one, create())
          self.assertEqual(len(words[1].made), 1)
          one.hide()

  def test_shadows(self) -> None:
    """There are shadows wherever OpenGL is not the small one."""
    context = QOpenGLContext()
    for make in ALL:
      with self.subTest(make=make.__name__):
        one, _ = self.graph(make)
        self.assertTrue(context.create())
        self.assertIs(QAbstract3DGraph.shadowsSupported(one),
                      not context.isOpenGLES())
