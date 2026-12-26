"""
TestQValidator asks each function of QValidator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLocale
from cutienator.QtGui import QGuiApplication, QIntValidator, QValidator

from tests.charon_test import CharonTest


class TestQValidator(CharonTest):
  """The functions of QValidator."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QIntValidator(2, 40)
    self.other = QIntValidator(-3, 7)

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QValidator::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QValidator.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QValidator.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QValidator.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QValidator.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QValidator::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_set_locale(self) -> None:
    """What 'setLocale' answers."""
    one, other = self.one, self.other
    #  void QValidator::setLocale(const QLocale &locale)
    one.setLocale(QLocale(QLocale.Language.German, QLocale.Country.Germany))
    self.assertAnswer(one.locale(), QLocale('de_DE'))
    other.setLocale(
        QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))
    self.assertAnswer(other.locale(), QLocale('en_US'))

  def test_changed(self) -> None:
    """What 'changed' answers."""
    one, other = self.one, self.other
    #  void QValidator::changed()
    self.assertEmits(one.changed, (), ())
    self.assertEmits(other.changed, (), ())

class TestQValidatorOfQt(TestQValidator):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
