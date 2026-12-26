"""
TestAround has sounds lie around somebody who hears them, from a file of
silence. By hand: Charon plays no sound, and reads from no address.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import wave
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QUrl

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

for part in ('QtSpatialAudio', 'QtMultimedia'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.QtMultimedia import QMediaDevices  # noqa: E402
from cutienator.QtSpatialAudio import QAmbientSound  # noqa: E402
from cutienator.QtSpatialAudio import QAudioEngine  # noqa: E402
from cutienator.QtSpatialAudio import QSpatialSound  # noqa: E402


class TestAround(KeptTest, InFolder):
  """QAudioEngine, QSpatialSound and QAmbientSound."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sound goes on beside the program, which needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_begun_and_held(self) -> None:
    """The engine begins, is held and goes on."""
    one, device = QAudioEngine(), QMediaDevices.defaultAudioOutput()
    one.start()
    self.addCleanup(one.stop)
    self.assertFalse(one.paused())
    one.pause()
    self.assertTrue(one.paused())
    one.resume()
    self.assertFalse(one.paused())
    if device.isNull():
      raise SkipTest('no loudspeaker on this machine')
    #  One that runs takes no other loudspeaker, one that is stopped does.
    before = one.outputDevice()
    self.assertFalse(before == device)
    one.setOutputDevice(device)
    self.assertTrue(one.outputDevice() == before)
    one.stop()
    one.setOutputDevice(device)
    self.assertTrue(one.outputDevice() == device)
    other, devices = QAudioEngine(), []
    other.outputDeviceChanged.connect(
        lambda: devices.append(other.outputDevice() == device))
    other.setOutputDevice(device)
    other.setOutputDevice(device)
    self.assertTrue(other.outputDevice() == device)
    self.assertEqual(devices, [True])

  def test_source(self) -> None:
    """Each sound is told where it is written, and tells of it once."""
    with wave.open('a.wav', 'wb') as file:
      file.setnchannels(1)
      file.setsampwidth(2)
      file.setframerate(44100)
      file.writeframes(bytes(2 * 4410))
    engine = QAudioEngine()
    url = QUrl.fromLocalFile('%s/a.wav' % self.folder)
    for kind in (QSpatialSound, QAmbientSound):
      with self.subTest(kind=kind.__name__):
        one, told = kind(engine), []  # type: Any, List[Any]
        one.sourceChanged.connect(lambda: told.append(one.source()))
        self.assertEqual(one.source(), QUrl())
        one.setSource(url)
        one.setSource(url)
        self.assertEqual(told, [url])
        one.setSource(QUrl())
        self.assertEqual(told, [url, QUrl()])
        self.assertIs(one.engine(), engine)
