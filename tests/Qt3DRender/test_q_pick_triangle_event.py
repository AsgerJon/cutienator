"""
TestQPickTriangleEvent asks each function of QPickTriangleEvent what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QPickTriangleEvent
from cutienator.QtCore import QPointF
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQPickTriangleEvent(CharonTest):
  """The functions of QPickTriangleEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPickTriangleEvent()
    self.other = QPickTriangleEvent()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QPickTriangleEvent::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QPickTriangleEvent.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPickTriangleEvent.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPickTriangleEvent.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPickTriangleEvent.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QPickTriangleEvent::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_triangle_index(self) -> None:
    """What 'triangleIndex' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QPickTriangleEvent::triangleIndex() const
    self.assertAnswer(one.triangleIndex(), 0)
    self.assertAnswer(other.triangleIndex(), 0)

  def test_vertex1_index(self) -> None:
    """What 'vertex1Index' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QPickTriangleEvent::vertex1Index() const
    self.assertAnswer(one.vertex1Index(), 0)
    self.assertAnswer(other.vertex1Index(), 0)

  def test_vertex2_index(self) -> None:
    """What 'vertex2Index' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QPickTriangleEvent::vertex2Index() const
    self.assertAnswer(one.vertex2Index(), 0)
    self.assertAnswer(other.vertex2Index(), 0)

  def test_vertex3_index(self) -> None:
    """What 'vertex3Index' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QPickTriangleEvent::vertex3Index() const
    self.assertAnswer(one.vertex3Index(), 0)
    self.assertAnswer(other.vertex3Index(), 0)

  def test_uvw(self) -> None:
    """What 'uvw' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QPickTriangleEvent::uvw() const
    self.assertAnswer(one.uvw(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.uvw(), QVector3D(0.0, 0.0, 0.0))

  def test_made(self) -> None:
    """What a new QPickTriangleEvent answers."""
    #  Qt3DRender::QPickTriangleEvent::QPickTriangleEvent()
    made = QPickTriangleEvent()
    #  Qt3DRender::QPickTriangleEvent::QPickTriangleEvent(const QPointF
    #      &position, const QVector3D &worldIntersection, const QVector3D
    #      &localIntersection, float distance, uint triangleIndex, uint
    #      vertex1Index, uint vertex2Index, uint vertex3Index)
    made = QPickTriangleEvent(
        QPointF(1.5, -2.0),
        QVector3D(1.5, -2.0, 0.5),
        QVector3D(0.25, 3.0, 1.0),
        1.5,
        2,
        3,
        5,
        7)
    self.assertAnswer(made.triangleIndex(), 2)
    self.assertAnswer(made.vertex1Index(), 3)
    self.assertAnswer(made.vertex2Index(), 5)
    self.assertAnswer(made.vertex3Index(), 7)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.distance(), 1.5)
    self.assertAnswer(made.worldIntersection(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(made.localIntersection(), QVector3D(0.25, 3.0, 1.0))
    made = QPickTriangleEvent(
        QPointF(-0.75, 3.25),
        QVector3D(0.25, 3.0, 1.0),
        QVector3D(4.0, 0.5, -1.5),
        0.25,
        3,
        5,
        7,
        2)
    self.assertAnswer(made.triangleIndex(), 3)
    self.assertAnswer(made.vertex1Index(), 5)
    self.assertAnswer(made.vertex2Index(), 7)
    self.assertAnswer(made.vertex3Index(), 2)
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.distance(), 0.25)
    self.assertAnswer(made.worldIntersection(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.localIntersection(), QVector3D(4.0, 0.5, -1.5))
