"""
TestQGeoRouteReply asks each function of QGeoRouteReply what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QGeoRoute, QGeoRouteReply, QGeoRouteRequest

from tests.charon_test import CharonTest


class TestQGeoRouteReply(CharonTest):
  """The functions of QGeoRouteReply."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoRouteReply(QGeoRouteRequest())
    self.other = QGeoRouteReply(QGeoRouteRequest())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGeoRouteReply::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGeoRouteReply.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGeoRouteReply.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGeoRouteReply.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGeoRouteReply.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGeoRouteReply::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_finished(self) -> None:
    """What 'isFinished' answers."""
    one, other = self.one, self.other
    #  bool QGeoRouteReply::isFinished() const
    self.assertAnswer(one.isFinished(), False)
    self.assertAnswer(other.isFinished(), False)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  Error QGeoRouteReply::error() const
    self.assertAnswer(one.error(), QGeoRouteReply.Error.NoError)
    self.assertAnswer(other.error(), QGeoRouteReply.Error.NoError)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QGeoRouteReply::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_request(self) -> None:
    """What 'request' answers."""
    one, other = self.one, self.other
    #  QGeoRouteRequest QGeoRouteReply::request() const
    given = one.request()
    self.assertIs(type(given), QGeoRouteRequest)
    given = other.request()
    self.assertIs(type(given), QGeoRouteRequest)

  def test_routes(self) -> None:
    """What 'routes' answers."""
    one, other = self.one, self.other
    #  QList<QGeoRoute> QGeoRouteReply::routes() const
    self.assertEqual(len(one.routes()), 0)
    self.assertEqual(len(other.routes()), 0)

  def test_set_error(self) -> None:
    """What 'setError' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteReply::setError(Error error, const QString &errorString)
    one.setError(QGeoRouteReply.Error.EngineNotSetError, 'Hello World')
    self.assertAnswer(one.isFinished(), True)
    self.assertAnswer(one.error(), QGeoRouteReply.Error.EngineNotSetError)
    self.assertAnswer(one.errorString(), 'Hello World')
    other.setError(QGeoRouteReply.Error.UnknownError, 'abcdefgh')
    self.assertAnswer(other.isFinished(), True)
    self.assertAnswer(other.error(), QGeoRouteReply.Error.UnknownError)
    self.assertAnswer(other.errorString(), 'abcdefgh')

  def test_set_finished(self) -> None:
    """What 'setFinished' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteReply::setFinished(bool finished)
    one.setFinished(True)
    self.assertAnswer(one.isFinished(), True)
    other.setFinished(False)

  def test_set_routes(self) -> None:
    """What 'setRoutes' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteReply::setRoutes(const QList<QGeoRoute> &routes)
    one.setRoutes(
        QList[QGeoRoute](
            [
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute()]))
    self.assertEqual(len(one.routes()), 8)
    other.setRoutes(
        QList[QGeoRoute](
            [
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute()]))
    self.assertEqual(len(other.routes()), 8)

  def test_made(self) -> None:
    """What a new QGeoRouteReply answers."""
    #  QGeoRouteReply::QGeoRouteReply(Error error, const QString
    #      &errorString, QObject *parent)
    parent = QObject()
    made = QGeoRouteReply(
        QGeoRouteReply.Error.EngineNotSetError, 'Hello World', parent)
    self.assertAnswer(made.isFinished(), True)
    self.assertAnswer(made.error(), QGeoRouteReply.Error.EngineNotSetError)
    self.assertAnswer(made.errorString(), 'Hello World')
    parent2 = QObject()
    made = QGeoRouteReply(
        QGeoRouteReply.Error.UnknownError, 'abcdefgh', parent2)
    self.assertAnswer(made.isFinished(), True)
    self.assertAnswer(made.error(), QGeoRouteReply.Error.UnknownError)
    self.assertAnswer(made.errorString(), 'abcdefgh')
    made = QGeoRouteReply(
        QGeoRouteReply.Error.EngineNotSetError, 'Hello World')
    self.assertAnswer(made.isFinished(), True)
    self.assertAnswer(made.error(), QGeoRouteReply.Error.EngineNotSetError)
    self.assertAnswer(made.errorString(), 'Hello World')
    #  QGeoRouteReply::QGeoRouteReply(const QGeoRouteRequest &request,
    #      QObject *parent)
    parent3 = QObject()
    made = QGeoRouteReply(QGeoRouteRequest(), parent3)
    parent4 = QObject()
    made = QGeoRouteReply(QGeoRouteRequest(), parent4)
    made = QGeoRouteReply(QGeoRouteRequest())

  def test_abort(self) -> None:
    """What 'abort' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteReply::abort()
    one.abort()
    other.abort()

  def test_finished(self) -> None:
    """What 'finished' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteReply::finished()
    self.assertEmits(one.finished, (), ())
    self.assertEmits(other.finished, (), ())

  def test_aborted(self) -> None:
    """What 'aborted' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteReply::aborted()
    self.assertEmits(one.aborted, (), ())
    self.assertEmits(other.aborted, (), ())

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteReply::errorOccurred(QGeoRouteReply::Error error, const
    #      QString &errorString)
    self.assertEmits(
        one.errorOccurred,
        (QGeoRouteReply.Error.EngineNotSetError, 'Hello World'),
        (QGeoRouteReply.Error.EngineNotSetError, 'Hello World'))
    self.assertEmits(
        other.errorOccurred,
        (QGeoRouteReply.Error.UnknownError, 'abcdefgh'),
        (QGeoRouteReply.Error.UnknownError, 'abcdefgh'))
    self.assertEmits(
        one.errorOccurred,
        (QGeoRouteReply.Error.EngineNotSetError,),
        (QGeoRouteReply.Error.EngineNotSetError, ''))

  def test_add_routes(self) -> None:
    """What 'addRoutes' answers."""
    one, other = self.one, self.other
    #  void QGeoRouteReply::addRoutes(const QList<QGeoRoute> &routes)
    one.addRoutes(
        QList[QGeoRoute](
            [
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute()]))
    self.assertEqual(len(one.routes()), 8)
    other.addRoutes(
        QList[QGeoRoute](
            [
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute(),
                QGeoRoute()]))
    self.assertEqual(len(other.routes()), 8)

class TestQGeoRouteReplyOfQt(TestQGeoRouteReply):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
