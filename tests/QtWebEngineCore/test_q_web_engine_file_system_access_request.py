"""
TestQWebEngineFileSystemAccessRequest asks each function of
QWebEngineFileSystemAccessRequest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineFileSystemAccessRequest

from tests.charon_test import CharonTest


class TestQWebEngineFileSystemAccessRequest(CharonTest):
  """The functions of QWebEngineFileSystemAccessRequest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineFileSystemAccessRequest()
    self.other = QWebEngineFileSystemAccessRequest()

  def test_origin(self) -> None:
    """What 'origin' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineFileSystemAccessRequest::origin() const
    self.assertAnswer(one.origin(), QUrl())
    self.assertAnswer(other.origin(), QUrl())

  def test_file_path(self) -> None:
    """What 'filePath' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineFileSystemAccessRequest::filePath() const
    self.assertAnswer(one.filePath(), QUrl())
    self.assertAnswer(other.filePath(), QUrl())

  def test_handle_type(self) -> None:
    """What 'handleType' answers."""
    one, other = self.one, self.other
    #  HandleType QWebEngineFileSystemAccessRequest::handleType() const
    self.assertAnswer(
        one.handleType(), QWebEngineFileSystemAccessRequest.HandleType.File)
    self.assertAnswer(
        other.handleType(),
        QWebEngineFileSystemAccessRequest.HandleType.File)

  def test_access_flags(self) -> None:
    """What 'accessFlags' answers."""
    one, other = self.one, self.other
    #  AccessFlags QWebEngineFileSystemAccessRequest::accessFlags() const
    self.assertAnswer(
        one.accessFlags(), QWebEngineFileSystemAccessRequest.AccessFlags(0))
    self.assertAnswer(
        other.accessFlags(),
        QWebEngineFileSystemAccessRequest.AccessFlags(0))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QWebEngineFileSystemAccessRequest &lhs, const
    #      QWebEngineFileSystemAccessRequest &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QWebEngineFileSystemAccessRequest(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QWebEngineFileSystemAccessRequest &lhs, const
    #      QWebEngineFileSystemAccessRequest &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QWebEngineFileSystemAccessRequest(), False)

  def test_made(self) -> None:
    """What a new QWebEngineFileSystemAccessRequest answers."""
    one, other = self.one, self.other
    #  QWebEngineFileSystemAccessRequest::QWebEngineFileSystemAccessRequest()
    made = QWebEngineFileSystemAccessRequest()
    #  QWebEngineFileSystemAccessRequest::QWebEngineFileSystemAccessRequest(c
    #      onst QWebEngineFileSystemAccessRequest &other)
    made = QWebEngineFileSystemAccessRequest(other)
    made = QWebEngineFileSystemAccessRequest(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QWebEngineFileSystemAccessRequest::swap(
    #      QWebEngineFileSystemAccessRequest &other)
    one.swap(other)
    other.swap(one)

  def test_accept(self) -> None:
    """What 'accept' answers."""
    one, other = self.one, self.other
    #  void QWebEngineFileSystemAccessRequest::accept()
    one.accept()
    other.accept()

  def test_reject(self) -> None:
    """What 'reject' answers."""
    one, other = self.one, self.other
    #  void QWebEngineFileSystemAccessRequest::reject()
    one.reject()
    other.reject()
