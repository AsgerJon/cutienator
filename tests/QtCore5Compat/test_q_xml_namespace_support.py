"""
TestQXmlNamespaceSupport asks each function of QXmlNamespaceSupport what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringList
from cutienator.QtCore5Compat import QXmlNamespaceSupport

from tests.charon_test import CharonTest


class TestQXmlNamespaceSupport(CharonTest):
  """The functions of QXmlNamespaceSupport."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlNamespaceSupport()
    self.other = QXmlNamespaceSupport()

  def test_prefix(self) -> None:
    """What 'prefix' answers."""
    one, other = self.one, self.other
    #  QString QXmlNamespaceSupport::prefix(const QString &a0) const
    self.assertAnswer(one.prefix('Hello World'), '')
    self.assertAnswer(other.prefix('abcdefgh'), '')

  def test_uri(self) -> None:
    """What 'uri' answers."""
    one, other = self.one, self.other
    #  QString QXmlNamespaceSupport::uri(const QString &a0) const
    self.assertAnswer(one.uri('Hello World'), '')
    self.assertAnswer(other.uri('abcdefgh'), '')

  def test_prefixes(self) -> None:
    """What 'prefixes' answers."""
    one, other = self.one, self.other
    #  QStringList QXmlNamespaceSupport::prefixes() const
    self.assertAnswer(one.prefixes(), QStringList(['xml']))
    self.assertAnswer(other.prefixes(), QStringList(['xml']))
    #  QStringList QXmlNamespaceSupport::prefixes(const QString &a0) const
    self.assertAnswer(one.prefixes('Hello World'), QStringList([]))
    self.assertAnswer(other.prefixes('abcdefgh'), QStringList([]))

  def test_set_prefix(self) -> None:
    """What 'setPrefix' answers."""
    one, other = self.one, self.other
    #  void QXmlNamespaceSupport::setPrefix(const QString &a0, const QString
    #      &a1)
    one.setPrefix('Hello World', 'abcdefgh')
    self.assertAnswer(one.prefixes(), QStringList(['Hello World', 'xml']))
    other.setPrefix('abcdefgh', 'x=1; y=2')
    self.assertAnswer(other.prefixes(), QStringList(['abcdefgh', 'xml']))

  def test_made(self) -> None:
    """What a new QXmlNamespaceSupport answers."""
    #  QXmlNamespaceSupport::QXmlNamespaceSupport()
    made = QXmlNamespaceSupport()

  def test_push_context(self) -> None:
    """What 'pushContext' answers."""
    one, other = self.one, self.other
    #  void QXmlNamespaceSupport::pushContext()
    one.pushContext()
    other.pushContext()

  def test_pop_context(self) -> None:
    """What 'popContext' answers."""
    one, other = self.one, self.other
    #  void QXmlNamespaceSupport::popContext()
    one.popContext()
    self.assertAnswer(one.prefixes(), QStringList([]))
    other.popContext()
    self.assertAnswer(other.prefixes(), QStringList([]))

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QXmlNamespaceSupport::reset()
    one.reset()
    other.reset()
