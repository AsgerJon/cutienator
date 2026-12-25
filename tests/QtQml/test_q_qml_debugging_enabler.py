"""
TestQQmlDebuggingEnabler asks each function of QQmlDebuggingEnabler what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QStringList
from cutienator.QtQml import QQmlDebuggingEnabler

from tests.charon_test import CharonTest


class TestQQmlDebuggingEnabler(CharonTest):
  """The functions of QQmlDebuggingEnabler."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlDebuggingEnabler(True)
    self.other = QQmlDebuggingEnabler()

  def test_debugger_services(self) -> None:
    """What 'debuggerServices' answers."""
    #  QStringList QQmlDebuggingEnabler::debuggerServices()
    self.assertAnswer(
        QQmlDebuggingEnabler.debuggerServices(),
        QStringList(['V8Debugger', 'QmlDebugger', 'DebugMessages']))

  def test_inspector_services(self) -> None:
    """What 'inspectorServices' answers."""
    #  QStringList QQmlDebuggingEnabler::inspectorServices()
    self.assertAnswer(
        QQmlDebuggingEnabler.inspectorServices(),
        QStringList(['QmlInspector']))

  def test_profiler_services(self) -> None:
    """What 'profilerServices' answers."""
    #  QStringList QQmlDebuggingEnabler::profilerServices()
    self.assertAnswer(
        QQmlDebuggingEnabler.profilerServices(),
        QStringList(['CanvasFrameRate', 'EngineControl', 'DebugMessages']))

  def test_native_debugger_services(self) -> None:
    """What 'nativeDebuggerServices' answers."""
    #  QStringList QQmlDebuggingEnabler::nativeDebuggerServices()
    self.assertAnswer(
        QQmlDebuggingEnabler.nativeDebuggerServices(),
        QStringList(['NativeQmlDebugger']))

  def test_made(self) -> None:
    """What a new QQmlDebuggingEnabler answers."""
    one, other = self.one, self.other
    #  QQmlDebuggingEnabler::QQmlDebuggingEnabler(bool printWarning)
    made = QQmlDebuggingEnabler(True)
    made = QQmlDebuggingEnabler(False)
    made = QQmlDebuggingEnabler()
    #  QQmlDebuggingEnabler::QQmlDebuggingEnabler(const QQmlDebuggingEnabler
    #      &other)
    made = QQmlDebuggingEnabler(other)
    made = QQmlDebuggingEnabler(one)
