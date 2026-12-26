"""
TestQScreenCapture asks each function of QScreenCapture what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QScreenCapture

from tests.charon_test import CharonTest


class TestQScreenCapture(CharonTest):
  """The functions of QScreenCapture."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScreenCapture()
    self.other = QScreenCapture()

  def test_screen(self) -> None:
    """What 'screen' answers."""
    one, other = self.one, self.other
    #  QScreen *QScreenCapture::screen() const
    self.assertIsNone(one.screen())
    self.assertIsNone(other.screen())

  def test_maximum_frame_rate(self) -> None:
    """What 'maximumFrameRate' answers."""
    one, other = self.one, self.other
    #  std::optional<qreal> QScreenCapture::maximumFrameRate() const
    one.maximumFrameRate()
    other.maximumFrameRate()

  def test_set_maximum_frame_rate(self) -> None:
    """What 'setMaximumFrameRate' answers."""
    one, other = self.one, self.other
    #  void QScreenCapture::setMaximumFrameRate(std::optional<qreal>
    #      frameRate)
    one.setMaximumFrameRate(1.5)
    self.assertAnswer(one.maximumFrameRate(), 1.5)
    other.setMaximumFrameRate(0.25)
    self.assertAnswer(other.maximumFrameRate(), 0.25)

  def test_made(self) -> None:
    """What a new QScreenCapture answers."""
    #  QScreenCapture::QScreenCapture(QObject *parent)
    parent = QObject()
    made = QScreenCapture(parent)
    parent2 = QObject()
    made = QScreenCapture(parent2)
    made = QScreenCapture()

  def test_active_changed(self) -> None:
    """What 'activeChanged' answers."""
    one, other = self.one, self.other
    #  void QScreenCapture::activeChanged(bool a0)
    self.assertEmits(one.activeChanged, (True,), (True,))
    self.assertEmits(other.activeChanged, (False,), (False,))

  def test_error_changed(self) -> None:
    """What 'errorChanged' answers."""
    one, other = self.one, self.other
    #  void QScreenCapture::errorChanged()
    self.assertEmits(one.errorChanged, (), ())
    self.assertEmits(other.errorChanged, (), ())

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QScreenCapture::errorOccurred(QScreenCapture::Error error, const
    #      QString &errorString)
    self.assertEmits(
        one.errorOccurred,
        (QScreenCapture.Error.InternalError, 'Hello World'),
        (QScreenCapture.Error.InternalError, 'Hello World'))
    self.assertEmits(
        other.errorOccurred,
        (QScreenCapture.Error.NotFound, 'abcdefgh'),
        (QScreenCapture.Error.NotFound, 'abcdefgh'))

  def test_maximum_frame_rate_changed(self) -> None:
    """What 'maximumFrameRateChanged' answers."""
    one, other = self.one, self.other
    #  void QScreenCapture::maximumFrameRateChanged()
    self.assertEmits(one.maximumFrameRateChanged, (), ())
    self.assertEmits(other.maximumFrameRateChanged, (), ())
