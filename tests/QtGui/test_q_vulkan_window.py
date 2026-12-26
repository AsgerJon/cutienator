"""
TestQVulkanWindow asks each function of QVulkanWindow what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication, QImage, QVulkanWindow, QWindow

from tests.charon_test import CharonTest


class TestQVulkanWindow(CharonTest):
  """The functions of QVulkanWindow."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVulkanWindow()
    self.other = QVulkanWindow()

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Flags QVulkanWindow::flags() const
    self.assertAnswer(one.flags(), QVulkanWindow.Flags(0))
    self.assertAnswer(other.flags(), QVulkanWindow.Flags(0))

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QVulkanWindow::setFlags(Flags flags)
    one.setFlags(QVulkanWindow.Flags.PersistentResources)
    self.assertAnswer(one.flags(), QVulkanWindow.Flags.PersistentResources)
    other.setFlags(QVulkanWindow.Flags.PersistentResources)
    self.assertAnswer(other.flags(), QVulkanWindow.Flags.PersistentResources)

  def test_made(self) -> None:
    """What a new QVulkanWindow answers."""
    #  QVulkanWindow::QVulkanWindow(QWindow *parent)
    parent = QWindow()
    made = QVulkanWindow(parent)
    parent2 = QWindow()
    made = QVulkanWindow(parent2)
    made = QVulkanWindow()

  def test_frame_grabbed(self) -> None:
    """What 'frameGrabbed' answers."""
    one, other = self.one, self.other
    #  void QVulkanWindow::frameGrabbed(const QImage &image)
    self.assertEmits(
        one.frameGrabbed,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),))
    self.assertEmits(
        other.frameGrabbed,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),))

class TestQVulkanWindowOfQt(TestQVulkanWindow):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
