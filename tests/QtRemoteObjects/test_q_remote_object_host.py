"""
TestQRemoteObjectHost asks each function of QRemoteObjectHost what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QUrl
from cutienator.QtRemoteObjects import QRemoteObjectHost
from cutienator.QtRemoteObjects import QRemoteObjectHostBase

from tests.charon_test import CharonTest


class TestQRemoteObjectHost(CharonTest):
  """The functions of QRemoteObjectHost."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRemoteObjectHost()
    self.other = QRemoteObjectHost()

  def test_host_url(self) -> None:
    """What 'hostUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QRemoteObjectHost::hostUrl() const
    self.assertAnswer(one.hostUrl(), QUrl())
    self.assertAnswer(other.hostUrl(), QUrl())

  def test_set_host_url(self) -> None:
    """What 'setHostUrl' answers."""
    one, other = self.one, self.other
    #  bool QRemoteObjectHost::setHostUrl(const QUrl &hostAddress,
    #      AllowedSchemas allowedSchemas)
    self.assertAnswer(
        one.setHostUrl(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            QRemoteObjectHostBase.AllowedSchemas.AllowExternalRegistration),
        True)
    self.assertAnswer(
        one.hostUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        other.setHostUrl(
            QUrl('file:///home/me/notes.txt'),
            QRemoteObjectHostBase.AllowedSchemas.AllowExternalRegistration),
        True)
    self.assertAnswer(other.hostUrl(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        one.setHostUrl(
            QUrl('http://example.com/'),
            QRemoteObjectHostBase.AllowedSchemas.AllowExternalRegistration),
        False)
    self.assertAnswer(
        other.setHostUrl(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            QRemoteObjectHostBase.AllowedSchemas.AllowExternalRegistration),
        False)
    self.assertAnswer(
        one.setHostUrl(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        False)

  def test_made(self) -> None:
    """What a new QRemoteObjectHost answers."""
    #  QRemoteObjectHost::QRemoteObjectHost(QObject *parent)
    parent3 = QObject()
    made = QRemoteObjectHost(parent3)
    parent4 = QObject()
    made = QRemoteObjectHost(parent4)
    made = QRemoteObjectHost()
    #  QRemoteObjectHost::QRemoteObjectHost(const QUrl &address, const QUrl
    #      &registryAddress, AllowedSchemas allowedSchemas, QObject *parent)
    parent5 = QObject()
    made = QRemoteObjectHost(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QUrl('file:///home/me/notes.txt'),
        QRemoteObjectHostBase.AllowedSchemas.AllowExternalRegistration,
        parent5)
    self.assertAnswer(
        made.hostUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    parent6 = QObject()
    made = QRemoteObjectHost(
        QUrl('file:///home/me/notes.txt'),
        QUrl('http://example.com/'),
        QRemoteObjectHostBase.AllowedSchemas.AllowExternalRegistration,
        parent6)
    self.assertAnswer(made.hostUrl(), QUrl('file:///home/me/notes.txt'))
    made = QRemoteObjectHost(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    made = QRemoteObjectHost(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QUrl('file:///home/me/notes.txt'))
    made = QRemoteObjectHost(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QUrl('file:///home/me/notes.txt'),
        QRemoteObjectHostBase.AllowedSchemas.AllowExternalRegistration)
    self.assertAnswer(
        made.hostUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    #  QRemoteObjectHost::QRemoteObjectHost(const QUrl &address, QObject
    #      *parent)
    parent7 = QObject()
    made = QRemoteObjectHost(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'), parent7)
    parent8 = QObject()
    made = QRemoteObjectHost(QUrl('file:///home/me/notes.txt'), parent8)

  def test_host_url_changed(self) -> None:
    """What 'hostUrlChanged' answers."""
    one, other = self.one, self.other
    #  void QRemoteObjectHost::hostUrlChanged()
    self.assertEmits(one.hostUrlChanged, (), ())
    self.assertEmits(other.hostUrlChanged, (), ())

class TestQRemoteObjectHostOfQt(TestQRemoteObjectHost):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
