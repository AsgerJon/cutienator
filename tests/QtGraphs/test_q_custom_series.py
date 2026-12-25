"""
TestQCustomSeries asks each function of QCustomSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject
from cutienator.QtGraphs import QAbstractSeries, QCustomSeries
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQCustomSeries(CharonTest):
  """The functions of QCustomSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCustomSeries()
    self.other = QCustomSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCustomSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCustomSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCustomSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCustomSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCustomSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCustomSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QCustomSeries::type() const
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.Custom)
    self.assertAnswer(other.type(), QAbstractSeries.SeriesType.Custom)

  def test_delegate(self) -> None:
    """What 'delegate' answers."""
    one, other = self.one, self.other
    #  QQmlComponent *QCustomSeries::delegate() const
    self.assertIsNone(one.delegate())
    self.assertIsNone(other.delegate())

  def test_made(self) -> None:
    """What a new QCustomSeries answers."""
    #  QCustomSeries::QCustomSeries(QObject *parent)
    parent = QObject()
    made = QCustomSeries(parent)
    parent2 = QObject()
    made = QCustomSeries(parent2)
    made = QCustomSeries()

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QCustomSeries::append()
    one.append()
    other.append()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QCustomSeries::clear()
    one.clear()
    other.clear()

  def test_delegate_changed(self) -> None:
    """What 'delegateChanged' answers."""
    one, other = self.one, self.other
    #  void QCustomSeries::delegateChanged()
    self.assertEmits(one.delegateChanged, (), ())
    self.assertEmits(other.delegateChanged, (), ())

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QCustomSeries::componentComplete()
    one.componentComplete()
    self.assertAnswer(one.hasLoaded(), True)
    other.componentComplete()
    self.assertAnswer(other.hasLoaded(), True)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QCustomSeries::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
