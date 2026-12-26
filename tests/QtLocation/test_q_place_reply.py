"""
TestQPlaceReply asks each function of QPlaceReply what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceReply

from tests.charon_test import CharonTest


class TestQPlaceReply(CharonTest):
  """The functions of QPlaceReply."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceReply()
    self.other = QPlaceReply()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPlaceReply::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPlaceReply.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QPlaceReply.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPlaceReply.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlaceReply.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPlaceReply::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_finished(self) -> None:
    """What 'isFinished' answers."""
    one, other = self.one, self.other
    #  bool QPlaceReply::isFinished() const
    self.assertAnswer(one.isFinished(), False)
    self.assertAnswer(other.isFinished(), False)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QPlaceReply::type() const
    self.assertAnswer(one.type(), QPlaceReply.Type.Reply)
    self.assertAnswer(other.type(), QPlaceReply.Type.Reply)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QPlaceReply::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  QPlaceReply::Error QPlaceReply::error() const
    self.assertAnswer(one.error(), QPlaceReply.Error.NoError)
    self.assertAnswer(other.error(), QPlaceReply.Error.NoError)

  def test_set_finished(self) -> None:
    """What 'setFinished' answers."""
    one, other = self.one, self.other
    #  void QPlaceReply::setFinished(bool finished)
    one.setFinished(True)
    self.assertAnswer(one.isFinished(), True)
    other.setFinished(False)

  def test_set_error(self) -> None:
    """What 'setError' answers."""
    one, other = self.one, self.other
    #  void QPlaceReply::setError(QPlaceReply::Error error, const QString
    #      &errorString)
    one.setError(QPlaceReply.Error.PlaceDoesNotExistError, 'Hello World')
    self.assertAnswer(one.errorString(), 'Hello World')
    self.assertAnswer(one.error(), QPlaceReply.Error.PlaceDoesNotExistError)
    other.setError(QPlaceReply.Error.UnknownError, 'abcdefgh')
    self.assertAnswer(other.errorString(), 'abcdefgh')
    self.assertAnswer(other.error(), QPlaceReply.Error.UnknownError)

  def test_made(self) -> None:
    """What a new QPlaceReply answers."""
    #  QPlaceReply::QPlaceReply(QObject *parent)
    parent = QObject()
    made = QPlaceReply(parent)
    parent2 = QObject()
    made = QPlaceReply(parent2)
    made = QPlaceReply()

  def test_abort(self) -> None:
    """What 'abort' answers."""
    one, other = self.one, self.other
    #  void QPlaceReply::abort()
    one.abort()
    other.abort()

  def test_finished(self) -> None:
    """What 'finished' answers."""
    one, other = self.one, self.other
    #  void QPlaceReply::finished()
    self.assertEmits(one.finished, (), ())
    self.assertEmits(other.finished, (), ())

  def test_content_updated(self) -> None:
    """What 'contentUpdated' answers."""
    one, other = self.one, self.other
    #  void QPlaceReply::contentUpdated()
    self.assertEmits(one.contentUpdated, (), ())
    self.assertEmits(other.contentUpdated, (), ())

  def test_aborted(self) -> None:
    """What 'aborted' answers."""
    one, other = self.one, self.other
    #  void QPlaceReply::aborted()
    self.assertEmits(one.aborted, (), ())
    self.assertEmits(other.aborted, (), ())

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QPlaceReply::errorOccurred(QPlaceReply::Error error, const
    #      QString &errorString)
    self.assertEmits(
        one.errorOccurred,
        (QPlaceReply.Error.PlaceDoesNotExistError, 'Hello World'),
        (QPlaceReply.Error.PlaceDoesNotExistError, 'Hello World'))
    self.assertEmits(
        other.errorOccurred,
        (QPlaceReply.Error.UnknownError, 'abcdefgh'),
        (QPlaceReply.Error.UnknownError, 'abcdefgh'))
    self.assertEmits(
        one.errorOccurred,
        (QPlaceReply.Error.PlaceDoesNotExistError,),
        (QPlaceReply.Error.PlaceDoesNotExistError, ''))

class TestQPlaceReplyOfQt(TestQPlaceReply):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
