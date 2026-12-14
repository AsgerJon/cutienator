"""
TestLedgerP48GrpcChannel tests the ledger's P48, written by hand on
2026-12-14: a class of a program built on QQmlAbstractGrpcChannel writes
'channel', an abstract method, and can be made; C++ calls its 'channel'
and takes the channel it gives as a shared pointer. And a
QGrpcHttp2Channel Python makes is Python's own, so that what takes a
channel as a shared pointer takes it over.

What stands on a ritual skips where QtGrpc or QtGrpcQuick is not
installed, or where the target file of QtGrpcQuick was made before the
constructor ritual of the Cute++ class was written.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import re
from typing import TYPE_CHECKING

from worktoy.waitaminute.meta import MissingImplementation
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Optional

#  What the tests hold until the process ends: objects Qt may still call.
_KEPT = []  # type: List[Any]

#  The key C++ knows 'channel' by, the ritual that calls it as Qt does,
#  the constructor ritual of the Cute++ class, and the tag of the rituals
#  of the shared pointer.
_KEY = '_ZNK23QQmlAbstractGrpcChannel7channelEv'
_RITUAL = 'ritual%s' % _KEY
_MAKE = 'ritual_ZN23QQmlAbstractGrpcChannelC1EP7QObject'
_TAG = 'QQmlAbstractGrpcChannel__ssp_QAbstractGrpcChannel'


def _app() -> Any:
  """Gives the application of the tests, made once."""
  import sys
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerP48GrpcChannel(BaseTest):
  """A channel of QML a program writes, and a channel Python makes."""

  #  What 'Rituals' says of a ritual the target files here do not offer;
  #  see 'tests/test_gaps_20261212_designer.py'. Nothing else skips.
  __not_here_yet__ = (
      'is not offered by',
      'which is not installed here',
      'was not built here',
      "between Qt's own '#if' lines",
  )

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test, naming the ritual,
    where it stands on a ritual the target files here do not offer. Any
    other NotImplementedError is raised."""
    try:
      return call()
    except NotImplementedError as missing:
      said = ' '.join(str(missing).split())
      if not any(words in said for words in self.__not_here_yet__):
        raise
      found = re.search(r"ritual '(ritual_\w+)'", said)
      if found is None:
        raise
      self.skipTest("needs the ritual '%s', which this machine has "
                    'not: %s' % (found.group(1), said[:160]))

  def _channelClass(self, written: Callable) -> type:
    """Gives a class of a program built on QQmlAbstractGrpcChannel whose
    'channel' is 'written'."""
    from cutienator.QtGrpcQuick import QQmlAbstractGrpcChannel

    class Giving(QQmlAbstractGrpcChannel):
      """Gives the channel the test says."""

      def channel(self) -> Any:
        """What the test wrote."""
        return written()

    return Giving

  def _made(self, written: Callable) -> Any:
    """An object of such a class, its C++ object made, or the test
    skipped."""
    made = self._orSkip(lambda: self._channelClass(written)())
    _KEPT.append(made)
    return made

  def _http2(self) -> Any:
    """A QGrpcHttp2Channel to a port nobody listens on, its C++ object
    made, or the test skipped."""
    from cutienator.QtCore import QUrl
    from cutienator.QtGrpc import QGrpcHttp2Channel
    channel = QGrpcHttp2Channel.__new__(QGrpcHttp2Channel)
    self._orSkip(lambda: channel.__init__(QUrl('http://127.0.0.1:1')))
    return channel

  def _askAsQt(self, made: Any) -> Optional[Any]:
    """Calls 'channel' of the C++ object as Qt does, and gives the cute
    object the shared pointer handed back points at, or None."""
    from cutienator.occult import Rituals
    from cutienator.QtGrpc import QAbstractGrpcChannel
    address = Rituals.callFrom(
        'QtGrpcQuick', _RITUAL, made.uglySide.getAddress())
    self.assertTrue(address)
    return QAbstractGrpcChannel._cuteShared(address, 'QtGrpcQuick', _TAG)

  def test_the_class_leaves_channel_to_a_program(self) -> None:
    """'channel' is an abstract method: QQmlAbstractGrpcChannel itself is
    refused, a class writing it leaves nothing open, and the class holds
    it among the functions Qt calls, as one giving a shared pointer."""
    from cutienator.QtGrpcQuick import QQmlAbstractGrpcChannel
    missing = type.__getattribute__(
        QQmlAbstractGrpcChannel, '__missing_implementations__')
    self.assertEqual(missing, ('channel',))
    with self.assertRaises(MissingImplementation):
      QQmlAbstractGrpcChannel()
    self.assertNotIn(
        '__virtual_left_out__', QQmlAbstractGrpcChannel.__dict__)
    (key, gives, takes), = QQmlAbstractGrpcChannel.__dict__[
        '__virtual_functions__']['channel']
    self.assertEqual(key, _KEY)
    self.assertEqual(gives[:2], ('address', 'shared'))
    self.assertEqual(gives[2], 'QtGrpc:QAbstractGrpcChannel|QtGrpcQuick:'
                               '%s' % _TAG)
    self.assertEqual(takes, ())
    written = self._channelClass(lambda: None)
    self.assertEqual(type.__getattribute__(
        written, '__missing_implementations__'), ())
    self.assertIn("'__init__'", QQmlAbstractGrpcChannel.__doc__)

  def test_the_rituals_are_listed(self) -> None:
    """The sigil file lists the constructor ritual of the Cute++ class
    and the rituals of the shared pointer, and the Cute++ class takes
    'channel' by its key."""
    from cutienator import occult
    from cutienator.occult import Rituals
    sigils = Rituals.getSigils('QtGrpcQuick')
    self.assertEqual([*sigils[_MAKE]], ['address', 'address'])
    for word in ('get', 'share', 'drop'):
      self.assertIn('ritual_%s_%s' % (word, _TAG), sigils)
    folder = os.path.dirname(os.path.abspath(occult.__file__))
    path = os.path.join(folder, 'rituals', 'QtGrpcQuickRituals',
                        'q_qml_abstract_grpc_channel.cpp')
    with open(path) as file:
      text = file.read()
    self.assertIn('"%s"' % _KEY, text)
    self.assertIn('channel() const override', text)
    self.assertIn('new CuteQQmlAbstractGrpcChannel(parent)', text)

  def test_a_class_of_a_program_is_made(self) -> None:
    """An object of a class writing 'channel' is made, with a parent or
    none, and Qt has no 'channel' of its own for it."""
    from cutienator.QtCore import QObject
    made = self._made(lambda: None)
    self.assertTrue(made.uglySide.isOurs())
    self.assertIsNone(made.parent())
    with self.assertRaises(NotImplementedError) as caught:
      super(type(made), made).channel()
    self.assertIn('abstract method', str(caught.exception))
    parent = QObject()
    child = self._orSkip(lambda: self._channelClass(lambda: None)(parent))
    self.assertIs(child.parent(), parent)

  def test_qt_gets_none_where_python_gives_none(self) -> None:
    """A 'channel' giving None hands Qt a pointer to no channel."""
    made = self._made(lambda: None)
    self.assertIsNone(self._askAsQt(made))

  def test_qt_gets_the_channel_python_gives(self) -> None:
    """Qt's call of 'channel' gets the channel the function of Python
    gives, as a shared pointer that took the channel over, each time it
    asks."""
    channel = self._http2()
    self.assertTrue(channel.uglySide.isOwned())
    asked = []  # type: List[int]

    def written() -> Any:
      """Gives the channel, and counts."""
      asked.append(1)
      return channel

    made = self._made(written)
    self.assertIs(self._askAsQt(made), channel)
    self.assertFalse(channel.uglySide.isOwned())
    self.assertIn(_TAG, channel.__smart_holds__)
    self.assertIs(self._askAsQt(made), channel)
    self.assertEqual(len(asked), 2)
    self.assertEqual(len(channel.__smart_holds__), 1)

  def test_a_channel_python_makes_is_python_s(self) -> None:
    """A QGrpcHttp2Channel made here is Python's own until a shared
    pointer takes it over, with options or none."""
    from cutienator.QtCore import QUrl
    from cutienator.QtGrpc import QGrpcChannelOptions, QGrpcHttp2Channel
    channel = self._http2()
    self.assertTrue(channel.uglySide.isOwned())
    self.assertEqual(channel.uglySide.getDeleteRitual(),
                     'ritual_ZN17QGrpcHttp2ChannelD1Ev')
    options = self._orSkip(QGrpcChannelOptions)
    other = self._orSkip(lambda: QGrpcHttp2Channel(
        QUrl('http://127.0.0.1:1'), options))
    self.assertTrue(other.uglySide.isOwned())
    self.assertIn('2026-12-14', QGrpcHttp2Channel.__doc__)
