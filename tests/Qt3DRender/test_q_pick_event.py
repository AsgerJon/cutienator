"""
TestQPickEvent asks each function of QPickEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QPickEvent
from cutienator.QtCore import QPointF
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQPickEvent(CharonTest):
  """The functions of QPickEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPickEvent()
    self.other = QPickEvent()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QPickEvent::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QPickEvent.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QPickEvent.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPickEvent.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPickEvent.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QPickEvent::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_accepted(self) -> None:
    """What 'isAccepted' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QPickEvent::isAccepted() const
    self.assertAnswer(one.isAccepted(), True)
    self.assertAnswer(other.isAccepted(), True)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QPointF Qt3DRender::QPickEvent::position() const
    self.assertAnswer(one.position(), QPointF(0.0, 0.0))
    self.assertAnswer(other.position(), QPointF(0.0, 0.0))

  def test_distance(self) -> None:
    """What 'distance' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QPickEvent::distance() const
    self.assertAnswer(one.distance(), -1.0)
    self.assertAnswer(other.distance(), -1.0)

  def test_world_intersection(self) -> None:
    """What 'worldIntersection' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QPickEvent::worldIntersection() const
    self.assertAnswer(one.worldIntersection(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.worldIntersection(), QVector3D(0.0, 0.0, 0.0))

  def test_local_intersection(self) -> None:
    """What 'localIntersection' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QPickEvent::localIntersection() const
    self.assertAnswer(one.localIntersection(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.localIntersection(), QVector3D(0.0, 0.0, 0.0))

  def test_button(self) -> None:
    """What 'button' answers."""
    one, other = self.one, self.other
    #  Buttons Qt3DRender::QPickEvent::button() const
    self.assertAnswer(one.button(), QPickEvent.Buttons.NoButton)
    self.assertAnswer(other.button(), QPickEvent.Buttons.NoButton)

  def test_buttons(self) -> None:
    """What 'buttons' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QPickEvent::buttons() const
    self.assertAnswer(one.buttons(), 0)
    self.assertAnswer(other.buttons(), 0)

  def test_modifiers(self) -> None:
    """What 'modifiers' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QPickEvent::modifiers() const
    self.assertAnswer(one.modifiers(), 0)
    self.assertAnswer(other.modifiers(), 0)

  def test_viewport(self) -> None:
    """What 'viewport' answers."""
    one, other = self.one, self.other
    #  QViewport *Qt3DRender::QPickEvent::viewport() const
    self.assertIsNone(one.viewport())
    self.assertIsNone(other.viewport())

  def test_entity(self) -> None:
    """What 'entity' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QEntity *Qt3DRender::QPickEvent::entity() const
    self.assertIsNone(one.entity())
    self.assertIsNone(other.entity())

  def test_set_accepted(self) -> None:
    """What 'setAccepted' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPickEvent::setAccepted(bool accepted)
    one.setAccepted(True)
    other.setAccepted(False)
    self.assertAnswer(other.isAccepted(), False)

  def test_made(self) -> None:
    """What a new QPickEvent answers."""
    #  Qt3DRender::QPickEvent::QPickEvent()
    made = QPickEvent()
    #  Qt3DRender::QPickEvent::QPickEvent(const QPointF &position, const
    #      QVector3D &worldIntersection, const QVector3D &localIntersection,
    #      float distance)
    made = QPickEvent(
        QPointF(1.5, -2.0),
        QVector3D(1.5, -2.0, 0.5),
        QVector3D(0.25, 3.0, 1.0),
        1.5)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.distance(), 1.5)
    self.assertAnswer(made.worldIntersection(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(made.localIntersection(), QVector3D(0.25, 3.0, 1.0))
    made = QPickEvent(
        QPointF(-0.75, 3.25),
        QVector3D(0.25, 3.0, 1.0),
        QVector3D(4.0, 0.5, -1.5),
        0.25)
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.distance(), 0.25)
    self.assertAnswer(made.worldIntersection(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.localIntersection(), QVector3D(4.0, 0.5, -1.5))
    #  Qt3DRender::QPickEvent::QPickEvent(const QPointF &position, const
    #      QVector3D &worldIntersection, const QVector3D &localIntersection,
    #      float distance, Buttons button, int buttons, int modifiers)
    made = QPickEvent(
        QPointF(1.5, -2.0),
        QVector3D(1.5, -2.0, 0.5),
        QVector3D(0.25, 3.0, 1.0),
        1.5,
        QPickEvent.Buttons.LeftButton,
        2,
        3)
    self.assertAnswer(made.position(), QPointF(1.5, -2.0))
    self.assertAnswer(made.distance(), 1.5)
    self.assertAnswer(made.worldIntersection(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(made.localIntersection(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.button(), QPickEvent.Buttons.LeftButton)
    self.assertAnswer(made.buttons(), 2)
    self.assertAnswer(made.modifiers(), 3)
    made = QPickEvent(
        QPointF(-0.75, 3.25),
        QVector3D(0.25, 3.0, 1.0),
        QVector3D(4.0, 0.5, -1.5),
        0.25,
        QPickEvent.Buttons.BackButton,
        3,
        5)
    self.assertAnswer(made.position(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.distance(), 0.25)
    self.assertAnswer(made.worldIntersection(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(made.localIntersection(), QVector3D(4.0, 0.5, -1.5))
    self.assertAnswer(made.button(), QPickEvent.Buttons.BackButton)
    self.assertAnswer(made.buttons(), 3)
    self.assertAnswer(made.modifiers(), 5)

  def test_accepted_changed(self) -> None:
    """What 'acceptedChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPickEvent::acceptedChanged(bool accepted)
    self.assertEmits(one.acceptedChanged, (True,), (True,))
    self.assertEmits(other.acceptedChanged, (False,), (False,))
