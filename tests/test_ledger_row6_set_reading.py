"""
TestLedgerRow6SetReading tests 'setReading' of the cute QSensorBackend,
written by hand on 2026-12-14 (the ledger's row 6, Function Templates):
Qt's 'template <typename T> T *QSensorBackend::setReading(T *)' has a
ritual for each of Qt's 16 reading classes, and the cute function takes
T from the class of the reading, or as a second argument. The picking of
the ritual and what is handed to it are checked on the Python side,
through a stand-in for the C++ object that notes each ritual called. The
last test runs a backend written in Python against the real target file
of QtSensors, and is skipped, saying so, where QtSensors is not
installed or its target file has not the rituals yet: Summon makes them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import re
import sys
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

#  The words of 'Rituals._runIn' saying a ritual is not built here: its
#  part is not installed, its target file was not built, was built before
#  its ritual file last changed, or holds it between Qt's own '#if' lines
#  that do not hold here.
_NOT_BUILT = (
  "which is not installed here", "was not built here",
  "is not offered by", "between Qt's own '#if' lines",
)

#  Qt's 16 reading classes.
_READINGS = (
  'QAccelerometerReading', 'QAmbientLightReading',
  'QAmbientTemperatureReading', 'QCompassReading', 'QGyroscopeReading',
  'QHumidityReading', 'QIRProximityReading', 'QLidReading',
  'QLightReading', 'QMagnetometerReading', 'QOrientationReading',
  'QPressureReading', 'QProximityReading', 'QRotationReading',
  'QTapReading', 'QTiltReading',
)

#  What the last test holds until the process ends: the sensor, the
#  backend and the reading Qt may still read.
_KEPT = []  # type: List[Any]


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class _NotedUgly:
  """Stands for the C++ object of a QSensorBackend: notes each ritual
  called and what it was given, and gives an address back."""

  def __init__(self) -> None:
    """Nothing called yet."""
    self.calls = []  # type: List[Tuple[str, tuple]]

  def call(self, ritual: str, *args: Any) -> int:
    """Notes the call and gives the address of a reading Qt made."""
    self.calls.append((ritual, args))
    return 7777


class TestLedgerRow6SetReading(BaseTest):
  """'setReading' of QSensorBackend, by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _noted(self, call: Callable) -> Tuple[Any, list, Any]:
    """Gives what a call on a QSensorBackend gives, the rituals it
    reached with what each was handed, and the backend, through a
    '_NotedUgly'; a reading is handed over as the number 4242."""
    from cutienator.QtSensors import QSensorBackend
    backend = object.__new__(QSensorBackend)
    ugly = _NotedUgly()

    def addressOf(reading: Any) -> Any:
      """Gives 4242 for a reading, None for None."""
      return None if reading is None else 4242

    with mock.patch.object(QSensorBackend, 'uglySide',
                           new_callable=mock.PropertyMock,
                           return_value=ugly):
      with mock.patch.object(QSensorBackend, '_addressOf',
                             staticmethod(addressOf)):
        given = call(backend)
    return given, ugly.calls, backend

  def test_every_reading_class_has_its_ritual(self) -> None:
    """Each of Qt's 16 reading classes is its own T, and its ritual is
    in the sigil file and in the ritual file."""
    import cutienator.occult as occult
    import cutienator.QtSensors as QtSensors
    from cutienator.QtSensors import QSensorBackend
    folder = os.path.join(
        os.path.dirname(occult.__file__), 'rituals', 'QtSensorsRituals')
    with open(os.path.join(folder, 'q_sensor_backend.json')) as file:
      sigils = json.load(file)['sigils']
    with open(os.path.join(folder, 'q_sensor_backend.cpp')) as file:
      written = file.read()
    named = []
    for name in _READINGS:
      cuteClass = getattr(QtSensors, name)
      found, ritual = QSensorBackend._readingRitual(cuteClass)
      self.assertIs(found, cuteClass)
      self.assertIn(ritual, sigils)
      self.assertEqual(sigils[ritual], ['address', 'address', 'address'])
      self.assertIn('%s(\n' % ritual, written)
      self.assertIn('setReading<%s>(readingClass)' % name, written)
      named.append(ritual)
    self.assertEqual(len({*named}), 16)
    inFile = [name for name in sigils if 'setReadingI' in name]
    self.assertEqual({*inFile}, {*named})

  def test_a_class_built_on_a_reading_is_taken_as_it(self) -> None:
    """A class of Python built on QTiltReading is taken as
    QTiltReading: Qt makes more readings of T itself."""
    from cutienator.QtSensors import QSensorBackend, QTiltReading

    class Leaning(QTiltReading):
      """A tilt reading of a program."""

    found, ritual = QSensorBackend._readingRitual(Leaning)
    self.assertIs(found, QTiltReading)
    self.assertEqual(ritual, (
        'ritual_ZN14QSensorBackend10setReadingI12QTiltReadingEEPT_S3_'))

  def test_a_reading_handed_over(self) -> None:
    """'setReading(reading)' reaches the ritual of the class of the
    reading with its address, gives the reading back and keeps it."""
    from cutienator.QtSensors import QTapReading, QTiltReading
    reading = object.__new__(QTiltReading)
    given, calls, backend = self._noted(
        lambda backend: backend.setReading(reading))
    self.assertIs(given, reading)
    self.assertEqual(calls, [(
        'ritual_ZN14QSensorBackend10setReadingI12QTiltReadingEEPT_S3_',
        (4242,))])
    self.assertIs(backend.__kept_reading__, reading)
    given, calls, backend = self._noted(
        lambda backend: backend.setReading(reading, QTiltReading))
    self.assertIs(given, reading)
    self.assertEqual(calls[0][1], (4242,))
    self.assertIs(backend.__kept_reading__, reading)
    tap = object.__new__(QTapReading)
    given, calls, backend = self._noted(
        lambda backend: backend.setReading(tap))
    self.assertEqual(calls, [(
        'ritual_ZN14QSensorBackend10setReadingI11QTapReadingEEPT_S3_',
        (4242,))])

  def test_a_reading_qt_makes(self) -> None:
    """'setReading(None, QTiltReading)' hands the ritual of QTiltReading
    no object, and gives the cute object at the address Qt gave."""
    from cutienator.QtSensors import QTiltReading
    made = []

    def cuteAt(address: int) -> Any:
      """Notes the address a cute QTiltReading is asked for."""
      made.append(address)
      return 'the reading Qt made'

    with mock.patch.object(QTiltReading, '_cuteAt', staticmethod(cuteAt)):
      given, calls, backend = self._noted(
          lambda backend: backend.setReading(None, QTiltReading))
    self.assertEqual(given, 'the reading Qt made')
    self.assertEqual(made, [7777])
    self.assertEqual(calls, [(
        'ritual_ZN14QSensorBackend10setReadingI12QTiltReadingEEPT_S3_',
        (None,))])
    self.assertIsNone(backend.__kept_reading__)

  def test_what_is_refused(self) -> None:
    """A class that is no reading class of Qt's 16, a reading of
    another class than the T named, and no reading at all."""
    from cutienator.QtSensors import QSensorBackend, QSensorReading
    from cutienator.QtSensors import QTapReading, QTiltReading
    from worktoy.waitaminute.dispatch import DispatchException
    for wrong in (QSensorReading, int, QSensorBackend):
      with self.assertRaises(TypeException):
        QSensorBackend._readingRitual(wrong)
    reading = object.__new__(QTiltReading)
    with self.assertRaises(TypeException):
      self._noted(lambda backend: backend.setReading(reading, QTapReading))
    with self.assertRaises(TypeException):
      self._noted(lambda backend: backend.setReading(None, QSensorReading))
    with self.assertRaises(DispatchException):
      self._noted(lambda backend: backend.setReading(None))
    with self.assertRaises(DispatchException):
      self._noted(lambda backend: backend.setReading('tilt'))

  def test_a_backend_of_python_gives_its_readings(self) -> None:
    """A backend written in Python sets its reading, writes a value
    into it and tells of it; the sensor then reads that value."""
    from cutienator.QtSensors import QSensorBackend, QTiltReading
    from cutienator.QtSensors import QTiltSensor

    class Backend(QSensorBackend):
      """A backend that never starts anything."""

      def start(self) -> None:
        """Nothing to start."""

      def stop(self) -> None:
        """Nothing to stop."""

    try:
      sensor = QTiltSensor()
      backend = Backend(sensor)
      made = backend.setReading(None, QTiltReading)
    except NotImplementedError as missing:
      said = ' '.join(str(missing).split())
      found = re.search(r"'(ritual_\w+)'", said)
      if found is None or not any(words in said for words in _NOT_BUILT):
        raise
      self.skipTest('needs the ritual %s: %s' % (
        found.group(1), said[:160]))
    _KEPT.extend((sensor, backend, made))
    self.assertIsInstance(made, QTiltReading)
    self.assertEqual(backend.reading().uglySide.getAddress(),
                     made.uglySide.getAddress())
    made.setYRotation(12.5)
    backend.newReadingAvailable()
    self.assertEqual(sensor.reading().yRotation(), 12.5)
    mine = QTiltReading()
    _KEPT.append(mine)
    self.assertIs(backend.setReading(mine), mine)
    self.assertEqual(backend.reading().uglySide.getAddress(),
                     mine.uglySide.getAddress())
    mine.setXRotation(3.5)
    backend.newReadingAvailable()
    self.assertEqual(sensor.reading().xRotation(), 3.5)
