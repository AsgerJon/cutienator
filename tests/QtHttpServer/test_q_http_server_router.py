"""
TestQHttpServerRouter asks each function of QHttpServerRouter what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaType
from cutienator.QtHttpServer import QHttpServer, QHttpServerRouter

from tests.charon_test import CharonTest


class TestQHttpServerRouter(CharonTest):
  """The functions of QHttpServerRouter."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QHttpServer()
    otherHolder = self.otherHolder = QHttpServer()
    self.one = oneHolder.router()
    self.other = otherHolder.router()

  def test_remove_converter(self) -> None:
    """What 'removeConverter' answers."""
    one, other = self.one, self.other
    #  void QHttpServerRouter::removeConverter(QMetaType metaType)
    one.removeConverter(QMetaType.fromName(b'QString'))
    other.removeConverter(QMetaType.fromName(b'int'))

  def test_clear_converters(self) -> None:
    """What 'clearConverters' answers."""
    one, other = self.one, self.other
    #  void QHttpServerRouter::clearConverters()
    one.clearConverters()
    other.clearConverters()
