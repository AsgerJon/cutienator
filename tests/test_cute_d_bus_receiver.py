"""
TestCuteDBusReceiver tests 'DBusReceiver', which hands a D-Bus signal to
a function of Python, and the connections 'QDBusConnection.connect'
makes through it, on a session bus when there is one.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import time
from typing import TYPE_CHECKING, List

from worktoy.work_test import BaseTest

from cutienator.QtCore import QByteArray, QStringList, QVariant
from cutienator.QtDBus import QDBusMessage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


def _makeApp() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestCuteDBusReceiver(BaseTest):
  """The types of a slot, from its text or its hints, checked when
  connecting; and, on a session bus, a D-Bus signal handed to a method
  named as text, to a function, and refused when it does not fit."""

  @classmethod
  def setUpClass(cls) -> None:
    """The receiver class, brought in once."""
    from cutienator.QtDBus._d_bus_receiver import DBusReceiver
    cls.DBusReceiver = DBusReceiver

  def test_slot_text(self) -> None:
    """Name and types of a slot as Qt writes it; what is refused."""
    read = self.DBusReceiver.readSlotText
    self.assertEqual(read('1onChanged(QString)'), ('onChanged', [str]))
    self.assertEqual(read('1go()'), ('go', []))
    self.assertEqual(
        read('1moved(const QString &, unsigned int, double)'),
        ('moved', [str, int, float]))
    self.assertEqual(read('1all(QStringList,QByteArray,QVariant,bool)'),
                     ('all', [list, bytes, QVariant, bool]))
    self.assertEqual(read('1maps(QVariantMap,QVariantList)'),
                     ('maps', [dict, list]))
    with self.assertRaises(TypeError):
      read('onChanged(QString)')
    with self.assertRaises(TypeError) as caught:
      read('1onChanged(QStrnig)')
    self.assertIn('QStrnig', str(caught.exception))

  def test_hints(self) -> None:
    """The hints of the parameters; one not hinted is None; a hint no
    D-Bus signal fills is refused, and so is one not readable."""
    read = self.DBusReceiver.readHints

    def typed(text: str, count: int, flag, *more: Any) -> None:
      """Hinted but for 'flag'."""

    def listed(names: List[str], options: dict) -> None:
      """A list and a dict are taken."""

    def wrong(text: set) -> None:
      """A set of Python is not taken."""

    def unknown(text: NoSuchName) -> None:  # noqa: F821
      """A hint naming nothing."""

    self.assertEqual(read(typed), [str, int, None])
    self.assertEqual(read(listed), [List[str], dict])
    self.assertEqual(read(lambda a, b: None), [None, None])
    self.assertEqual(read(print), [])
    with self.assertRaises(TypeError):
      read(wrong)
    with self.assertRaises(TypeError):
      read(unknown)

  def test_agree(self) -> None:
    """Text over hints; disagreeing is refused; the message last only."""
    agree = self.DBusReceiver._agreeTypes

    def onChanged(text: str) -> None:
      """Hinted as text."""

    def withMessage(text: str, message: QDBusMessage) -> None:
      """Takes the message last."""

    def messageFirst(message: QDBusMessage, text: str) -> None:
      """Takes the message first."""

    self.assertEqual(agree(onChanged, None), ((str,), False))
    self.assertEqual(agree(onChanged, [str]), ((str,), False))
    self.assertEqual(agree(lambda text: None, [str]), ((str,), False))
    self.assertEqual(agree(withMessage, None), ((str,), True))
    with self.assertRaises(TypeError):
      agree(onChanged, [int])
    with self.assertRaises(TypeError):
      agree(messageFirst, None)

  def test_values(self) -> None:
    """A value of a D-Bus signal, as Python has it; the QVariant itself
    for a slot taking one."""
    read = self.DBusReceiver.readValue
    self.assertIs(read(QVariant(True), None), True)
    self.assertEqual(read(QVariant('text'), str), 'text')
    self.assertEqual(read(QVariant(QStringList(['a', 'b'])), list),
                     ['a', 'b'])
    self.assertEqual(read(QVariant(QByteArray(b'ab')), bytes), b'ab')
    kept = QVariant('kept')
    self.assertIs(read(kept, QVariant), kept)

  def test_key(self) -> None:
    """A list of arguments to match is told by its texts."""

    class _Bus:
      def name(self) -> str:
        return 'bus'

    key = self.DBusReceiver.keyOf(_Bus(), ('a', ['x', 'y']), 'f')
    self.assertEqual(key, ('bus', 'a', ('x', 'y'), 'f'))
    hash(key)

  def test_on_the_bus(self) -> None:
    """A D-Bus signal reaches a method named as text and a function;
    one of the wrong type raises where Python was."""
    if not os.environ.get('DBUS_SESSION_BUS_ADDRESS'):
      self.skipTest('no session bus')
    if shutil.which('dbus-send') is None:
      self.skipTest('no dbus-send')
    from cutienator.QtCore import QCoreApplication, QObject
    from cutienator.QtDBus import QDBusConnection
    _makeApp()
    bus = QDBusConnection.sessionBus()
    if not bus.isConnected():
      #  The variable may name a socket that is not there, as inside a
      #  sandbox: Qt then has no bus, and 'connect' gives False.
      self.skipTest('the session bus cannot be reached: %s' % (
          bus.lastError().message(),))
    got = []  # type: List[Any]

    class Receiver(QObject):
      """Takes the signal by a method."""

      def onChanged(self, text: str) -> None:
        got.append(('method', text))

      def onCount(self, count: int) -> None:
        got.append(('count', count))

    receiver = Receiver()
    where = ('', '/sender', 'org.cutienator.Test', 'Changed')

    def send(*values: str) -> None:
      subprocess.run(
          ['dbus-send', '--session', '--type=signal', '/sender',
           'org.cutienator.Test.Changed', *values], check=True)
      began = time.time()
      while time.time() - began < 2:
        QCoreApplication.processEvents()
        time.sleep(0.01)

    self.assertTrue(bus.connect(*where, receiver, '1onChanged(QString)'))
    self.assertTrue(bus.connect(*where, receiver, '1onChanged(QString)'))
    handed = []  # type: List[Any]
    self.assertTrue(bus.connect(*where, lambda text: handed.append(text)))
    with self.assertRaises(TypeError):
      bus.connect(*where, receiver, '1onChanged(int)')
    with self.assertRaises(TypeError):
      bus.connect(*where, receiver, '1noSuchMethod(QString)')
    send('string:hello')
    self.assertEqual(got, [('method', 'hello')])
    self.assertEqual(handed, ['hello'])
    self.assertTrue(
        bus.disconnect(*where, receiver, '1onChanged(QString)'))
    self.assertFalse(
        bus.disconnect(*where, receiver, '1onChanged(QString)'))
    self.assertTrue(bus.connect(*where, receiver, '1onCount(int)'))
    with self.assertRaises(TypeError):
      send('string:not a number')
    self.assertEqual(got, [('method', 'hello')])
