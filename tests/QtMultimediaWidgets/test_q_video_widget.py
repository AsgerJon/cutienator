"""
TestQVideoWidget asks each function of QVideoWidget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtMultimediaWidgets import QVideoWidget
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQVideoWidget(CharonTest):
  """The functions of QVideoWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVideoWidget()
    self.other = QVideoWidget()

  def test_aspect_ratio_mode(self) -> None:
    """What 'aspectRatioMode' answers."""
    one, other = self.one, self.other
    #  Qt::AspectRatioMode QVideoWidget::aspectRatioMode() const
    self.assertAnswer(
        one.aspectRatioMode(), Qt.AspectRatioMode.KeepAspectRatio)
    self.assertAnswer(
        other.aspectRatioMode(), Qt.AspectRatioMode.KeepAspectRatio)

  def test_set_aspect_ratio_mode(self) -> None:
    """What 'setAspectRatioMode' answers."""
    one, other = self.one, self.other
    #  void QVideoWidget::setAspectRatioMode(Qt::AspectRatioMode mode)
    one.setAspectRatioMode(Qt.AspectRatioMode.KeepAspectRatio)
    other.setAspectRatioMode(Qt.AspectRatioMode.KeepAspectRatioByExpanding)
    self.assertAnswer(
        other.aspectRatioMode(),
        Qt.AspectRatioMode.KeepAspectRatioByExpanding)

  def test_made(self) -> None:
    """What a new QVideoWidget answers."""
    #  QVideoWidget::QVideoWidget(QWidget *parent)
    parent = QWidget()
    made = QVideoWidget(parent)
    parent2 = QWidget()
    made = QVideoWidget(parent2)
    made = QVideoWidget()

  def test_full_screen_changed(self) -> None:
    """What 'fullScreenChanged' answers."""
    one, other = self.one, self.other
    #  void QVideoWidget::fullScreenChanged(bool fullScreen)
    self.assertEmits(one.fullScreenChanged, (True,), (True,))
    self.assertEmits(other.fullScreenChanged, (False,), (False,))

  def test_aspect_ratio_mode_changed(self) -> None:
    """What 'aspectRatioModeChanged' answers."""
    one, other = self.one, self.other
    #  void QVideoWidget::aspectRatioModeChanged(Qt::AspectRatioMode mode)
    self.assertEmits(
        one.aspectRatioModeChanged,
        (Qt.AspectRatioMode.KeepAspectRatio,),
        (Qt.AspectRatioMode.KeepAspectRatio,))
    self.assertEmits(
        other.aspectRatioModeChanged,
        (Qt.AspectRatioMode.KeepAspectRatioByExpanding,),
        (Qt.AspectRatioMode.KeepAspectRatioByExpanding,))

class TestQVideoWidgetOfQt(TestQVideoWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
