"""
TestQAudioRoom asks each function of QAudioRoom what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QQuaternion, QVector3D
from cutienator.QtSpatialAudio import QAudioEngine, QAudioRoom

from tests.charon_test import CharonTest


class TestQAudioRoom(CharonTest):
  """The functions of QAudioRoom."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAudioRoom(QAudioEngine())
    self.other = QAudioRoom(QAudioEngine())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAudioRoom::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAudioRoom.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QAudioRoom.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAudioRoom.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAudioRoom.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAudioRoom::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QVector3D QAudioRoom::position() const
    self.assertAnswer(one.position(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.position(), QVector3D(0.0, 0.0, 0.0))

  def test_dimensions(self) -> None:
    """What 'dimensions' answers."""
    one, other = self.one, self.other
    #  QVector3D QAudioRoom::dimensions() const
    self.assertAnswer(one.dimensions(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.dimensions(), QVector3D(0.0, 0.0, 0.0))

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  QQuaternion QAudioRoom::rotation() const
    self.assertAnswer(one.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))

  def test_wall_material(self) -> None:
    """What 'wallMaterial' answers."""
    one, other = self.one, self.other
    #  Material QAudioRoom::wallMaterial(Wall wall) const
    self.assertAnswer(
        one.wallMaterial(QAudioRoom.Wall.RightWall),
        QAudioRoom.Material.Transparent)
    self.assertAnswer(
        other.wallMaterial(QAudioRoom.Wall.BackWall),
        QAudioRoom.Material.Transparent)

  def test_reflection_gain(self) -> None:
    """What 'reflectionGain' answers."""
    one, other = self.one, self.other
    #  float QAudioRoom::reflectionGain() const
    self.assertAnswer(one.reflectionGain(), 1.0)
    self.assertAnswer(other.reflectionGain(), 1.0)

  def test_reverb_gain(self) -> None:
    """What 'reverbGain' answers."""
    one, other = self.one, self.other
    #  float QAudioRoom::reverbGain() const
    self.assertAnswer(one.reverbGain(), 1.0)
    self.assertAnswer(other.reverbGain(), 1.0)

  def test_reverb_time(self) -> None:
    """What 'reverbTime' answers."""
    one, other = self.one, self.other
    #  float QAudioRoom::reverbTime() const
    self.assertAnswer(one.reverbTime(), 1.0)
    self.assertAnswer(other.reverbTime(), 1.0)

  def test_reverb_brightness(self) -> None:
    """What 'reverbBrightness' answers."""
    one, other = self.one, self.other
    #  float QAudioRoom::reverbBrightness() const
    self.assertAnswer(one.reverbBrightness(), 0.0)
    self.assertAnswer(other.reverbBrightness(), 0.0)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::setPosition(QVector3D pos)
    one.setPosition(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.position(), QVector3D(1.5, -2.0, 0.5))
    other.setPosition(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.position(), QVector3D(0.25, 3.0, 1.0))

  def test_set_dimensions(self) -> None:
    """What 'setDimensions' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::setDimensions(QVector3D dim)
    one.setDimensions(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.dimensions(), QVector3D(1.5, -2.0, 0.5))
    other.setDimensions(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.dimensions(), QVector3D(0.25, 3.0, 1.0))

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::setRotation(const QQuaternion &q)
    one.setRotation(QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(one.rotation(), QQuaternion(0.5, 0.5, -0.5, 0.5))
    other.setRotation(QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.25, 2.0, -0.75))

  def test_set_wall_material(self) -> None:
    """What 'setWallMaterial' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::setWallMaterial(Wall wall, Material material)
    one.setWallMaterial(
        QAudioRoom.Wall.RightWall, QAudioRoom.Material.AcousticCeilingTiles)
    other.setWallMaterial(
        QAudioRoom.Wall.BackWall, QAudioRoom.Material.UniformMaterial)

  def test_set_reflection_gain(self) -> None:
    """What 'setReflectionGain' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::setReflectionGain(float factor)
    one.setReflectionGain(1.5)
    self.assertAnswer(one.reflectionGain(), 1.5)
    other.setReflectionGain(0.25)
    self.assertAnswer(other.reflectionGain(), 0.25)

  def test_set_reverb_gain(self) -> None:
    """What 'setReverbGain' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::setReverbGain(float factor)
    one.setReverbGain(1.5)
    self.assertAnswer(one.reverbGain(), 1.5)
    other.setReverbGain(0.25)
    self.assertAnswer(other.reverbGain(), 0.25)

  def test_set_reverb_time(self) -> None:
    """What 'setReverbTime' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::setReverbTime(float factor)
    one.setReverbTime(1.5)
    self.assertAnswer(one.reverbTime(), 1.5)
    other.setReverbTime(0.25)
    self.assertAnswer(other.reverbTime(), 0.25)

  def test_set_reverb_brightness(self) -> None:
    """What 'setReverbBrightness' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::setReverbBrightness(float factor)
    one.setReverbBrightness(1.5)
    self.assertAnswer(one.reverbBrightness(), 1.5)
    other.setReverbBrightness(0.25)
    self.assertAnswer(other.reverbBrightness(), 0.25)

  def test_made(self) -> None:
    """What a new QAudioRoom answers."""
    #  QAudioRoom::QAudioRoom(QAudioEngine *engine)
    engine3 = QAudioEngine()
    made = QAudioRoom(engine3)
    engine4 = QAudioEngine()
    made = QAudioRoom(engine4)

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::positionChanged()
    self.assertEmits(one.positionChanged, (), ())
    self.assertEmits(other.positionChanged, (), ())

  def test_dimensions_changed(self) -> None:
    """What 'dimensionsChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::dimensionsChanged()
    self.assertEmits(one.dimensionsChanged, (), ())
    self.assertEmits(other.dimensionsChanged, (), ())

  def test_rotation_changed(self) -> None:
    """What 'rotationChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::rotationChanged()
    self.assertEmits(one.rotationChanged, (), ())
    self.assertEmits(other.rotationChanged, (), ())

  def test_walls_changed(self) -> None:
    """What 'wallsChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::wallsChanged()
    self.assertEmits(one.wallsChanged, (), ())
    self.assertEmits(other.wallsChanged, (), ())

  def test_reflection_gain_changed(self) -> None:
    """What 'reflectionGainChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::reflectionGainChanged()
    self.assertEmits(one.reflectionGainChanged, (), ())
    self.assertEmits(other.reflectionGainChanged, (), ())

  def test_reverb_gain_changed(self) -> None:
    """What 'reverbGainChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::reverbGainChanged()
    self.assertEmits(one.reverbGainChanged, (), ())
    self.assertEmits(other.reverbGainChanged, (), ())

  def test_reverb_time_changed(self) -> None:
    """What 'reverbTimeChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::reverbTimeChanged()
    self.assertEmits(one.reverbTimeChanged, (), ())
    self.assertEmits(other.reverbTimeChanged, (), ())

  def test_reverb_brightness_changed(self) -> None:
    """What 'reverbBrightnessChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioRoom::reverbBrightnessChanged()
    self.assertEmits(one.reverbBrightnessChanged, (), ())
    self.assertEmits(other.reverbBrightnessChanged, (), ())
