"""
TestQWaylandResource asks each function of QWaylandResource what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandResource

from tests.charon_test import CharonTest


class TestQWaylandResource(CharonTest):
  """The functions of QWaylandResource."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandResource()
    self.other = QWaylandResource()

  def test_resource(self) -> None:
    """What 'resource' answers."""
    one, other = self.one, self.other
    #  wl_resource *QWaylandResource::resource() const
    self.assertIsNone(one.resource())
    self.assertIsNone(other.resource())

  def test_made(self) -> None:
    """What a new QWaylandResource answers."""
    one, other = self.one, self.other
    #  QWaylandResource::QWaylandResource()
    made = QWaylandResource()
    #  QWaylandResource::QWaylandResource(const QWaylandResource &other)
    made = QWaylandResource(other)
    made = QWaylandResource(one)
