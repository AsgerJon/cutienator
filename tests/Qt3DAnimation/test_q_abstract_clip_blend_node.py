"""
TestQAbstractClipBlendNode asks each function of QAbstractClipBlendNode what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAbstractClipBlendNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractClipBlendNode(CharonTest):
  """The functions of QAbstractClipBlendNode."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QAbstractClipBlendNode::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QAbstractClipBlendNode.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractClipBlendNode.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAbstractClipBlendNode.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractClipBlendNode.tr('Hello World', 'abcdefgh'), 'Hello World')
