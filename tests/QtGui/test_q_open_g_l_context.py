"""
TestQOpenGLContext asks each function of QOpenGLContext what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication, QOpenGLContext, QScreen
from cutienator.QtGui import QSurfaceFormat

from tests.charon_test import CharonTest


class TestQOpenGLContext(CharonTest):
  """The functions of QOpenGLContext."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpenGLContext()
    self.other = QOpenGLContext()

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QSurfaceFormat QOpenGLContext::format() const
    given = one.format()
    self.assertIs(type(given), QSurfaceFormat)
    given = other.format()
    self.assertIs(type(given), QSurfaceFormat)

  def test_share_context(self) -> None:
    """What 'shareContext' answers."""
    one, other = self.one, self.other
    #  QOpenGLContext *QOpenGLContext::shareContext() const
    self.assertIsNone(one.shareContext())
    self.assertIsNone(other.shareContext())

  def test_screen(self) -> None:
    """What 'screen' answers."""
    one, other = self.one, self.other
    #  QScreen *QOpenGLContext::screen() const
    self.assertIs(type(one.screen()), QScreen)
    self.assertIs(type(other.screen()), QScreen)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QOpenGLContext::setFormat(const QSurfaceFormat &format)
    one.setFormat(QSurfaceFormat(QSurfaceFormat.FormatOptions.StereoBuffers))
    other.setFormat(QSurfaceFormat())

  def test_made(self) -> None:
    """What a new QOpenGLContext answers."""
    #  QOpenGLContext::QOpenGLContext(QObject *parent)
    parent = QObject()
    made = QOpenGLContext(parent)
    parent2 = QObject()
    made = QOpenGLContext(parent2)
    made = QOpenGLContext()

  def test_about_to_be_destroyed(self) -> None:
    """What 'aboutToBeDestroyed' answers."""
    one, other = self.one, self.other
    #  void QOpenGLContext::aboutToBeDestroyed()
    self.assertEmits(one.aboutToBeDestroyed, (), ())
    self.assertEmits(other.aboutToBeDestroyed, (), ())
