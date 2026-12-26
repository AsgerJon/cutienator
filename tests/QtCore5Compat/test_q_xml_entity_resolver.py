"""
TestQXmlEntityResolver asks each function of QXmlEntityResolver what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore5Compat import QXmlDefaultHandler, QXmlEntityResolver

from tests.charon_test import CharonTest


class TestQXmlEntityResolver(CharonTest):
  """The functions of QXmlEntityResolver."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlDefaultHandler()
    self.other = QXmlDefaultHandler()

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QXmlEntityResolver::errorString() const
    self.assertAnswer(one.errorString(), 'error triggered by consumer')
    self.assertAnswer(other.errorString(), 'error triggered by consumer')

class TestQXmlEntityResolverOfQt(TestQXmlEntityResolver):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
