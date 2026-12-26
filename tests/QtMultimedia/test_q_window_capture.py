"""
TestQWindowCapture asks each function of QWindowCapture what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QCapturableWindow, QWindowCapture

from tests.charon_test import CharonTest


class TestQWindowCapture(CharonTest):
  """The functions of QWindowCapture."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWindowCapture()
    self.other = QWindowCapture()

  def test_window(self) -> None:
    """What 'window' answers."""
    one, other = self.one, self.other
    #  QCapturableWindow QWindowCapture::window() const
    given = one.window()
    self.assertIs(type(given), QCapturableWindow)
    given = other.window()
    self.assertIs(type(given), QCapturableWindow)

  def test_maximum_frame_rate(self) -> None:
    """What 'maximumFrameRate' answers."""
    one, other = self.one, self.other
    #  std::optional<qreal> QWindowCapture::maximumFrameRate() const
    one.maximumFrameRate()
    other.maximumFrameRate()

  def test_set_maximum_frame_rate(self) -> None:
    """What 'setMaximumFrameRate' answers."""
    one, other = self.one, self.other
    #  void QWindowCapture::setMaximumFrameRate(std::optional<qreal>
    #      frameRate)
    one.setMaximumFrameRate(1.5)
    self.assertAnswer(one.maximumFrameRate(), 1.5)
    other.setMaximumFrameRate(0.25)
    self.assertAnswer(other.maximumFrameRate(), 0.25)

  def test_made(self) -> None:
    """What a new QWindowCapture answers."""
    #  QWindowCapture::QWindowCapture(QObject *parent)
    parent = QObject()
    made = QWindowCapture(parent)
    parent2 = QObject()
    made = QWindowCapture(parent2)
    made = QWindowCapture()

  def test_active_changed(self) -> None:
    """What 'activeChanged' answers."""
    one, other = self.one, self.other
    #  void QWindowCapture::activeChanged(bool a0)
    self.assertEmits(one.activeChanged, (True,), (True,))
    self.assertEmits(other.activeChanged, (False,), (False,))

  def test_error_changed(self) -> None:
    """What 'errorChanged' answers."""
    one, other = self.one, self.other
    #  void QWindowCapture::errorChanged()
    self.assertEmits(one.errorChanged, (), ())
    self.assertEmits(other.errorChanged, (), ())

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QWindowCapture::errorOccurred(QWindowCapture::Error error, const
    #      QString &errorString)
    self.assertEmits(
        one.errorOccurred,
        (QWindowCapture.Error.InternalError, 'Hello World'),
        (QWindowCapture.Error.InternalError, 'Hello World'))
    self.assertEmits(
        other.errorOccurred,
        (QWindowCapture.Error.NotFound, 'abcdefgh'),
        (QWindowCapture.Error.NotFound, 'abcdefgh'))

  def test_maximum_frame_rate_changed(self) -> None:
    """What 'maximumFrameRateChanged' answers."""
    one, other = self.one, self.other
    #  void QWindowCapture::maximumFrameRateChanged()
    self.assertEmits(one.maximumFrameRateChanged, (), ())
    self.assertEmits(other.maximumFrameRateChanged, (), ())
