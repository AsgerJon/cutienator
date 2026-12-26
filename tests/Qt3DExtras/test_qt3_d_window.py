"""
TestQt3DWindow asks each function of Qt3DWindow what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DExtras import QForwardRenderer, Qt3DWindow
from cutienator.Qt3DRender import QFrameGraphNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQt3DWindow(CharonTest):
  """The functions of Qt3DWindow."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Qt3DWindow()
    self.other = Qt3DWindow()

  def test_active_frame_graph(self) -> None:
    """What 'activeFrameGraph' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QFrameGraphNode
    #      *Qt3DExtras::Qt3DWindow::activeFrameGraph() const
    self.assertIs(type(one.activeFrameGraph()), QForwardRenderer)
    self.assertIs(type(other.activeFrameGraph()), QForwardRenderer)

  def test_set_active_frame_graph(self) -> None:
    """What 'setActiveFrameGraph' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::Qt3DWindow::setActiveFrameGraph(Qt3DRender::QFrameGra
    #      phNode *activeFrameGraph)
    activeFrameGraph = QFrameGraphNode()
    one.setActiveFrameGraph(activeFrameGraph)
    activeFrameGraph2 = QFrameGraphNode()
    other.setActiveFrameGraph(activeFrameGraph2)

class TestQt3DWindowOfQt(TestQt3DWindow):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
