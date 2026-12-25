"""
TestQSensor asks each function of QSensor what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QObject
from cutienator.QtSensors import QSensor

from tests.charon_test import CharonTest


class TestQSensor(CharonTest):
  """The functions of QSensor."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSensor(QByteArray(b'Hello World'))
    self.other = QSensor(QByteArray(b'abcdefgh'))

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSensor::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSensor.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSensor.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSensor.tr('Hello World'), 'Hello World')
    self.assertAnswer(QSensor.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_sensor_types(self) -> None:
    """What 'sensorTypes' answers."""
    #  QList<QByteArray> QSensor::sensorTypes()
    self.assertAnswer(QSensor.sensorTypes(), QList[QByteArray]([]))

  def test_sensors_for_type(self) -> None:
    """What 'sensorsForType' answers."""
    #  QList<QByteArray> QSensor::sensorsForType(const QByteArray &type)
    self.assertAnswer(
        QSensor.sensorsForType(QByteArray(b'Hello World')),
        QList[QByteArray]([]))
    self.assertAnswer(
        QSensor.sensorsForType(QByteArray(b'abcdefgh')),
        QList[QByteArray]([]))

  def test_default_sensor_for_type(self) -> None:
    """What 'defaultSensorForType' answers."""
    #  QByteArray QSensor::defaultSensorForType(const QByteArray &type)
    self.assertAnswer(
        QSensor.defaultSensorForType(QByteArray(b'Hello World')),
        QByteArray(b''))
    self.assertAnswer(
        QSensor.defaultSensorForType(QByteArray(b'abcdefgh')),
        QByteArray(b''))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSensor::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_identifier(self) -> None:
    """What 'identifier' answers."""
    one, other = self.one, self.other
    #  QByteArray QSensor::identifier() const
    self.assertAnswer(one.identifier(), QByteArray(b''))
    self.assertAnswer(other.identifier(), QByteArray(b''))

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QByteArray QSensor::type() const
    self.assertAnswer(one.type(), QByteArray(b'Hello World'))
    self.assertAnswer(other.type(), QByteArray(b'abcdefgh'))

  def test_is_connected_to_backend(self) -> None:
    """What 'isConnectedToBackend' answers."""
    one, other = self.one, self.other
    #  bool QSensor::isConnectedToBackend() const
    self.assertAnswer(one.isConnectedToBackend(), False)
    self.assertAnswer(other.isConnectedToBackend(), False)

  def test_is_busy(self) -> None:
    """What 'isBusy' answers."""
    one, other = self.one, self.other
    #  bool QSensor::isBusy() const
    self.assertAnswer(one.isBusy(), False)
    self.assertAnswer(other.isBusy(), False)

  def test_is_active(self) -> None:
    """What 'isActive' answers."""
    one, other = self.one, self.other
    #  bool QSensor::isActive() const
    self.assertAnswer(one.isActive(), False)
    self.assertAnswer(other.isActive(), False)

  def test_is_always_on(self) -> None:
    """What 'isAlwaysOn' answers."""
    one, other = self.one, self.other
    #  bool QSensor::isAlwaysOn() const
    self.assertAnswer(one.isAlwaysOn(), False)
    self.assertAnswer(other.isAlwaysOn(), False)

  def test_skip_duplicates(self) -> None:
    """What 'skipDuplicates' answers."""
    one, other = self.one, self.other
    #  bool QSensor::skipDuplicates() const
    self.assertAnswer(one.skipDuplicates(), False)
    self.assertAnswer(other.skipDuplicates(), False)

  def test_data_rate(self) -> None:
    """What 'dataRate' answers."""
    one, other = self.one, self.other
    #  int QSensor::dataRate() const
    self.assertAnswer(one.dataRate(), 0)
    self.assertAnswer(other.dataRate(), 0)

  def test_output_ranges(self) -> None:
    """What 'outputRanges' answers."""
    one, other = self.one, self.other
    #  qoutputrangelist QSensor::outputRanges() const
    self.assertEqual(len(one.outputRanges()), 0)
    self.assertEqual(len(other.outputRanges()), 0)

  def test_output_range(self) -> None:
    """What 'outputRange' answers."""
    one, other = self.one, self.other
    #  int QSensor::outputRange() const
    self.assertAnswer(one.outputRange(), -1)
    self.assertAnswer(other.outputRange(), -1)

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QString QSensor::description() const
    self.assertAnswer(one.description(), '')
    self.assertAnswer(other.description(), '')

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  int QSensor::error() const
    self.assertAnswer(one.error(), 0)
    self.assertAnswer(other.error(), 0)

  def test_filters(self) -> None:
    """What 'filters' answers."""
    one, other = self.one, self.other
    #  QList<QSensorFilter *> QSensor::filters() const
    self.assertEqual(len(one.filters()), 0)
    self.assertEqual(len(other.filters()), 0)

  def test_reading(self) -> None:
    """What 'reading' answers."""
    one, other = self.one, self.other
    #  QSensorReading *QSensor::reading() const
    self.assertIsNone(one.reading())
    self.assertIsNone(other.reading())

  def test_is_feature_supported(self) -> None:
    """What 'isFeatureSupported' answers."""
    one, other = self.one, self.other
    #  bool QSensor::isFeatureSupported(Feature feature) const
    self.assertAnswer(
        one.isFeatureSupported(QSensor.Feature.AlwaysOn), False)
    self.assertAnswer(
        other.isFeatureSupported(QSensor.Feature.Reserved), False)
    self.assertAnswer(
        one.isFeatureSupported(QSensor.Feature.SkipDuplicates), False)
    self.assertAnswer(
        other.isFeatureSupported(QSensor.Feature.FieldOfView), False)

  def test_axes_orientation_mode(self) -> None:
    """What 'axesOrientationMode' answers."""
    one, other = self.one, self.other
    #  AxesOrientationMode QSensor::axesOrientationMode() const
    self.assertAnswer(
        one.axesOrientationMode(),
        QSensor.AxesOrientationMode.FixedOrientation)
    self.assertAnswer(
        other.axesOrientationMode(),
        QSensor.AxesOrientationMode.FixedOrientation)

  def test_current_orientation(self) -> None:
    """What 'currentOrientation' answers."""
    one, other = self.one, self.other
    #  int QSensor::currentOrientation() const
    self.assertAnswer(one.currentOrientation(), 0)
    self.assertAnswer(other.currentOrientation(), 0)

  def test_user_orientation(self) -> None:
    """What 'userOrientation' answers."""
    one, other = self.one, self.other
    #  int QSensor::userOrientation() const
    self.assertAnswer(one.userOrientation(), 0)
    self.assertAnswer(other.userOrientation(), 0)

  def test_max_buffer_size(self) -> None:
    """What 'maxBufferSize' answers."""
    one, other = self.one, self.other
    #  int QSensor::maxBufferSize() const
    self.assertAnswer(one.maxBufferSize(), 1)
    self.assertAnswer(other.maxBufferSize(), 1)

  def test_efficient_buffer_size(self) -> None:
    """What 'efficientBufferSize' answers."""
    one, other = self.one, self.other
    #  int QSensor::efficientBufferSize() const
    self.assertAnswer(one.efficientBufferSize(), 1)
    self.assertAnswer(other.efficientBufferSize(), 1)

  def test_buffer_size(self) -> None:
    """What 'bufferSize' answers."""
    one, other = self.one, self.other
    #  int QSensor::bufferSize() const
    self.assertAnswer(one.bufferSize(), 1)
    self.assertAnswer(other.bufferSize(), 1)

  def test_backend(self) -> None:
    """What 'backend' answers."""
    one, other = self.one, self.other
    #  QSensorBackend *QSensor::backend() const
    self.assertIsNone(one.backend())
    self.assertIsNone(other.backend())

  def test_set_identifier(self) -> None:
    """What 'setIdentifier' answers."""
    one, other = self.one, self.other
    #  void QSensor::setIdentifier(const QByteArray &identifier)
    one.setIdentifier(QByteArray(b'Hello World'))
    self.assertAnswer(one.identifier(), QByteArray(b'Hello World'))
    other.setIdentifier(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.identifier(), QByteArray(b'abcdefgh'))

  def test_set_active(self) -> None:
    """What 'setActive' answers."""
    one, other = self.one, self.other
    #  void QSensor::setActive(bool active)
    one.setActive(True)
    other.setActive(False)

  def test_set_always_on(self) -> None:
    """What 'setAlwaysOn' answers."""
    one, other = self.one, self.other
    #  void QSensor::setAlwaysOn(bool alwaysOn)
    one.setAlwaysOn(True)
    self.assertAnswer(one.isAlwaysOn(), True)
    other.setAlwaysOn(False)

  def test_set_skip_duplicates(self) -> None:
    """What 'setSkipDuplicates' answers."""
    one, other = self.one, self.other
    #  void QSensor::setSkipDuplicates(bool skipDuplicates)
    one.setSkipDuplicates(True)
    self.assertAnswer(one.skipDuplicates(), True)
    other.setSkipDuplicates(False)

  def test_set_data_rate(self) -> None:
    """What 'setDataRate' answers."""
    one, other = self.one, self.other
    #  void QSensor::setDataRate(int rate)
    one.setDataRate(2)
    self.assertAnswer(one.dataRate(), 2)
    other.setDataRate(3)
    self.assertAnswer(other.dataRate(), 3)

  def test_set_output_range(self) -> None:
    """What 'setOutputRange' answers."""
    one, other = self.one, self.other
    #  void QSensor::setOutputRange(int index)
    one.setOutputRange(2)
    self.assertAnswer(one.outputRange(), 2)
    other.setOutputRange(3)
    self.assertAnswer(other.outputRange(), 3)

  def test_set_axes_orientation_mode(self) -> None:
    """What 'setAxesOrientationMode' answers."""
    one, other = self.one, self.other
    #  void QSensor::setAxesOrientationMode(AxesOrientationMode
    #      axesOrientationMode)
    one.setAxesOrientationMode(
        QSensor.AxesOrientationMode.AutomaticOrientation)
    self.assertAnswer(
        one.axesOrientationMode(),
        QSensor.AxesOrientationMode.AutomaticOrientation)
    other.setAxesOrientationMode(QSensor.AxesOrientationMode.UserOrientation)
    self.assertAnswer(
        other.axesOrientationMode(),
        QSensor.AxesOrientationMode.UserOrientation)

  def test_set_current_orientation(self) -> None:
    """What 'setCurrentOrientation' answers."""
    one, other = self.one, self.other
    #  void QSensor::setCurrentOrientation(int currentOrientation)
    one.setCurrentOrientation(2)
    self.assertAnswer(one.currentOrientation(), 2)
    other.setCurrentOrientation(3)
    self.assertAnswer(other.currentOrientation(), 3)

  def test_set_user_orientation(self) -> None:
    """What 'setUserOrientation' answers."""
    one, other = self.one, self.other
    #  void QSensor::setUserOrientation(int userOrientation)
    one.setUserOrientation(2)
    self.assertAnswer(one.userOrientation(), 2)
    other.setUserOrientation(3)
    self.assertAnswer(other.userOrientation(), 3)

  def test_set_max_buffer_size(self) -> None:
    """What 'setMaxBufferSize' answers."""
    one, other = self.one, self.other
    #  void QSensor::setMaxBufferSize(int maxBufferSize)
    one.setMaxBufferSize(2)
    self.assertAnswer(one.maxBufferSize(), 2)
    other.setMaxBufferSize(3)
    self.assertAnswer(other.maxBufferSize(), 3)

  def test_set_efficient_buffer_size(self) -> None:
    """What 'setEfficientBufferSize' answers."""
    one, other = self.one, self.other
    #  void QSensor::setEfficientBufferSize(int efficientBufferSize)
    one.setEfficientBufferSize(2)
    self.assertAnswer(one.efficientBufferSize(), 2)
    other.setEfficientBufferSize(3)
    self.assertAnswer(other.efficientBufferSize(), 3)

  def test_set_buffer_size(self) -> None:
    """What 'setBufferSize' answers."""
    one, other = self.one, self.other
    #  void QSensor::setBufferSize(int bufferSize)
    one.setBufferSize(2)
    self.assertAnswer(one.bufferSize(), 2)
    other.setBufferSize(3)
    self.assertAnswer(other.bufferSize(), 3)

  def test_made(self) -> None:
    """What a new QSensor answers."""
    #  QSensor::QSensor(const QByteArray &type, QObject *parent)
    parent = QObject()
    made = QSensor(QByteArray(b'Hello World'), parent)
    parent2 = QObject()
    made = QSensor(QByteArray(b'abcdefgh'), parent2)
    self.assertAnswer(made.type(), QByteArray(b'abcdefgh'))
    made = QSensor(QByteArray(b'Hello World'))

  def test_connect_to_backend(self) -> None:
    """What 'connectToBackend' answers."""
    one, other = self.one, self.other
    #  bool QSensor::connectToBackend()
    self.assertAnswer(one.connectToBackend(), False)
    self.assertAnswer(other.connectToBackend(), False)

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  bool QSensor::start()
    self.assertAnswer(one.start(), False)
    self.assertAnswer(other.start(), False)

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void QSensor::stop()
    one.stop()
    other.stop()

  def test_busy_changed(self) -> None:
    """What 'busyChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::busyChanged()
    self.assertEmits(one.busyChanged, (), ())
    self.assertEmits(other.busyChanged, (), ())

  def test_active_changed(self) -> None:
    """What 'activeChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::activeChanged()
    self.assertEmits(one.activeChanged, (), ())
    self.assertEmits(other.activeChanged, (), ())

  def test_reading_changed(self) -> None:
    """What 'readingChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::readingChanged()
    self.assertEmits(one.readingChanged, (), ())
    self.assertEmits(other.readingChanged, (), ())

  def test_sensor_error(self) -> None:
    """What 'sensorError' answers."""
    one, other = self.one, self.other
    #  void QSensor::sensorError(int error)
    self.assertEmits(one.sensorError, (2,), (2,))
    self.assertEmits(other.sensorError, (3,), (3,))

  def test_available_sensors_changed(self) -> None:
    """What 'availableSensorsChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::availableSensorsChanged()
    self.assertEmits(one.availableSensorsChanged, (), ())
    self.assertEmits(other.availableSensorsChanged, (), ())

  def test_always_on_changed(self) -> None:
    """What 'alwaysOnChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::alwaysOnChanged()
    self.assertEmits(one.alwaysOnChanged, (), ())
    self.assertEmits(other.alwaysOnChanged, (), ())

  def test_data_rate_changed(self) -> None:
    """What 'dataRateChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::dataRateChanged()
    self.assertEmits(one.dataRateChanged, (), ())
    self.assertEmits(other.dataRateChanged, (), ())

  def test_skip_duplicates_changed(self) -> None:
    """What 'skipDuplicatesChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::skipDuplicatesChanged(bool skipDuplicates)
    self.assertEmits(one.skipDuplicatesChanged, (True,), (True,))
    self.assertEmits(other.skipDuplicatesChanged, (False,), (False,))

  def test_axes_orientation_mode_changed(self) -> None:
    """What 'axesOrientationModeChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::axesOrientationModeChanged(AxesOrientationMode
    #      axesOrientationMode)
    self.assertEmits(
        one.axesOrientationModeChanged,
        (QSensor.AxesOrientationMode.AutomaticOrientation,),
        (QSensor.AxesOrientationMode.AutomaticOrientation,))
    self.assertEmits(
        other.axesOrientationModeChanged,
        (QSensor.AxesOrientationMode.UserOrientation,),
        (QSensor.AxesOrientationMode.UserOrientation,))

  def test_current_orientation_changed(self) -> None:
    """What 'currentOrientationChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::currentOrientationChanged(int currentOrientation)
    self.assertEmits(one.currentOrientationChanged, (2,), (2,))
    self.assertEmits(other.currentOrientationChanged, (3,), (3,))

  def test_user_orientation_changed(self) -> None:
    """What 'userOrientationChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::userOrientationChanged(int userOrientation)
    self.assertEmits(one.userOrientationChanged, (2,), (2,))
    self.assertEmits(other.userOrientationChanged, (3,), (3,))

  def test_max_buffer_size_changed(self) -> None:
    """What 'maxBufferSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::maxBufferSizeChanged(int maxBufferSize)
    self.assertEmits(one.maxBufferSizeChanged, (2,), (2,))
    self.assertEmits(other.maxBufferSizeChanged, (3,), (3,))

  def test_efficient_buffer_size_changed(self) -> None:
    """What 'efficientBufferSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::efficientBufferSizeChanged(int efficientBufferSize)
    self.assertEmits(one.efficientBufferSizeChanged, (2,), (2,))
    self.assertEmits(other.efficientBufferSizeChanged, (3,), (3,))

  def test_buffer_size_changed(self) -> None:
    """What 'bufferSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::bufferSizeChanged(int bufferSize)
    self.assertEmits(one.bufferSizeChanged, (2,), (2,))
    self.assertEmits(other.bufferSizeChanged, (3,), (3,))

  def test_identifier_changed(self) -> None:
    """What 'identifierChanged' answers."""
    one, other = self.one, self.other
    #  void QSensor::identifierChanged()
    self.assertEmits(one.identifierChanged, (), ())
    self.assertEmits(other.identifierChanged, (), ())

  def test_available_data_rates(self) -> None:
    """What 'availableDataRates' answers."""
    one, other = self.one, self.other
    #  qrangelist QSensor::availableDataRates() const
    self.assertAnswer(one.availableDataRates(), [])
    self.assertAnswer(other.availableDataRates(), [])
