"""
TestQWidgetAction asks each function of QWidgetAction what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject
from cutienator.QtWidgets import QApplication, QWidget, QWidgetAction

from tests.charon_test import CharonTest


class TestQWidgetAction(CharonTest):
  """The functions of QWidgetAction."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWidgetAction(QObject())
    self.other = QWidgetAction(QObject())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWidgetAction::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWidgetAction.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWidgetAction.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWidgetAction.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWidgetAction.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWidgetAction::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_default_widget(self) -> None:
    """What 'defaultWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidgetAction::defaultWidget() const
    self.assertIsNone(one.defaultWidget())
    self.assertIsNone(other.defaultWidget())

  def test_created_widgets(self) -> None:
    """What 'createdWidgets' answers."""
    one, other = self.one, self.other
    #  QList<QWidget *> QWidgetAction::createdWidgets() const
    self.assertEqual(len(one.createdWidgets()), 0)
    self.assertEqual(len(other.createdWidgets()), 0)

  def test_set_default_widget(self) -> None:
    """What 'setDefaultWidget' answers."""
    one, other = self.one, self.other
    #  void QWidgetAction::setDefaultWidget(QWidget *w)
    w = QWidget()
    one.setDefaultWidget(w)
    w2 = QWidget()
    other.setDefaultWidget(w2)

  def test_made(self) -> None:
    """What a new QWidgetAction answers."""
    #  QWidgetAction::QWidgetAction(QObject *parent)
    parent3 = QObject()
    made = QWidgetAction(parent3)
    parent4 = QObject()
    made = QWidgetAction(parent4)

  def test_request_widget(self) -> None:
    """What 'requestWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidgetAction::requestWidget(QWidget *parent)
    parent = QWidget()
    self.assertIsNone(one.requestWidget(parent))
    parent2 = QWidget()
    self.assertIsNone(other.requestWidget(parent2))

  def test_release_widget(self) -> None:
    """What 'releaseWidget' answers."""
    one, other = self.one, self.other
    #  void QWidgetAction::releaseWidget(QWidget *widget)
    widget = QWidget()
    one.releaseWidget(widget)
    widget2 = QWidget()
    other.releaseWidget(widget2)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QWidgetAction::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QWidgetAction::eventFilter(QObject *a0, QEvent *a1)
    a0 = QObject()
    a1 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(a0, a1), False)
    a02 = QObject()
    a1 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(a02, a1), False)
    a03 = QObject()
    a1 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(a03, a1), False)
    a04 = QObject()
    a1 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(a04, a1), False)

  def test_create_widget(self) -> None:
    """What 'createWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidgetAction::createWidget(QWidget *parent)
    parent = QWidget()
    self.assertIsNone(one.createWidget(parent))
    parent2 = QWidget()
    self.assertIsNone(other.createWidget(parent2))

  def test_delete_widget(self) -> None:
    """What 'deleteWidget' answers."""
    one, other = self.one, self.other
    #  void QWidgetAction::deleteWidget(QWidget *widget)
    widget = QWidget()
    one.deleteWidget(widget)
    widget2 = QWidget()
    other.deleteWidget(widget2)

class TestQWidgetActionOfQt(TestQWidgetAction):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
