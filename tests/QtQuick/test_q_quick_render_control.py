"""
TestQQuickRenderControl asks each function of QQuickRenderControl what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QQuickRenderControl

from tests.charon_test import CharonTest


class TestQQuickRenderControl(CharonTest):
  """The functions of QQuickRenderControl."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuickRenderControl()
    self.other = QQuickRenderControl()

  def test_samples(self) -> None:
    """What 'samples' answers."""
    one, other = self.one, self.other
    #  int QQuickRenderControl::samples() const
    self.assertAnswer(one.samples(), 1)
    self.assertAnswer(other.samples(), 1)

  def test_set_samples(self) -> None:
    """What 'setSamples' answers."""
    one, other = self.one, self.other
    #  void QQuickRenderControl::setSamples(int sampleCount)
    one.setSamples(2)
    self.assertAnswer(one.samples(), 2)
    other.setSamples(3)
    self.assertAnswer(other.samples(), 3)

  def test_made(self) -> None:
    """What a new QQuickRenderControl answers."""
    #  QQuickRenderControl::QQuickRenderControl(QObject *parent)
    parent = QObject()
    made = QQuickRenderControl(parent)
    parent2 = QObject()
    made = QQuickRenderControl(parent2)
    made = QQuickRenderControl()

  def test_render_requested(self) -> None:
    """What 'renderRequested' answers."""
    one, other = self.one, self.other
    #  void QQuickRenderControl::renderRequested()
    self.assertEmits(one.renderRequested, (), ())
    self.assertEmits(other.renderRequested, (), ())

  def test_scene_changed(self) -> None:
    """What 'sceneChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickRenderControl::sceneChanged()
    self.assertEmits(one.sceneChanged, (), ())
    self.assertEmits(other.sceneChanged, (), ())

class TestQQuickRenderControlOfQt(TestQQuickRenderControl):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
