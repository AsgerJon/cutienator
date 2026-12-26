"""
TestQPlaceManagerEngine asks each function of QPlaceManagerEngine what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QLocale, QMap, QObject, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceManagerEngine, QPlaceReply

from tests.charon_test import CharonTest


class TestQPlaceManagerEngine(CharonTest):
  """The functions of QPlaceManagerEngine."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceManagerEngine(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.other = QPlaceManagerEngine(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))

  def test_locales(self) -> None:
    """What 'locales' answers."""
    one, other = self.one, self.other
    #  QList<QLocale> QPlaceManagerEngine::locales() const
    self.assertAnswer(one.locales(), QList[QLocale]([]))
    self.assertAnswer(other.locales(), QList[QLocale]([]))

  def test_set_locales(self) -> None:
    """What 'setLocales' answers."""
    one, other = self.one, self.other
    #  void QPlaceManagerEngine::setLocales(const QList<QLocale> &locales)
    one.setLocales(
        QList[QLocale](
            [
                QLocale(QLocale.Language.German, QLocale.Country.Germany),
                QLocale(
                    QLocale.Language.English, QLocale.Country.UnitedStates),
                QLocale(QLocale.Language.Danish, QLocale.Country.Denmark)]))
    other.setLocales(
        QList[QLocale](
            [
                QLocale(
                    QLocale.Language.English, QLocale.Country.UnitedStates),
                QLocale(QLocale.Language.Danish, QLocale.Country.Denmark),
                QLocale(QLocale.Language.German, QLocale.Country.Germany)]))

  def test_made(self) -> None:
    """What a new QPlaceManagerEngine answers."""
    #  QPlaceManagerEngine::QPlaceManagerEngine(const QVariantMap
    #      &parameters, QObject *parent)
    parent = QObject()
    made = QPlaceManagerEngine(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}),
        parent)
    parent2 = QObject()
    made = QPlaceManagerEngine(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}),
        parent2)
    made = QPlaceManagerEngine(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))

  def test_finished(self) -> None:
    """What 'finished' answers."""
    one, other = self.one, self.other
    #  void QPlaceManagerEngine::finished(QPlaceReply *reply)
    reply = QPlaceReply()
    self.assertEmits(one.finished, (reply,), (reply,))
    reply2 = QPlaceReply()
    self.assertEmits(other.finished, (reply2,), (reply2,))

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QPlaceManagerEngine::errorOccurred(QPlaceReply *a0,
    #      QPlaceReply::Error error, const QString &errorString)
    a0 = QPlaceReply()
    self.assertEmits(
        one.errorOccurred,
        (a0, QPlaceReply.Error.PlaceDoesNotExistError, 'Hello World'),
        (a0, QPlaceReply.Error.PlaceDoesNotExistError, 'Hello World'))
    a02 = QPlaceReply()
    self.assertEmits(
        other.errorOccurred,
        (a02, QPlaceReply.Error.UnknownError, 'abcdefgh'),
        (a02, QPlaceReply.Error.UnknownError, 'abcdefgh'))
    a03 = QPlaceReply()
    self.assertEmits(
        one.errorOccurred,
        (a03, QPlaceReply.Error.PlaceDoesNotExistError),
        (a03, QPlaceReply.Error.PlaceDoesNotExistError, ''))

  def test_place_added(self) -> None:
    """What 'placeAdded' answers."""
    one, other = self.one, self.other
    #  void QPlaceManagerEngine::placeAdded(const QString &placeId)
    self.assertEmits(one.placeAdded, ('Hello World',), ('Hello World',))
    self.assertEmits(other.placeAdded, ('abcdefgh',), ('abcdefgh',))

  def test_place_updated(self) -> None:
    """What 'placeUpdated' answers."""
    one, other = self.one, self.other
    #  void QPlaceManagerEngine::placeUpdated(const QString &placeId)
    self.assertEmits(one.placeUpdated, ('Hello World',), ('Hello World',))
    self.assertEmits(other.placeUpdated, ('abcdefgh',), ('abcdefgh',))

  def test_place_removed(self) -> None:
    """What 'placeRemoved' answers."""
    one, other = self.one, self.other
    #  void QPlaceManagerEngine::placeRemoved(const QString &placeId)
    self.assertEmits(one.placeRemoved, ('Hello World',), ('Hello World',))
    self.assertEmits(other.placeRemoved, ('abcdefgh',), ('abcdefgh',))

  def test_category_removed(self) -> None:
    """What 'categoryRemoved' answers."""
    one, other = self.one, self.other
    #  void QPlaceManagerEngine::categoryRemoved(const QString &categoryId,
    #      const QString &parentCategoryId)
    self.assertEmits(
        one.categoryRemoved,
        ('Hello World', 'abcdefgh'),
        ('Hello World', 'abcdefgh'))
    self.assertEmits(
        other.categoryRemoved,
        ('abcdefgh', 'x=1; y=2'),
        ('abcdefgh', 'x=1; y=2'))

  def test_data_changed(self) -> None:
    """What 'dataChanged' answers."""
    one, other = self.one, self.other
    #  void QPlaceManagerEngine::dataChanged()
    self.assertEmits(one.dataChanged, (), ())
    self.assertEmits(other.dataChanged, (), ())

class TestQPlaceManagerEngineOfQt(TestQPlaceManagerEngine):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
