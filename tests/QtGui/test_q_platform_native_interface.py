"""
TestQPlatformNativeInterface asks each function of QPlatformNativeInterface
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, Qt
from cutienator.QtGui import QCursor, QGuiApplication
from cutienator.QtGui import QPlatformNativeInterface, QWindow

from tests.charon_test import CharonTest


class TestQPlatformNativeInterface(CharonTest):
  """The functions of QPlatformNativeInterface."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGuiApplication.platformNativeInterface()
    self.other = QGuiApplication.platformNativeInterface()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPlatformNativeInterface::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QPlatformNativeInterface.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QPlatformNativeInterface.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QPlatformNativeInterface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlatformNativeInterface.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_native_resource_for_integration(self) -> None:
    """What 'nativeResourceForIntegration' answers."""
    one, other = self.one, self.other
    #  void *QPlatformNativeInterface::nativeResourceForIntegration(const
    #      QByteArray &resource)
    one.nativeResourceForIntegration(QByteArray(b'Hello World'))
    other.nativeResourceForIntegration(QByteArray(b'abcdefgh'))

  def test_native_resource_for_window(self) -> None:
    """What 'nativeResourceForWindow' answers."""
    one, other = self.one, self.other
    #  void *QPlatformNativeInterface::nativeResourceForWindow(const
    #      QByteArray &resource, QWindow *window)
    window = QWindow()
    one.nativeResourceForWindow(QByteArray(b'Hello World'), window)
    window2 = QWindow()
    other.nativeResourceForWindow(QByteArray(b'abcdefgh'), window2)

  def test_native_resource_for_cursor(self) -> None:
    """What 'nativeResourceForCursor' answers."""
    one, other = self.one, self.other
    #  void *QPlatformNativeInterface::nativeResourceForCursor(const
    #      QByteArray &resource, const QCursor &cursor)
    one.nativeResourceForCursor(
        QByteArray(b'Hello World'), QCursor(Qt.CursorShape.CrossCursor))
    other.nativeResourceForCursor(
        QByteArray(b'abcdefgh'), QCursor(Qt.CursorShape.WaitCursor))

  def test_native_resource_function_for_integration(self) -> None:
    """What 'nativeResourceFunctionForIntegration' answers."""
    one, other = self.one, self.other
    #  NativeResourceForIntegrationFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForIntegration(
    #      const QByteArray &resource)
    one.nativeResourceFunctionForIntegration(QByteArray(b'Hello World'))
    other.nativeResourceFunctionForIntegration(QByteArray(b'abcdefgh'))

  def test_native_resource_function_for_context(self) -> None:
    """What 'nativeResourceFunctionForContext' answers."""
    one, other = self.one, self.other
    #  NativeResourceForContextFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForContext(const
    #      QByteArray &resource)
    one.nativeResourceFunctionForContext(QByteArray(b'Hello World'))
    other.nativeResourceFunctionForContext(QByteArray(b'abcdefgh'))

  def test_native_resource_function_for_screen(self) -> None:
    """What 'nativeResourceFunctionForScreen' answers."""
    one, other = self.one, self.other
    #  NativeResourceForScreenFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForScreen(const
    #      QByteArray &resource)
    one.nativeResourceFunctionForScreen(QByteArray(b'Hello World'))
    other.nativeResourceFunctionForScreen(QByteArray(b'abcdefgh'))

  def test_native_resource_function_for_window(self) -> None:
    """What 'nativeResourceFunctionForWindow' answers."""
    one, other = self.one, self.other
    #  NativeResourceForWindowFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForWindow(const
    #      QByteArray &resource)
    one.nativeResourceFunctionForWindow(QByteArray(b'Hello World'))
    other.nativeResourceFunctionForWindow(QByteArray(b'abcdefgh'))

  def test_native_resource_function_for_backing_store(self) -> None:
    """What 'nativeResourceFunctionForBackingStore' answers."""
    one, other = self.one, self.other
    #  NativeResourceForBackingStoreFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForBackingStore(
    #      const QByteArray &resource)
    one.nativeResourceFunctionForBackingStore(QByteArray(b'Hello World'))
    other.nativeResourceFunctionForBackingStore(QByteArray(b'abcdefgh'))
