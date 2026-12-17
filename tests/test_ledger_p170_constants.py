"""
TestLedgerP170Constants tests the constants Qt declares in a class or a
namespace, as 'QOperatingSystemVersion.Windows10', 'QDeadlineTimer.Forever'
and 'QColorConstants.Red', which were missing until 2026-12-17 (the ledger's
P170), and that a connection to a database asked for with no application is
refused (P171), where it ended the program. The values are what a program in
C++ printed, with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import os
import subprocess
import sys
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.work_test import BaseTest

import cutienator
from cutienator.QtCore import QByteArray, QDate, QDeadlineTimer, QLocale
from cutienator.QtCore import QOperatingSystemVersion, QTimeZone, Qt
from cutienator.QtCore import QOperatingSystemVersionBase
from cutienator.QtGui import QBrush, QColor, QColorConstants, QPen
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple

#  The package, the class, the constant and its value.
PLAIN = (
    ('QtCore', 'QLocale', 'DefaultTwoDigitBaseYear', 1900),
    ('QtCore', 'QTimeZone', 'MinUtcOffsetSecs', -57600),
    ('QtCore', 'QTimeZone', 'MaxUtcOffsetSecs', 57600),
    ('QtCore', 'QMessageLogContext', 'CurrentVersion', 2),
    ('QtCore', 'QPluginMetaData', 'CurrentMetaDataVersion', 1),
    ('QtMultimedia', 'QAudioFormat', 'NChannelPositions', 25),
    ('QtGui', 'QVulkanWindow', 'MAX_CONCURRENT_FRAME_COUNT', 3),
    ('QtSerialBus', 'QModbusPdu', 'ExceptionByte', 128),
    ('QtSpatialAudio', 'QAudioEngine', 'DistanceScaleCentimeter', 1.0),
    ('QtSpatialAudio', 'QAudioEngine', 'DistanceScaleMeter', 100.0),
    ('QtNetwork', 'QNetworkRequest', 'DefaultTransferTimeout', 30000),
    ('QtNetwork', 'QSslConfiguration', 'ALPNProtocolHTTP2', b'h2'),
    ('QtNetwork', 'QSslConfiguration', 'NextProtocolHttp1_1', b'http/1.1'),
    ('QtSql', 'QSqlDatabase', 'defaultConnection',
     'qt_sql_default_connection'),
    ('QtSql', 'QSqlDatabaseDefaultConnectionName', 'defaultConnection',
     'qt_sql_default_connection'),
    ('QtLocation', 'QPlaceAttribute', 'OpeningHours', 'openingHours'),
    ('QtLocation', 'QPlaceAttribute', 'Payment', 'payment'),
    ('QtLocation', 'QPlaceAttribute', 'Provider', 'x_provider'),
    ('QtLocation', 'QPlaceContactDetail', 'Phone', 'phone'),
    ('QtLocation', 'QPlaceContactDetail', 'Email', 'email'),
    ('QtLocation', 'QPlaceContactDetail', 'Website', 'website'),
    ('QtLocation', 'QPlaceContactDetail', 'Fax', 'fax'),
    ('QtLocation', 'QPlaceIcon', 'SingleUrl', 'singleUrl'),
    ('QtLocation', 'QPlaceMatchRequest', 'AlternativeId', 'alternativeId'),
    ('QtPositioning', 'QNmeaSatelliteInfoSource', 'SimulationUpdateInterval',
     'nmea.satellite_info_simulation_interval'),
    ('QtCore5Compat', 'QXmlInputSource', 'EndOfData', chr(65534)),
    ('QtCore5Compat', 'QXmlInputSource', 'EndOfDocument', chr(65535)),
)
#  The classes of QtSensors that name their kind of sensor.
SENSORS = (
    'QAccelerometer', 'QAmbientLightSensor', 'QAmbientTemperatureSensor',
    'QCompass', 'QGyroscope', 'QHumiditySensor', 'QIRProximitySensor',
    'QLidSensor', 'QLightSensor', 'QMagnetometer', 'QOrientationSensor',
    'QPressureSensor', 'QProximitySensor', 'QRotationSensor', 'QTapSensor',
    'QTiltSensor')
#  The versions of each system, each newer than the one before it.
WINDOWS = (
    'Windows7', 'Windows8', 'Windows8_1', 'Windows10_1809', 'Windows10_1903',
    'Windows10_1909', 'Windows10_2004', 'Windows10_20H2', 'Windows10_21H1',
    'Windows10_21H2', 'Windows10_22H2', 'Windows11', 'Windows11_22H2',
    'Windows11_23H2', 'Windows11_24H2', 'Windows11_25H2')
MACOS = (
    'OSXMavericks', 'OSXYosemite', 'OSXElCapitan', 'MacOSSierra',
    'MacOSHighSierra', 'MacOSMojave', 'MacOSCatalina', 'MacOSBigSur',
    'MacOSMonterey', 'MacOSVentura', 'MacOSSonoma', 'MacOSSequoia',
    'MacOSTahoe', 'MacOSGoldenGate')
ANDROID = (
    'AndroidJellyBean', 'AndroidJellyBean_MR1', 'AndroidJellyBean_MR2',
    'AndroidKitKat', 'AndroidLollipop', 'AndroidLollipop_MR1',
    'AndroidMarshmallow', 'AndroidNougat', 'AndroidNougat_MR1',
    'AndroidOreo', 'AndroidOreo_MR1', 'AndroidPie', 'Android10', 'Android11',
    'Android12', 'Android13', 'Android14')
#  A program that asks for a connection with no application, then with one.
NO_APPLICATION = """
from cutienator.QtCore import QCoreApplication
from cutienator.QtSql import QSqlDatabase
for call in (
    lambda: QSqlDatabase.addDatabase('QSQLITE'),
    lambda: QSqlDatabase.addDatabase('QSQLITE', 'other').connectionName(),
    lambda: QSqlDatabase.cloneDatabase(QSqlDatabase(), 'third')):
  try:
    call()
  except RuntimeError as error:
    print('refused', str(error).split()[0])
print(QSqlDatabase.database().isValid(), len(QSqlDatabase.drivers()))
app = QCoreApplication([])
print('name', QSqlDatabase.addDatabase('QSQLITE').connectionName())
"""


def _need(partName: str) -> None:
  """Skips the test where Qt lacks a package here."""
  if partName not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % partName)


class TestLedgerP170Constants(BaseTest):
  """
  TestLedgerP170Constants asks for each constant and uses them as a program
  does.
  """

  def test_plain(self) -> None:
    """Each number and text is the one Qt has, of the type Python has."""
    for part, cute, name, value in PLAIN:
      with self.subTest(constant='%s.%s' % (cute, name)):
        owner = getattr(
            importlib.import_module('cutienator.%s' % part), cute)
        held = getattr(owner, name)
        self.assertEqual(held, value)
        self.assertIs(type(held), type(value))

  def test_sensors(self) -> None:
    """Each sensor has its own name, as a QByteArray is taken."""
    QtSensors = importlib.import_module('cutienator.QtSensors')
    for name in SENSORS:
      with self.subTest(sensor=name):
        held = getattr(QtSensors, name).sensorType
        self.assertEqual(held, name.encode())
        self.assertEqual(QByteArray(held), held)

  def test_versions_in_order(self) -> None:
    """Each version of a system is newer than the one before it."""
    for names in (WINDOWS, MACOS, ANDROID):
      versions = [getattr(QOperatingSystemVersion, name) for name in names]
      for older, newer, name in zip(versions, versions[1:], names[1:]):
        with self.subTest(version=name):
          self.assertTrue(older < newer)
          self.assertTrue(newer >= older)
          self.assertFalse(older >= newer)

  def test_version_numbers(self) -> None:
    """The numbers are Qt's, and the older ones are of the class itself, the
    newer ones of the class it is built on, as in C++."""
    for name, cute, numbers in (
        ('Windows10', QOperatingSystemVersion, (10, -1, -1)),
        ('MacOSBigSur', QOperatingSystemVersion, (11, -1, -1)),
        ('Android11', QOperatingSystemVersion, (11, 0, -1)),
        ('Windows11', QOperatingSystemVersionBase, (10, 0, 22000)),
        ('Windows11_21H2', QOperatingSystemVersionBase, (10, 0, 22000)),
        ('Windows11_25H2', QOperatingSystemVersionBase, (10, 0, 26200)),
        ('Android12L', QOperatingSystemVersionBase, (12, 0, -1)),
        ('MacOSTahoe', QOperatingSystemVersionBase, (26, -1, -1))):
      with self.subTest(version=name):
        held = getattr(QOperatingSystemVersion, name)
        self.assertIs(type(held), cute)
        self.assertEqual(numbers, (
            held.majorVersion(), held.minorVersion(), held.microVersion()))

  def test_versions_compared(self) -> None:
    """A version a program makes is compared with a constant; two systems
    are neither older nor newer than each other, as in C++."""
    System = QOperatingSystemVersion
    Windows = System.OSType.Windows
    self.assertTrue(System(Windows, 10, 0, 22000) >= System.Windows11)
    self.assertFalse(System(Windows, 10, 0, 19045) >= System.Windows11)
    self.assertTrue(System(Windows, 10) >= System.Windows10)
    self.assertTrue(System(System.Windows11) >= System.Windows11)
    self.assertFalse(System.Windows11 < System.Android13)
    self.assertFalse(System.Windows11 >= System.Android13)
    current = System.current()
    for name, system in (
        ('Windows7', Windows), ('OSXMavericks', System.OSType.MacOS)):
      newer = current >= getattr(System, name)
      self.assertEqual(newer, current.type() is system)

  def test_deadline_and_time_zone(self) -> None:
    """The constants are taken where Qt takes them."""
    self.assertIs(
        QDeadlineTimer.Forever, QDeadlineTimer.ForeverConstant.Forever)
    self.assertTrue(QDeadlineTimer(QDeadlineTimer.Forever).isForever())
    self.assertFalse(QDeadlineTimer(5).isForever())
    for seconds, valid in (
        (QTimeZone.MinUtcOffsetSecs, True),
        (QTimeZone.MaxUtcOffsetSecs, True),
        (QTimeZone.MaxUtcOffsetSecs + 1, False)):
      self.assertEqual(QTimeZone(seconds).isValid(), valid)
    later = QLocale.DefaultTwoDigitBaseYear + 100
    read = QLocale.c().toDate('01/02/30', 'dd/MM/yy', later)
    self.assertEqual(read, QDate(2030, 2, 1))

  def test_uninitialized(self) -> None:
    """The one name of an enumerating class C++ has beside it too."""
    self.assertIs(Qt.Uninitialized, Qt.Initialization.Uninitialized)
    self.assertIn('Uninitialized', dir(Qt))
    self.assertEqual(QByteArray(4, Qt.Uninitialized).size(), 4)

  def test_end_of_data(self) -> None:
    """What a QXmlInputSource gives at the end of its data is the constant,
    and no letter is."""
    _need('QtCore5Compat')
    from cutienator.QtCore5Compat import QXmlInputSource
    source = QXmlInputSource()
    source.setData('a')
    self.assertNotEqual(source.next(), QXmlInputSource.EndOfData)
    self.assertEqual(source.next(), QXmlInputSource.EndOfData)
    self.assertEqual(source.next(), QXmlInputSource.EndOfDocument)


class TestLedgerP170Colors(BaseTest):
  """
  TestLedgerP170Colors tests the namespace QColorConstants, with the names of
  SVG inside it.
  """

  def test_every_color(self) -> None:
    """The names of SVG are those a QColor is made of by name; the 20 others
    are as they are in Qt."""
    self.assertEqual(len(QColorConstants.Svg.__all__), 147)
    for name in QColorConstants.Svg.__all__:
      with self.subTest(color=name):
        self.assertEqual(getattr(QColorConstants.Svg, name), QColor(name))
    self.assertEqual(len(QColorConstants.__all__), 21)
    for name, numbers in (
        ('Color0', (0, 0, 0, 255)), ('Color1', (255, 255, 255, 255)),
        ('DarkGray', (128, 128, 128, 255)), ('Gray', (160, 160, 164, 255)),
        ('LightGray', (192, 192, 192, 255)), ('Green', (0, 255, 0, 255)),
        ('DarkYellow', (128, 128, 0, 255)), ('Transparent', (0, 0, 0, 0))):
      with self.subTest(color=name):
        self.assertEqual(getattr(QColorConstants, name), QColor(*numbers))

  def test_each_is_a_color_of_its_own(self) -> None:
    """A program that changes a color it was given changes that one alone,
    as in C++, where each is a constant handed around as a copy."""
    red = QColorConstants.Red
    red.setAlpha(9)
    self.assertEqual(QColorConstants.Red.alpha(), 255)
    self.assertEqual(QColorConstants.Red, QColor(255, 0, 0))
    self.assertNotEqual(QColorConstants.Red, red)

  def test_in_use(self) -> None:
    """A color is taken by a pen and a brush, and brought in by name."""
    from cutienator.QtGui.QColorConstants import Blue, Svg
    from cutienator.QtGui.QColorConstants.Svg import tomato
    self.assertIs(Svg, QColorConstants.Svg)
    self.assertEqual(QPen(tomato, 2).color().name(), '#ff6347')
    self.assertEqual(QBrush(Blue).color().name(), '#0000ff')

  def test_wrong_names(self) -> None:
    """A name neither has is refused as in any module."""
    for space, name in (
        (QColorConstants, 'red'), (QColorConstants, 'aliceblue'),
        (QColorConstants.Svg, 'Red'), (QColorConstants.Svg, 'Svg')):
      with self.subTest(name=name):
        with self.assertRaises(AttributeError) as caught:
          getattr(space, name)
        self.assertIn(name, str(caught.exception))
        self.assertNotIn(name, dir(space))


class TestLedgerP171Database(BaseTest):
  """
  TestLedgerP171Database tests that a connection asked for with no
  application is refused.
  """

  @staticmethod
  def _run(text: str) -> Tuple[int, List[str]]:
    """Runs a program of its own: its exit code and the lines it printed."""
    root = os.path.dirname(os.path.dirname(cutienator.__file__))
    env = {**os.environ, 'PYTHONPATH': root}  # type: Any
    ran = subprocess.run(
        [sys.executable, '-B', '-c', text], env=env, timeout=120,
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    return ran.returncode, ran.stdout.decode().splitlines()

  def test_no_application(self) -> None:
    """Both functions refuse with none, the others answer, and with one the
    connection has its name."""
    _need('QtSql')
    code, lines = self._run(NO_APPLICATION)
    self.assertEqual(code, 0)
    self.assertEqual(lines[:3], [
        "refused 'QSqlDatabase.addDatabase'",
        "refused 'QSqlDatabase.addDatabase'",
        "refused 'QSqlDatabase.cloneDatabase'"])
    self.assertEqual(lines[3], 'False 0')
    self.assertEqual(lines[4], 'name qt_sql_default_connection')
