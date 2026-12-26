"""
TestQMediaDevices asks each function of QMediaDevices what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QMediaDevices

from tests.charon_test import CharonTest


class TestQMediaDevices(CharonTest):
  """The functions of QMediaDevices."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMediaDevices()
    self.other = QMediaDevices()

  def test_made(self) -> None:
    """What a new QMediaDevices answers."""
    #  QMediaDevices::QMediaDevices(QObject *parent)
    parent = QObject()
    made = QMediaDevices(parent)
    parent2 = QObject()
    made = QMediaDevices(parent2)
    made = QMediaDevices()

  def test_audio_inputs_changed(self) -> None:
    """What 'audioInputsChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaDevices::audioInputsChanged()
    self.assertEmits(one.audioInputsChanged, (), ())
    self.assertEmits(other.audioInputsChanged, (), ())

  def test_audio_outputs_changed(self) -> None:
    """What 'audioOutputsChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaDevices::audioOutputsChanged()
    self.assertEmits(one.audioOutputsChanged, (), ())
    self.assertEmits(other.audioOutputsChanged, (), ())

  def test_video_inputs_changed(self) -> None:
    """What 'videoInputsChanged' answers."""
    one, other = self.one, self.other
    #  void QMediaDevices::videoInputsChanged()
    self.assertEmits(one.videoInputsChanged, (), ())
    self.assertEmits(other.videoInputsChanged, (), ())

class TestQMediaDevicesOfQt(TestQMediaDevices):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
