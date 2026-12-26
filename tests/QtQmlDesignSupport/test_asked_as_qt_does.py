"""
TestAskedAsQtDoes hands events to a reference QML made of objects that are
registered by a key. By hand: Qt makes no such object but in QML.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from unittest import SkipTest

from cutienator.QtCore import QByteArray, QCoreApplication, QEvent
from cutienator.QtCore import QTimerEvent, QUrl
from cutienator.QtQml import QQmlComponent, QQmlEngine
from cutienator.occult import Rituals

from tests.kept_test import KeptTest

if 'QtQmlDesignSupport' not in Rituals.getInstalledParts():
  raise SkipTest('QtQmlDesignSupport is not installed here')

from cutienator.QtQmlDesignSupport import QAbstractObjectRegistryRef


class TestAskedAsQtDoes(KeptTest):
  """QAbstractObjectRegistryRef."""

  @classmethod
  def setUpClass(cls) -> None:
    """An engine needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_events(self) -> None:
    """QObject knows the event of a timer, and none of a window."""
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(QByteArray(
        b'import QtQml.DesignSupport\nObjectRegistryRef { key: "hay" }'),
        QUrl('file:///a.qml'))
    one = component.create()
    self.assertEqual(component.errorString(), '')
    self.assertIsInstance(one, QAbstractObjectRegistryRef)
    self.assertFalse(one.uglySide.isOurs())
    self.assertEqual(one.key(), 'hay')
    base = QAbstractObjectRegistryRef
    self.assertIs(base.event(one, QTimerEvent(5)), True)
    self.assertIs(base.event(one, QEvent(QEvent.Type.Show)), False)
