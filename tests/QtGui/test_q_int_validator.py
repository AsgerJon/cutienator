"""
TestQIntValidator asks each function of QIntValidator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication, QIntValidator

from tests.charon_test import CharonTest


class TestQIntValidator(CharonTest):
  """The functions of QIntValidator."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QIntValidator()
    self.other = QIntValidator()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QIntValidator::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QIntValidator.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QIntValidator.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QIntValidator.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QIntValidator.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QIntValidator::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_bottom(self) -> None:
    """What 'bottom' answers."""
    one, other = self.one, self.other
    #  int QIntValidator::bottom() const
    self.assertAnswer(one.bottom(), -2147483648)
    self.assertAnswer(other.bottom(), -2147483648)

  def test_top(self) -> None:
    """What 'top' answers."""
    one, other = self.one, self.other
    #  int QIntValidator::top() const
    self.assertAnswer(one.top(), 2147483647)
    self.assertAnswer(other.top(), 2147483647)

  def test_set_bottom(self) -> None:
    """What 'setBottom' answers."""
    one, other = self.one, self.other
    #  void QIntValidator::setBottom(int a0)
    one.setBottom(2)
    self.assertAnswer(one.bottom(), 2)
    other.setBottom(3)
    self.assertAnswer(other.bottom(), 3)

  def test_set_top(self) -> None:
    """What 'setTop' answers."""
    one, other = self.one, self.other
    #  void QIntValidator::setTop(int a0)
    one.setTop(2)
    self.assertAnswer(one.top(), 2)
    other.setTop(3)
    self.assertAnswer(other.top(), 3)

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QIntValidator::setRange(int bottom, int top)
    one.setRange(2, 3)
    self.assertAnswer(one.bottom(), 2)
    self.assertAnswer(one.top(), 3)
    other.setRange(3, 5)
    self.assertAnswer(other.bottom(), 3)
    self.assertAnswer(other.top(), 5)

  def test_made(self) -> None:
    """What a new QIntValidator answers."""
    #  QIntValidator::QIntValidator(QObject *parent)
    parent = QObject()
    made = QIntValidator(parent)
    parent2 = QObject()
    made = QIntValidator(parent2)
    made = QIntValidator()
    #  QIntValidator::QIntValidator(int bottom, int top, QObject *parent)
    parent3 = QObject()
    made = QIntValidator(2, 3, parent3)
    self.assertAnswer(made.bottom(), 2)
    self.assertAnswer(made.top(), 3)
    parent4 = QObject()
    made = QIntValidator(3, 5, parent4)
    self.assertAnswer(made.bottom(), 3)
    self.assertAnswer(made.top(), 5)
    made = QIntValidator(2, 3)
    self.assertAnswer(made.bottom(), 2)
    self.assertAnswer(made.top(), 3)

  def test_bottom_changed(self) -> None:
    """What 'bottomChanged' answers."""
    one, other = self.one, self.other
    #  void QIntValidator::bottomChanged(int bottom)
    self.assertEmits(one.bottomChanged, (2,), (2,))
    self.assertEmits(other.bottomChanged, (3,), (3,))

  def test_top_changed(self) -> None:
    """What 'topChanged' answers."""
    one, other = self.one, self.other
    #  void QIntValidator::topChanged(int top)
    self.assertEmits(one.topChanged, (2,), (2,))
    self.assertEmits(other.topChanged, (3,), (3,))

class TestQIntValidatorOfQt(TestQIntValidator):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
