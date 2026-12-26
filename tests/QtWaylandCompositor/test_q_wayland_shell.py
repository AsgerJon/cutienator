"""
TestQWaylandShell asks each function of QWaylandShell what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandShell, QWaylandWlShell

from tests.charon_test import CharonTest


class TestQWaylandShell(CharonTest):
  """The functions of QWaylandShell."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandWlShell()
    self.other = QWaylandWlShell()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandShell::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandShell.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandShell.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandShell.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandShell.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandShell::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_focus_policy(self) -> None:
    """What 'focusPolicy' answers."""
    one, other = self.one, self.other
    #  FocusPolicy QWaylandShell::focusPolicy() const
    self.assertAnswer(
        one.focusPolicy(), QWaylandShell.FocusPolicy.AutomaticFocus)
    self.assertAnswer(
        other.focusPolicy(), QWaylandShell.FocusPolicy.AutomaticFocus)

  def test_set_focus_policy(self) -> None:
    """What 'setFocusPolicy' answers."""
    one, other = self.one, self.other
    #  void QWaylandShell::setFocusPolicy(FocusPolicy focusPolicy)
    one.setFocusPolicy(QWaylandShell.FocusPolicy.ManualFocus)
    self.assertAnswer(
        one.focusPolicy(), QWaylandShell.FocusPolicy.ManualFocus)
    other.setFocusPolicy(QWaylandShell.FocusPolicy.ManualFocus)
    self.assertAnswer(
        other.focusPolicy(), QWaylandShell.FocusPolicy.ManualFocus)

  def test_focus_policy_changed(self) -> None:
    """What 'focusPolicyChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandShell::focusPolicyChanged()
    self.assertEmits(one.focusPolicyChanged, (), ())
    self.assertEmits(other.focusPolicyChanged, (), ())
