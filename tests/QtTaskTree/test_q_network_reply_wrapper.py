"""
TestQNetworkReplyWrapper asks each function of QNetworkReplyWrapper what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtTaskTree import QNetworkReplyWrapper

from tests.charon_test import CharonTest


class TestQNetworkReplyWrapper(CharonTest):
  """The functions of QNetworkReplyWrapper."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNetworkReplyWrapper()
    self.other = QNetworkReplyWrapper()

  def test_made(self) -> None:
    """What a new QNetworkReplyWrapper answers."""
    #  QtTaskTree::QNetworkReplyWrapper::QNetworkReplyWrapper()
    made = QNetworkReplyWrapper()
    #  QtTaskTree::QNetworkReplyWrapper::QNetworkReplyWrapper(QObject
    #      *parent)
    parent3 = QObject()
    made = QNetworkReplyWrapper(parent3)
    parent4 = QObject()
    made = QNetworkReplyWrapper(parent4)

  def test_started(self) -> None:
    """What 'started' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QNetworkReplyWrapper::started()
    self.assertEmits(one.started, (), ())
    self.assertEmits(other.started, (), ())

  def test_download_progress(self) -> None:
    """What 'downloadProgress' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QNetworkReplyWrapper::downloadProgress(qint64
    #      bytesReceived, qint64 bytesTotal)
    self.assertEmits(one.downloadProgress, (2, 3), (2, 3))
    self.assertEmits(other.downloadProgress, (3, 5), (3, 5))

class TestQNetworkReplyWrapperOfQt(TestQNetworkReplyWrapper):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
