"""
TestQSpatialSound asks each function of QSpatialSound what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication, QQuaternion, QVector3D
from cutienator.QtSpatialAudio import QAudioEngine, QSpatialSound

from tests.charon_test import CharonTest


class TestQSpatialSound(CharonTest):
  """The functions of QSpatialSound."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSpatialSound(QAudioEngine())
    self.other = QSpatialSound(QAudioEngine())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSpatialSound::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSpatialSound.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSpatialSound.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSpatialSound.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSpatialSound.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSpatialSound::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl QSpatialSound::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_loops(self) -> None:
    """What 'loops' answers."""
    one, other = self.one, self.other
    #  int QSpatialSound::loops() const
    self.assertAnswer(one.loops(), 1)
    self.assertAnswer(other.loops(), 1)

  def test_auto_play(self) -> None:
    """What 'autoPlay' answers."""
    one, other = self.one, self.other
    #  bool QSpatialSound::autoPlay() const
    self.assertAnswer(one.autoPlay(), True)
    self.assertAnswer(other.autoPlay(), True)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QVector3D QSpatialSound::position() const
    self.assertAnswer(one.position(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.position(), QVector3D(0.0, 0.0, 0.0))

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  QQuaternion QSpatialSound::rotation() const
    self.assertAnswer(one.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.0, 0.0, 0.0))

  def test_volume(self) -> None:
    """What 'volume' answers."""
    one, other = self.one, self.other
    #  float QSpatialSound::volume() const
    self.assertAnswer(one.volume(), 1.0)
    self.assertAnswer(other.volume(), 1.0)

  def test_distance_model(self) -> None:
    """What 'distanceModel' answers."""
    one, other = self.one, self.other
    #  DistanceModel QSpatialSound::distanceModel() const
    self.assertAnswer(
        one.distanceModel(), QSpatialSound.DistanceModel.Logarithmic)
    self.assertAnswer(
        other.distanceModel(), QSpatialSound.DistanceModel.Logarithmic)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  float QSpatialSound::size() const
    self.assertAnswer(one.size(), 10.0)
    self.assertAnswer(other.size(), 10.0)

  def test_distance_cutoff(self) -> None:
    """What 'distanceCutoff' answers."""
    one, other = self.one, self.other
    #  float QSpatialSound::distanceCutoff() const
    self.assertAnswer(one.distanceCutoff(), 5000.0)
    self.assertAnswer(other.distanceCutoff(), 5000.0)

  def test_manual_attenuation(self) -> None:
    """What 'manualAttenuation' answers."""
    one, other = self.one, self.other
    #  float QSpatialSound::manualAttenuation() const
    self.assertAnswer(one.manualAttenuation(), 0.0)
    self.assertAnswer(other.manualAttenuation(), 0.0)

  def test_occlusion_intensity(self) -> None:
    """What 'occlusionIntensity' answers."""
    one, other = self.one, self.other
    #  float QSpatialSound::occlusionIntensity() const
    self.assertAnswer(one.occlusionIntensity(), 0.0)
    self.assertAnswer(other.occlusionIntensity(), 0.0)

  def test_directivity(self) -> None:
    """What 'directivity' answers."""
    one, other = self.one, self.other
    #  float QSpatialSound::directivity() const
    self.assertAnswer(one.directivity(), 0.0)
    self.assertAnswer(other.directivity(), 0.0)

  def test_directivity_order(self) -> None:
    """What 'directivityOrder' answers."""
    one, other = self.one, self.other
    #  float QSpatialSound::directivityOrder() const
    self.assertAnswer(one.directivityOrder(), 1.0)
    self.assertAnswer(other.directivityOrder(), 1.0)

  def test_near_field_gain(self) -> None:
    """What 'nearFieldGain' answers."""
    one, other = self.one, self.other
    #  float QSpatialSound::nearFieldGain() const
    self.assertAnswer(one.nearFieldGain(), 0.0)
    self.assertAnswer(other.nearFieldGain(), 0.0)

  def test_engine(self) -> None:
    """What 'engine' answers."""
    one, other = self.one, self.other
    #  QAudioEngine *QSpatialSound::engine() const
    self.assertIs(type(one.engine()), QAudioEngine)
    self.assertIs(type(other.engine()), QAudioEngine)

  def test_set_loops(self) -> None:
    """What 'setLoops' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setLoops(int loops)
    one.setLoops(2)
    self.assertAnswer(one.loops(), 2)
    other.setLoops(3)
    self.assertAnswer(other.loops(), 3)

  def test_set_auto_play(self) -> None:
    """What 'setAutoPlay' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setAutoPlay(bool autoPlay)
    one.setAutoPlay(True)
    other.setAutoPlay(False)
    self.assertAnswer(other.autoPlay(), False)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setPosition(QVector3D pos)
    one.setPosition(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.position(), QVector3D(1.5, -2.0, 0.5))
    other.setPosition(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.position(), QVector3D(0.25, 3.0, 1.0))

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setRotation(const QQuaternion &q)
    one.setRotation(QQuaternion(0.5, 0.5, -0.5, 0.5))
    self.assertAnswer(one.rotation(), QQuaternion(0.5, 0.5, -0.5, 0.5))
    other.setRotation(QQuaternion(1.0, 0.25, 2.0, -0.75))
    self.assertAnswer(other.rotation(), QQuaternion(1.0, 0.25, 2.0, -0.75))

  def test_set_volume(self) -> None:
    """What 'setVolume' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setVolume(float volume)
    one.setVolume(1.5)
    self.assertAnswer(one.volume(), 1.5)
    other.setVolume(0.25)
    self.assertAnswer(other.volume(), 0.25)

  def test_set_distance_model(self) -> None:
    """What 'setDistanceModel' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setDistanceModel(DistanceModel model)
    one.setDistanceModel(QSpatialSound.DistanceModel.Linear)
    self.assertAnswer(
        one.distanceModel(), QSpatialSound.DistanceModel.Linear)
    other.setDistanceModel(QSpatialSound.DistanceModel.ManualAttenuation)
    self.assertAnswer(
        other.distanceModel(), QSpatialSound.DistanceModel.ManualAttenuation)

  def test_set_size(self) -> None:
    """What 'setSize' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setSize(float size)
    one.setSize(1.5)
    self.assertAnswer(one.size(), 1.5)
    other.setSize(0.25)
    self.assertAnswer(other.size(), 0.25)

  def test_set_distance_cutoff(self) -> None:
    """What 'setDistanceCutoff' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setDistanceCutoff(float cutoff)
    one.setDistanceCutoff(1.5)
    self.assertAnswer(one.distanceCutoff(), 1.5)
    other.setDistanceCutoff(0.25)
    self.assertAnswer(other.distanceCutoff(), 0.25)

  def test_set_manual_attenuation(self) -> None:
    """What 'setManualAttenuation' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setManualAttenuation(float attenuation)
    one.setManualAttenuation(1.5)
    self.assertAnswer(one.manualAttenuation(), 1.5)
    other.setManualAttenuation(0.25)
    self.assertAnswer(other.manualAttenuation(), 0.25)

  def test_set_occlusion_intensity(self) -> None:
    """What 'setOcclusionIntensity' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setOcclusionIntensity(float occlusion)
    one.setOcclusionIntensity(1.5)
    self.assertAnswer(one.occlusionIntensity(), 1.5)
    other.setOcclusionIntensity(0.25)
    self.assertAnswer(other.occlusionIntensity(), 0.25)

  def test_set_directivity(self) -> None:
    """What 'setDirectivity' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setDirectivity(float alpha)
    one.setDirectivity(1.5)
    self.assertAnswer(one.directivity(), 1.0)
    other.setDirectivity(0.25)
    self.assertAnswer(other.directivity(), 0.25)

  def test_set_directivity_order(self) -> None:
    """What 'setDirectivityOrder' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setDirectivityOrder(float alpha)
    one.setDirectivityOrder(1.5)
    self.assertAnswer(one.directivityOrder(), 1.5)
    other.setDirectivityOrder(0.25)

  def test_set_near_field_gain(self) -> None:
    """What 'setNearFieldGain' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::setNearFieldGain(float gain)
    one.setNearFieldGain(1.5)
    self.assertAnswer(one.nearFieldGain(), 1.0)
    other.setNearFieldGain(0.25)
    self.assertAnswer(other.nearFieldGain(), 0.25)

  def test_made(self) -> None:
    """What a new QSpatialSound answers."""
    #  QSpatialSound::QSpatialSound(QAudioEngine *engine)
    engine3 = QAudioEngine()
    made = QSpatialSound(engine3)
    engine4 = QAudioEngine()
    made = QSpatialSound(engine4)

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::sourceChanged()
    self.assertEmits(one.sourceChanged, (), ())
    self.assertEmits(other.sourceChanged, (), ())

  def test_loops_changed(self) -> None:
    """What 'loopsChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::loopsChanged()
    self.assertEmits(one.loopsChanged, (), ())
    self.assertEmits(other.loopsChanged, (), ())

  def test_auto_play_changed(self) -> None:
    """What 'autoPlayChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::autoPlayChanged()
    self.assertEmits(one.autoPlayChanged, (), ())
    self.assertEmits(other.autoPlayChanged, (), ())

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::positionChanged()
    self.assertEmits(one.positionChanged, (), ())
    self.assertEmits(other.positionChanged, (), ())

  def test_rotation_changed(self) -> None:
    """What 'rotationChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::rotationChanged()
    self.assertEmits(one.rotationChanged, (), ())
    self.assertEmits(other.rotationChanged, (), ())

  def test_volume_changed(self) -> None:
    """What 'volumeChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::volumeChanged()
    self.assertEmits(one.volumeChanged, (), ())
    self.assertEmits(other.volumeChanged, (), ())

  def test_distance_model_changed(self) -> None:
    """What 'distanceModelChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::distanceModelChanged()
    self.assertEmits(one.distanceModelChanged, (), ())
    self.assertEmits(other.distanceModelChanged, (), ())

  def test_size_changed(self) -> None:
    """What 'sizeChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::sizeChanged()
    self.assertEmits(one.sizeChanged, (), ())
    self.assertEmits(other.sizeChanged, (), ())

  def test_distance_cutoff_changed(self) -> None:
    """What 'distanceCutoffChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::distanceCutoffChanged()
    self.assertEmits(one.distanceCutoffChanged, (), ())
    self.assertEmits(other.distanceCutoffChanged, (), ())

  def test_manual_attenuation_changed(self) -> None:
    """What 'manualAttenuationChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::manualAttenuationChanged()
    self.assertEmits(one.manualAttenuationChanged, (), ())
    self.assertEmits(other.manualAttenuationChanged, (), ())

  def test_occlusion_intensity_changed(self) -> None:
    """What 'occlusionIntensityChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::occlusionIntensityChanged()
    self.assertEmits(one.occlusionIntensityChanged, (), ())
    self.assertEmits(other.occlusionIntensityChanged, (), ())

  def test_directivity_changed(self) -> None:
    """What 'directivityChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::directivityChanged()
    self.assertEmits(one.directivityChanged, (), ())
    self.assertEmits(other.directivityChanged, (), ())

  def test_directivity_order_changed(self) -> None:
    """What 'directivityOrderChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::directivityOrderChanged()
    self.assertEmits(one.directivityOrderChanged, (), ())
    self.assertEmits(other.directivityOrderChanged, (), ())

  def test_near_field_gain_changed(self) -> None:
    """What 'nearFieldGainChanged' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::nearFieldGainChanged()
    self.assertEmits(one.nearFieldGainChanged, (), ())
    self.assertEmits(other.nearFieldGainChanged, (), ())

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void QSpatialSound::stop()
    one.stop()
    other.stop()
