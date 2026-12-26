"""
TestQOpenGLWidget asks each function of QOpenGLWidget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtGui import QSurfaceFormat
from cutienator.QtOpenGLWidgets import QOpenGLWidget
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQOpenGLWidget(CharonTest):
  """The functions of QOpenGLWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpenGLWidget()
    self.other = QOpenGLWidget()

  def test_update_behavior(self) -> None:
    """What 'updateBehavior' answers."""
    one, other = self.one, self.other
    #  UpdateBehavior QOpenGLWidget::updateBehavior() const
    self.assertAnswer(
        one.updateBehavior(), QOpenGLWidget.UpdateBehavior.NoPartialUpdate)
    self.assertAnswer(
        other.updateBehavior(), QOpenGLWidget.UpdateBehavior.NoPartialUpdate)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QSurfaceFormat QOpenGLWidget::format() const
    given = one.format()
    self.assertIs(type(given), QSurfaceFormat)
    given = other.format()
    self.assertIs(type(given), QSurfaceFormat)

  def test_texture_format(self) -> None:
    """What 'textureFormat' answers."""
    one, other = self.one, self.other
    #  GLenum QOpenGLWidget::textureFormat() const
    self.assertAnswer(one.textureFormat(), 0)
    self.assertAnswer(other.textureFormat(), 0)

  def test_set_update_behavior(self) -> None:
    """What 'setUpdateBehavior' answers."""
    one, other = self.one, self.other
    #  void QOpenGLWidget::setUpdateBehavior(UpdateBehavior updateBehavior)
    one.setUpdateBehavior(QOpenGLWidget.UpdateBehavior.PartialUpdate)
    self.assertAnswer(
        one.updateBehavior(), QOpenGLWidget.UpdateBehavior.PartialUpdate)
    other.setUpdateBehavior(QOpenGLWidget.UpdateBehavior.PartialUpdate)
    self.assertAnswer(
        other.updateBehavior(), QOpenGLWidget.UpdateBehavior.PartialUpdate)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QOpenGLWidget::setFormat(const QSurfaceFormat &format)
    one.setFormat(QSurfaceFormat(QSurfaceFormat.FormatOptions.StereoBuffers))
    other.setFormat(QSurfaceFormat())

  def test_made(self) -> None:
    """What a new QOpenGLWidget answers."""
    #  QOpenGLWidget::QOpenGLWidget(QWidget *parent, Qt::WindowFlags f)
    parent = QWidget()
    made = QOpenGLWidget(parent, Qt.WindowFlags.Window)
    parent2 = QWidget()
    made = QOpenGLWidget(parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    made = QOpenGLWidget()
    parent3 = QWidget()
    made = QOpenGLWidget(parent3)

  def test_about_to_compose(self) -> None:
    """What 'aboutToCompose' answers."""
    one, other = self.one, self.other
    #  void QOpenGLWidget::aboutToCompose()
    self.assertEmits(one.aboutToCompose, (), ())
    self.assertEmits(other.aboutToCompose, (), ())

  def test_frame_swapped(self) -> None:
    """What 'frameSwapped' answers."""
    one, other = self.one, self.other
    #  void QOpenGLWidget::frameSwapped()
    self.assertEmits(one.frameSwapped, (), ())
    self.assertEmits(other.frameSwapped, (), ())

  def test_about_to_resize(self) -> None:
    """What 'aboutToResize' answers."""
    one, other = self.one, self.other
    #  void QOpenGLWidget::aboutToResize()
    self.assertEmits(one.aboutToResize, (), ())
    self.assertEmits(other.aboutToResize, (), ())

  def test_resized(self) -> None:
    """What 'resized' answers."""
    one, other = self.one, self.other
    #  void QOpenGLWidget::resized()
    self.assertEmits(one.resized, (), ())
    self.assertEmits(other.resized, (), ())

class TestQOpenGLWidgetOfQt(TestQOpenGLWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
