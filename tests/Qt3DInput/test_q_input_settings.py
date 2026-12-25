"""
TestQInputSettings asks each function of QInputSettings what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QInputSettings
from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQInputSettings(CharonTest):
  """The functions of QInputSettings."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QInputSettings()
    self.other = QInputSettings()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QInputSettings::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QInputSettings.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QInputSettings.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QInputSettings.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QInputSettings.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QInputSettings::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_event_source(self) -> None:
    """What 'eventSource' answers."""
    one, other = self.one, self.other
    #  QObject *Qt3DInput::QInputSettings::eventSource() const
    self.assertIsNone(one.eventSource())
    self.assertIsNone(other.eventSource())

  def test_set_event_source(self) -> None:
    """What 'setEventSource' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QInputSettings::setEventSource(QObject *eventSource)
    eventSource = QObject()
    one.setEventSource(eventSource)
    eventSource2 = QObject()
    other.setEventSource(eventSource2)

  def test_made(self) -> None:
    """What a new QInputSettings answers."""
    #  Qt3DInput::QInputSettings::QInputSettings(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QInputSettings(parent)
    parent2 = QNode()
    made = QInputSettings(parent2)
    made = QInputSettings()

  def test_event_source_changed(self) -> None:
    """What 'eventSourceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QInputSettings::eventSourceChanged(QObject *a0)
    a0 = QObject()
    self.assertEmits(one.eventSourceChanged, (a0,), (a0,))
    a02 = QObject()
    self.assertEmits(other.eventSourceChanged, (a02,), (a02,))
