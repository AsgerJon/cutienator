"""
TestCuteQDBusReply tests the cute QDBusReply of QtDBus, written by hand.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from worktoy.work_test import BaseTest

from cutienator.QtDBus import QDBusReply


class _Error:
  """A made-up QDBusError: valid when it names an error."""

  def __init__(self, name: str = '', message: str = '') -> None:
    self._name, self._message = name, message

  def isValid(self) -> bool:
    return True if self._name else False

  def name(self) -> str:
    return self._name

  def message(self) -> str:
    return self._message


class TestCuteQDBusReply(BaseTest):
  """A reply that succeeded gives its value; one that failed raises,
  naming the error, where Qt would give a value made from nothing."""

  def test_succeeded(self) -> None:
    """The value, an error that is none, and the value shown."""
    error = _Error()
    reply = QDBusReply(':1.42', error)
    self.assertTrue(reply.isValid())
    self.assertEqual(reply.value(), ':1.42')
    self.assertIs(reply.error(), error)
    self.assertEqual(str(reply), "QDBusReply(':1.42')")

  def test_nothing_given(self) -> None:
    """A call that gives nothing, as 'startService', gives None."""
    self.assertIsNone(QDBusReply(None, _Error()).value())

  def test_failed(self) -> None:
    """'value' raises, naming the error; the error is there."""
    error = _Error('org.freedesktop.DBus.Error.NameHasNoOwner', 'no one')
    reply = QDBusReply(None, error)
    self.assertFalse(reply.isValid())
    self.assertIs(reply.error(), error)
    with self.assertRaises(RuntimeError) as caught:
      reply.value()
    self.assertIn('NameHasNoOwner', str(caught.exception))
    self.assertIn('no one', str(caught.exception))
    self.assertIn('NameHasNoOwner', str(reply))
