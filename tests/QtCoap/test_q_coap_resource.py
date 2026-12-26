"""
TestQCoapResource asks each function of QCoapResource what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCoap import QCoapResource
from cutienator.QtNetwork import QHostAddress

from tests.charon_test import CharonTest


class TestQCoapResource(CharonTest):
  """The functions of QCoapResource."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCoapResource()
    self.other = QCoapResource()

  def test_host(self) -> None:
    """What 'host' answers."""
    one, other = self.one, self.other
    #  QHostAddress QCoapResource::host() const
    self.assertAnswer(one.host(), QHostAddress())
    self.assertAnswer(other.host(), QHostAddress())

  def test_path(self) -> None:
    """What 'path' answers."""
    one, other = self.one, self.other
    #  QString QCoapResource::path() const
    self.assertAnswer(one.path(), '')
    self.assertAnswer(other.path(), '')

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QCoapResource::title() const
    self.assertAnswer(one.title(), '')
    self.assertAnswer(other.title(), '')

  def test_observable(self) -> None:
    """What 'observable' answers."""
    one, other = self.one, self.other
    #  bool QCoapResource::observable() const
    self.assertAnswer(one.observable(), False)
    self.assertAnswer(other.observable(), False)

  def test_resource_type(self) -> None:
    """What 'resourceType' answers."""
    one, other = self.one, self.other
    #  QString QCoapResource::resourceType() const
    self.assertAnswer(one.resourceType(), '')
    self.assertAnswer(other.resourceType(), '')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    one, other = self.one, self.other
    #  QString QCoapResource::interface() const
    self.assertAnswer(one.interface(), '')
    self.assertAnswer(other.interface(), '')

  def test_maximum_size(self) -> None:
    """What 'maximumSize' answers."""
    one, other = self.one, self.other
    #  int QCoapResource::maximumSize() const
    self.assertAnswer(one.maximumSize(), -1)
    self.assertAnswer(other.maximumSize(), -1)

  def test_content_format(self) -> None:
    """What 'contentFormat' answers."""
    one, other = self.one, self.other
    #  uint QCoapResource::contentFormat() const
    self.assertAnswer(one.contentFormat(), 0)
    self.assertAnswer(other.contentFormat(), 0)

  def test_set_host(self) -> None:
    """What 'setHost' answers."""
    one, other = self.one, self.other
    #  void QCoapResource::setHost(const QHostAddress &host)
    one.setHost(QHostAddress(2))
    self.assertAnswer(one.host(), QHostAddress('0.0.0.2'))
    other.setHost(QHostAddress())

  def test_set_path(self) -> None:
    """What 'setPath' answers."""
    one, other = self.one, self.other
    #  void QCoapResource::setPath(const QString &path)
    one.setPath('Hello World')
    self.assertAnswer(one.path(), 'Hello World')
    other.setPath('abcdefgh')
    self.assertAnswer(other.path(), 'abcdefgh')

  def test_set_title(self) -> None:
    """What 'setTitle' answers."""
    one, other = self.one, self.other
    #  void QCoapResource::setTitle(const QString &title)
    one.setTitle('Hello World')
    self.assertAnswer(one.title(), 'Hello World')
    other.setTitle('abcdefgh')
    self.assertAnswer(other.title(), 'abcdefgh')

  def test_set_observable(self) -> None:
    """What 'setObservable' answers."""
    one, other = self.one, self.other
    #  void QCoapResource::setObservable(bool observable)
    one.setObservable(True)
    self.assertAnswer(one.observable(), True)
    other.setObservable(False)

  def test_set_resource_type(self) -> None:
    """What 'setResourceType' answers."""
    one, other = self.one, self.other
    #  void QCoapResource::setResourceType(const QString &resourceType)
    one.setResourceType('Hello World')
    self.assertAnswer(one.resourceType(), 'Hello World')
    other.setResourceType('abcdefgh')
    self.assertAnswer(other.resourceType(), 'abcdefgh')

  def test_set_interface(self) -> None:
    """What 'setInterface' answers."""
    one, other = self.one, self.other
    #  void QCoapResource::setInterface(const QString &interface)
    one.setInterface('Hello World')
    self.assertAnswer(one.interface(), 'Hello World')
    other.setInterface('abcdefgh')
    self.assertAnswer(other.interface(), 'abcdefgh')

  def test_set_maximum_size(self) -> None:
    """What 'setMaximumSize' answers."""
    one, other = self.one, self.other
    #  void QCoapResource::setMaximumSize(int maximumSize)
    one.setMaximumSize(2)
    self.assertAnswer(one.maximumSize(), 2)
    other.setMaximumSize(3)
    self.assertAnswer(other.maximumSize(), 3)

  def test_set_content_format(self) -> None:
    """What 'setContentFormat' answers."""
    one, other = self.one, self.other
    #  void QCoapResource::setContentFormat(uint contentFormat)
    one.setContentFormat(2)
    self.assertAnswer(one.contentFormat(), 2)
    other.setContentFormat(3)
    self.assertAnswer(other.contentFormat(), 3)

  def test_made(self) -> None:
    """What a new QCoapResource answers."""
    one, other = self.one, self.other
    #  QCoapResource::QCoapResource()
    made = QCoapResource()
    #  QCoapResource::QCoapResource(const QCoapResource &other)
    made = QCoapResource(other)
    made = QCoapResource(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCoapResource::swap(QCoapResource &other)
    one.swap(other)
    other.swap(one)
