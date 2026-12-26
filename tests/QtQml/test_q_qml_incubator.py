"""
TestQQmlIncubator asks each function of QQmlIncubator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QMap, QObject, QVariant
from cutienator.QtQml import QQmlIncubator

from tests.charon_test import CharonTest


class TestQQmlIncubator(CharonTest):
  """The functions of QQmlIncubator."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlIncubator(
        QQmlIncubator.IncubationMode.AsynchronousIfNested)
    self.other = QQmlIncubator()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QQmlIncubator::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_is_ready(self) -> None:
    """What 'isReady' answers."""
    one, other = self.one, self.other
    #  bool QQmlIncubator::isReady() const
    self.assertAnswer(one.isReady(), False)
    self.assertAnswer(other.isReady(), False)

  def test_is_error(self) -> None:
    """What 'isError' answers."""
    one, other = self.one, self.other
    #  bool QQmlIncubator::isError() const
    self.assertAnswer(one.isError(), False)
    self.assertAnswer(other.isError(), False)

  def test_is_loading(self) -> None:
    """What 'isLoading' answers."""
    one, other = self.one, self.other
    #  bool QQmlIncubator::isLoading() const
    self.assertAnswer(one.isLoading(), False)
    self.assertAnswer(other.isLoading(), False)

  def test_errors(self) -> None:
    """What 'errors' answers."""
    one, other = self.one, self.other
    #  QList<QQmlError> QQmlIncubator::errors() const
    self.assertEqual(len(one.errors()), 0)
    self.assertEqual(len(other.errors()), 0)

  def test_incubation_mode(self) -> None:
    """What 'incubationMode' answers."""
    one, other = self.one, self.other
    #  IncubationMode QQmlIncubator::incubationMode() const
    self.assertAnswer(
        one.incubationMode(),
        QQmlIncubator.IncubationMode.AsynchronousIfNested)
    self.assertAnswer(
        other.incubationMode(), QQmlIncubator.IncubationMode.Asynchronous)

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status QQmlIncubator::status() const
    self.assertAnswer(one.status(), QQmlIncubator.Status.Null)
    self.assertAnswer(other.status(), QQmlIncubator.Status.Null)

  def test_object(self) -> None:
    """What 'object' answers."""
    one, other = self.one, self.other
    #  QObject *QQmlIncubator::object() const
    self.assertIsNone(one.object())
    self.assertIsNone(other.object())

  def test_set_initial_properties(self) -> None:
    """What 'setInitialProperties' answers."""
    one, other = self.one, self.other
    #  void QQmlIncubator::setInitialProperties(const QVariantMap
    #      &initialProperties)
    one.setInitialProperties(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    other.setInitialProperties(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))

  def test_set_initial_state(self) -> None:
    """What 'setInitialState' answers."""
    one, other = self.one, self.other
    #  void QQmlIncubator::setInitialState(QObject *a0)
    a0 = QObject()
    one.setInitialState(a0)
    a02 = QObject()
    other.setInitialState(a02)

  def test_made(self) -> None:
    """What a new QQmlIncubator answers."""
    #  QQmlIncubator::QQmlIncubator(IncubationMode a0)
    made = QQmlIncubator(QQmlIncubator.IncubationMode.AsynchronousIfNested)
    made = QQmlIncubator(QQmlIncubator.IncubationMode.Synchronous)
    self.assertAnswer(
        made.incubationMode(), QQmlIncubator.IncubationMode.Synchronous)
    made = QQmlIncubator()
    self.assertAnswer(
        made.incubationMode(), QQmlIncubator.IncubationMode.Asynchronous)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QQmlIncubator::clear()
    one.clear()
    other.clear()

  def test_force_completion(self) -> None:
    """What 'forceCompletion' answers."""
    one, other = self.one, self.other
    #  void QQmlIncubator::forceCompletion()
    one.forceCompletion()
    other.forceCompletion()

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void QQmlIncubator::statusChanged(Status a0)
    one.statusChanged(QQmlIncubator.Status.Ready)
    other.statusChanged(QQmlIncubator.Status.Error)

class TestQQmlIncubatorOfQt(TestQQmlIncubator):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
