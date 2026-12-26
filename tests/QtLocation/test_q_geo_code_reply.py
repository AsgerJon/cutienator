"""
TestQGeoCodeReply asks each function of QGeoCodeReply what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QGeoCodeReply
from cutienator.QtPositioning import QGeoLocation, QGeoShape

from tests.charon_test import CharonTest


class TestQGeoCodeReply(CharonTest):
  """The functions of QGeoCodeReply."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoCodeReply()
    self.other = QGeoCodeReply()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGeoCodeReply::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGeoCodeReply.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGeoCodeReply.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGeoCodeReply.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGeoCodeReply.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGeoCodeReply::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_finished(self) -> None:
    """What 'isFinished' answers."""
    one, other = self.one, self.other
    #  bool QGeoCodeReply::isFinished() const
    self.assertAnswer(one.isFinished(), False)
    self.assertAnswer(other.isFinished(), False)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  Error QGeoCodeReply::error() const
    self.assertAnswer(one.error(), QGeoCodeReply.Error.NoError)
    self.assertAnswer(other.error(), QGeoCodeReply.Error.NoError)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QGeoCodeReply::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_viewport(self) -> None:
    """What 'viewport' answers."""
    one, other = self.one, self.other
    #  QGeoShape QGeoCodeReply::viewport() const
    given = one.viewport()
    self.assertIs(type(given), QGeoShape)
    given = other.viewport()
    self.assertIs(type(given), QGeoShape)

  def test_locations(self) -> None:
    """What 'locations' answers."""
    one, other = self.one, self.other
    #  QList<QGeoLocation> QGeoCodeReply::locations() const
    self.assertEqual(len(one.locations()), 0)
    self.assertEqual(len(other.locations()), 0)

  def test_limit(self) -> None:
    """What 'limit' answers."""
    one, other = self.one, self.other
    #  qsizetype QGeoCodeReply::limit() const
    self.assertAnswer(one.limit(), -1)
    self.assertAnswer(other.limit(), -1)

  def test_offset(self) -> None:
    """What 'offset' answers."""
    one, other = self.one, self.other
    #  qsizetype QGeoCodeReply::offset() const
    self.assertAnswer(one.offset(), 0)
    self.assertAnswer(other.offset(), 0)

  def test_set_error(self) -> None:
    """What 'setError' answers."""
    one, other = self.one, self.other
    #  void QGeoCodeReply::setError(Error error, const QString &errorString)
    one.setError(QGeoCodeReply.Error.EngineNotSetError, 'Hello World')
    self.assertAnswer(one.isFinished(), True)
    self.assertAnswer(one.error(), QGeoCodeReply.Error.EngineNotSetError)
    self.assertAnswer(one.errorString(), 'Hello World')
    other.setError(QGeoCodeReply.Error.UnknownError, 'abcdefgh')
    self.assertAnswer(other.isFinished(), True)
    self.assertAnswer(other.error(), QGeoCodeReply.Error.UnknownError)
    self.assertAnswer(other.errorString(), 'abcdefgh')

  def test_set_finished(self) -> None:
    """What 'setFinished' answers."""
    one, other = self.one, self.other
    #  void QGeoCodeReply::setFinished(bool finished)
    one.setFinished(True)
    self.assertAnswer(one.isFinished(), True)
    other.setFinished(False)

  def test_set_viewport(self) -> None:
    """What 'setViewport' answers."""
    one, other = self.one, self.other
    #  void QGeoCodeReply::setViewport(const QGeoShape &viewport)
    one.setViewport(QGeoShape())
    other.setViewport(QGeoShape())

  def test_set_locations(self) -> None:
    """What 'setLocations' answers."""
    one, other = self.one, self.other
    #  void QGeoCodeReply::setLocations(const QList<QGeoLocation> &locations)
    one.setLocations(
        QList[QGeoLocation](
            [QGeoLocation(), QGeoLocation(), QGeoLocation()]))
    self.assertEqual(len(one.locations()), 3)
    other.setLocations(
        QList[QGeoLocation](
            [QGeoLocation(), QGeoLocation(), QGeoLocation()]))
    self.assertEqual(len(other.locations()), 3)

  def test_set_limit(self) -> None:
    """What 'setLimit' answers."""
    one, other = self.one, self.other
    #  void QGeoCodeReply::setLimit(qsizetype limit)
    one.setLimit(2)
    self.assertAnswer(one.limit(), 2)
    other.setLimit(3)
    self.assertAnswer(other.limit(), 3)

  def test_set_offset(self) -> None:
    """What 'setOffset' answers."""
    one, other = self.one, self.other
    #  void QGeoCodeReply::setOffset(qsizetype offset)
    one.setOffset(2)
    self.assertAnswer(one.offset(), 2)
    other.setOffset(3)
    self.assertAnswer(other.offset(), 3)

  def test_made(self) -> None:
    """What a new QGeoCodeReply answers."""
    #  QGeoCodeReply::QGeoCodeReply(Error error, const QString &errorString,
    #      QObject *parent)
    parent = QObject()
    made = QGeoCodeReply(
        QGeoCodeReply.Error.EngineNotSetError, 'Hello World', parent)
    self.assertAnswer(made.isFinished(), True)
    self.assertAnswer(made.error(), QGeoCodeReply.Error.EngineNotSetError)
    self.assertAnswer(made.errorString(), 'Hello World')
    parent2 = QObject()
    made = QGeoCodeReply(
        QGeoCodeReply.Error.UnknownError, 'abcdefgh', parent2)
    self.assertAnswer(made.isFinished(), True)
    self.assertAnswer(made.error(), QGeoCodeReply.Error.UnknownError)
    self.assertAnswer(made.errorString(), 'abcdefgh')
    made = QGeoCodeReply(
        QGeoCodeReply.Error.EngineNotSetError, 'Hello World')
    self.assertAnswer(made.isFinished(), True)
    self.assertAnswer(made.error(), QGeoCodeReply.Error.EngineNotSetError)
    self.assertAnswer(made.errorString(), 'Hello World')
    #  QGeoCodeReply::QGeoCodeReply(QObject *parent)
    parent3 = QObject()
    made = QGeoCodeReply(parent3)
    parent4 = QObject()
    made = QGeoCodeReply(parent4)
    made = QGeoCodeReply()

  def test_abort(self) -> None:
    """What 'abort' answers."""
    one, other = self.one, self.other
    #  void QGeoCodeReply::abort()
    one.abort()
    self.assertAnswer(one.isFinished(), True)
    other.abort()
    self.assertAnswer(other.isFinished(), True)

  def test_finished(self) -> None:
    """What 'finished' answers."""
    one, other = self.one, self.other
    #  void QGeoCodeReply::finished()
    self.assertEmits(one.finished, (), ())
    self.assertEmits(other.finished, (), ())

  def test_aborted(self) -> None:
    """What 'aborted' answers."""
    one, other = self.one, self.other
    #  void QGeoCodeReply::aborted()
    self.assertEmits(one.aborted, (), ())
    self.assertEmits(other.aborted, (), ())

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QGeoCodeReply::errorOccurred(QGeoCodeReply::Error error, const
    #      QString &errorString)
    self.assertEmits(
        one.errorOccurred,
        (QGeoCodeReply.Error.EngineNotSetError, 'Hello World'),
        (QGeoCodeReply.Error.EngineNotSetError, 'Hello World'))
    self.assertEmits(
        other.errorOccurred,
        (QGeoCodeReply.Error.UnknownError, 'abcdefgh'),
        (QGeoCodeReply.Error.UnknownError, 'abcdefgh'))
    self.assertEmits(
        one.errorOccurred,
        (QGeoCodeReply.Error.EngineNotSetError,),
        (QGeoCodeReply.Error.EngineNotSetError, ''))

  def test_add_location(self) -> None:
    """What 'addLocation' answers."""
    one, other = self.one, self.other
    #  void QGeoCodeReply::addLocation(const QGeoLocation &location)
    one.addLocation(QGeoLocation())
    self.assertEqual(len(one.locations()), 1)
    other.addLocation(QGeoLocation())
    self.assertEqual(len(other.locations()), 1)

class TestQGeoCodeReplyOfQt(TestQGeoCodeReply):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
