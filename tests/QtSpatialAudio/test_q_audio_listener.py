"""
TestQAudioListener asks each function of QAudioListener what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QQuaternion, QVector3D
from cutienator.QtSpatialAudio import QAudioEngine, QAudioListener

from tests.charon_test import CharonTest


class TestQAudioListener(CharonTest):
  """The functions of QAudioListener."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAudioListener(QAudioEngine())
    self.other = QAudioListener(QAudioEngine())

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QVector3D QAudioListener::position() const
    self.assertAnswer(one.position(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.position(), QVector3D(0.0, 0.0, 0.0))

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  QQuaternion QAudioListener::rotation() const
    self.assertAnswer(one.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))

  def test_engine(self) -> None:
    """What 'engine' answers."""
    one, other = self.one, self.other
    #  QAudioEngine *QAudioListener::engine() const
    self.assertIs(type(one.engine()), QAudioEngine)
    self.assertIs(type(other.engine()), QAudioEngine)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QAudioListener::setPosition(QVector3D pos)
    one.setPosition(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.position(), QVector3D(1.5, -2.0, 0.5))
    other.setPosition(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.position(), QVector3D(0.25, 3.0, 1.0))

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QAudioListener::setRotation(const QQuaternion &q)
    one.setRotation(QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(one.rotation(), QQuaternion(0.5, 0.5, -0.5, 0.5))
    other.setRotation(QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.25, 2.0, -0.75))

  def test_made(self) -> None:
    """What a new QAudioListener answers."""
    #  QAudioListener::QAudioListener(QAudioEngine *engine)
    engine3 = QAudioEngine()
    made = QAudioListener(engine3)
    engine4 = QAudioEngine()
    made = QAudioListener(engine4)
