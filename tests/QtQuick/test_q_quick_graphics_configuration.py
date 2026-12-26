"""
TestQQuickGraphicsConfiguration asks each function of
QQuickGraphicsConfiguration what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList
from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QQuickGraphicsConfiguration

from tests.charon_test import CharonTest


class TestQQuickGraphicsConfiguration(CharonTest):
  """The functions of QQuickGraphicsConfiguration."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuickGraphicsConfiguration()
    self.other = QQuickGraphicsConfiguration()

  def test_device_extensions(self) -> None:
    """What 'deviceExtensions' answers."""
    one, other = self.one, self.other
    #  QByteArrayList QQuickGraphicsConfiguration::deviceExtensions() const
    self.assertAnswer(one.deviceExtensions(), QList[QByteArray]([]))
    self.assertAnswer(other.deviceExtensions(), QList[QByteArray]([]))

  def test_pipeline_cache_save_file(self) -> None:
    """What 'pipelineCacheSaveFile' answers."""
    one, other = self.one, self.other
    #  QString QQuickGraphicsConfiguration::pipelineCacheSaveFile() const
    self.assertAnswer(one.pipelineCacheSaveFile(), '')
    self.assertAnswer(other.pipelineCacheSaveFile(), '')

  def test_pipeline_cache_load_file(self) -> None:
    """What 'pipelineCacheLoadFile' answers."""
    one, other = self.one, self.other
    #  QString QQuickGraphicsConfiguration::pipelineCacheLoadFile() const
    self.assertAnswer(one.pipelineCacheLoadFile(), '')
    self.assertAnswer(other.pipelineCacheLoadFile(), '')

  def test_set_device_extensions(self) -> None:
    """What 'setDeviceExtensions' answers."""
    one, other = self.one, self.other
    #  void QQuickGraphicsConfiguration::setDeviceExtensions(const
    #      QByteArrayList &extensions)
    one.setDeviceExtensions(
        QList[QByteArray](
            [
                QByteArray(b'Hello World'),
                QByteArray(b'abcdefgh'),
                QByteArray(b'x=1; y=2')]))
    self.assertAnswer(
        one.deviceExtensions(),
        QList[QByteArray](
            [
                QByteArray(b'Hello World'),
                QByteArray(b'abcdefgh'),
                QByteArray(b'x=1; y=2')]))
    other.setDeviceExtensions(
        QList[QByteArray](
            [
                QByteArray(b'abcdefgh'),
                QByteArray(b'x=1; y=2'),
                QByteArray(b'Hello World')]))
    self.assertAnswer(
        other.deviceExtensions(),
        QList[QByteArray](
            [
                QByteArray(b'abcdefgh'),
                QByteArray(b'x=1; y=2'),
                QByteArray(b'Hello World')]))

  def test_set_pipeline_cache_save_file(self) -> None:
    """What 'setPipelineCacheSaveFile' answers."""
    one, other = self.one, self.other
    #  void QQuickGraphicsConfiguration::setPipelineCacheSaveFile(const
    #      QString &filename)
    one.setPipelineCacheSaveFile('Hello World')
    self.assertAnswer(one.pipelineCacheSaveFile(), 'Hello World')
    other.setPipelineCacheSaveFile('abcdefgh')
    self.assertAnswer(other.pipelineCacheSaveFile(), 'abcdefgh')

  def test_set_pipeline_cache_load_file(self) -> None:
    """What 'setPipelineCacheLoadFile' answers."""
    one, other = self.one, self.other
    #  void QQuickGraphicsConfiguration::setPipelineCacheLoadFile(const
    #      QString &filename)
    one.setPipelineCacheLoadFile('Hello World')
    self.assertAnswer(one.pipelineCacheLoadFile(), 'Hello World')
    other.setPipelineCacheLoadFile('abcdefgh')
    self.assertAnswer(other.pipelineCacheLoadFile(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QQuickGraphicsConfiguration answers."""
    one, other = self.one, self.other
    #  QQuickGraphicsConfiguration::QQuickGraphicsConfiguration()
    made = QQuickGraphicsConfiguration()
    #  QQuickGraphicsConfiguration::QQuickGraphicsConfiguration(const
    #      QQuickGraphicsConfiguration &other)
    made = QQuickGraphicsConfiguration(other)
    made = QQuickGraphicsConfiguration(one)
