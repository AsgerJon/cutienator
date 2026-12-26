"""
TestQGeoCodingManagerEngine asks each function of QGeoCodingManagerEngine
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLocale, QMap, QObject, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QGeoCodeReply, QGeoCodingManagerEngine

from tests.charon_test import CharonTest


class TestQGeoCodingManagerEngine(CharonTest):
  """The functions of QGeoCodingManagerEngine."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoCodingManagerEngine(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.other = QGeoCodingManagerEngine(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))

  def test_set_locale(self) -> None:
    """What 'setLocale' answers."""
    one, other = self.one, self.other
    #  void QGeoCodingManagerEngine::setLocale(const QLocale &locale)
    one.setLocale(QLocale(QLocale.Language.German, QLocale.Country.Germany))
    self.assertAnswer(one.locale(), QLocale('de_DE'))
    other.setLocale(
        QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))
    self.assertAnswer(other.locale(), QLocale('en_US'))

  def test_made(self) -> None:
    """What a new QGeoCodingManagerEngine answers."""
    #  QGeoCodingManagerEngine::QGeoCodingManagerEngine(const QVariantMap
    #      &parameters, QObject *parent)
    parent = QObject()
    made = QGeoCodingManagerEngine(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}),
        parent)
    parent2 = QObject()
    made = QGeoCodingManagerEngine(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}),
        parent2)
    made = QGeoCodingManagerEngine(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))

  def test_finished(self) -> None:
    """What 'finished' answers."""
    one, other = self.one, self.other
    #  void QGeoCodingManagerEngine::finished(QGeoCodeReply *reply)
    reply = QGeoCodeReply()
    self.assertEmits(one.finished, (reply,), (reply,))
    reply2 = QGeoCodeReply()
    self.assertEmits(other.finished, (reply2,), (reply2,))

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QGeoCodingManagerEngine::errorOccurred(QGeoCodeReply *reply,
    #      QGeoCodeReply::Error error, const QString &errorString)
    reply = QGeoCodeReply()
    self.assertEmits(
        one.errorOccurred,
        (reply, QGeoCodeReply.Error.EngineNotSetError, 'Hello World'),
        (reply, QGeoCodeReply.Error.EngineNotSetError, 'Hello World'))
    reply2 = QGeoCodeReply()
    self.assertEmits(
        other.errorOccurred,
        (reply2, QGeoCodeReply.Error.UnknownError, 'abcdefgh'),
        (reply2, QGeoCodeReply.Error.UnknownError, 'abcdefgh'))
    reply3 = QGeoCodeReply()
    self.assertEmits(
        one.errorOccurred,
        (reply3, QGeoCodeReply.Error.EngineNotSetError),
        (reply3, QGeoCodeReply.Error.EngineNotSetError, ''))

class TestQGeoCodingManagerEngineOfQt(TestQGeoCodingManagerEngine):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
