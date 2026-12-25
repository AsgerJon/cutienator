"""
TestQWaylandSurfaceRole asks each function of QWaylandSurfaceRole what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandSurfaceRole

from tests.charon_test import CharonTest


class TestQWaylandSurfaceRole(CharonTest):
  """The functions of QWaylandSurfaceRole."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandSurfaceRole(QByteArray(b'Hello World'))
    self.other = QWaylandSurfaceRole(QByteArray(b'abcdefgh'))

  def test_made(self) -> None:
    """What a new QWaylandSurfaceRole answers."""
    one, other = self.one, self.other
    #  QWaylandSurfaceRole::QWaylandSurfaceRole(const QByteArray &n)
    made = QWaylandSurfaceRole(QByteArray(b'Hello World'))
    made = QWaylandSurfaceRole(QByteArray(b'abcdefgh'))
    #  QWaylandSurfaceRole::QWaylandSurfaceRole(const QWaylandSurfaceRole
    #      &other)
    made = QWaylandSurfaceRole(other)
    made = QWaylandSurfaceRole(one)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  const QByteArray QWaylandSurfaceRole::name()
    self.assertAnswer(one.name(), QByteArray(b'Hello World'))
    self.assertAnswer(other.name(), QByteArray(b'abcdefgh'))
