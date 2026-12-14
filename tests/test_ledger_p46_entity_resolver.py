"""
TestLedgerP46EntityResolver tests the ledger's P46, written by hand on
2026-12-14: a class of a program built on QXmlEntityResolver writes
'errorString' and 'resolveEntity', both abstract methods, and can be
made; C++ calls its 'resolveEntity' with the two identifiers and takes
the QXmlInputSource it gives back as Qt's own. QXmlDefaultHandler has
Qt's own 'resolveEntity', and a class built on that one cannot write it
anew yet.

What stands on the constructor ritual of the Cute++ class skips where
the target file of QtCore5Compat was made before that ritual was
written.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import re
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.meta import MissingImplementation
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

#  What the tests hold until the process ends: objects Qt may still call.
_KEPT = []  # type: List[Any]

#  The key C++ knows 'resolveEntity' by, and the ritual that calls it as
#  Qt's reader does.
_KEY = ('_ZN18QXmlEntityResolver13resolveEntityERK7QStringS2_RP15QXmlInput'
        'Source')
_RITUAL = 'ritual%s' % _KEY


class TestLedgerP46EntityResolver(BaseTest):
  """A resolver of entities a program writes, and Qt's default one."""

  #  What 'Rituals' says of a ritual the target files here do not offer;
  #  see 'tests/test_gaps_20261212_designer.py'. Nothing else skips.
  __not_here_yet__ = (
      'is not offered by',
      'which is not installed here',
      'was not built here',
      "between Qt's own '#if' lines",
  )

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
      self.skipTest(
          "needs the ritual '%s' of the next Summon of QtCore5Compat: "
          '%s' % (found.group(1), said[:160]))

  def _resolver(self, written: Callable) -> Any:
    """A resolver of a class of a program whose 'resolveEntity' is
    'written', its C++ object made, or the test skipped."""
    from cutienator.QtCore5Compat import QXmlEntityResolver

    class Resolving(QXmlEntityResolver):
      """Resolves as the test says."""

      def errorString(self) -> str:
        """What the reader is told where an entity is not resolved."""
        return 'not resolved'

      def resolveEntity(self, publicId: str, systemId: str) -> Any:
        """What the test wrote."""
        return written(publicId, systemId)

    resolver = Resolving()
    self._orSkip(lambda: resolver.uglySide.getAddress())
    _KEPT.append(resolver)
    return resolver

  def _asked(self, resolver: Any) -> Tuple[Any, Any]:
    """Has C++ call 'resolveEntity' of the resolver as Qt's reader does,
    with a pointer holding no address, and gives what C++ got back and
    the address in the pointer after."""
    ret = ctypes.c_void_p(None)
    done = resolver.uglySide.call(
        _RITUAL, 'public', 'system', ctypes.addressof(ret))
    return done, ret.value

  def test_the_tables(self) -> None:
    """QXmlEntityResolver names 'resolveEntity' among the functions a
    program writes, with the input source as an address given back, and
    leaves none out; QXmlDefaultHandler leaves it out; the sigil file
    lists the constructor of the Cute++ class."""
    from cutienator.occult import Rituals
    from cutienator.QtCore5Compat import (QXmlDefaultHandler,
                                          QXmlEntityResolver)
    own = QXmlEntityResolver.__dict__
    self.assertNotIn('__virtual_left_out__', own)
    key, gives, takes = own['__virtual_functions__']['resolveEntity'][0]
    self.assertEqual(key, _KEY)
    self.assertEqual(gives, ('bool', 'number', ''))
    self.assertEqual([how for _, how, _ in takes],
                     ['text', 'text', 'address given back'])
    self.assertEqual(
        sorted(QXmlDefaultHandler.__dict__['__virtual_left_out__']),
        ['resolveEntity'])
    sigils = Rituals.getSigils('QtCore5Compat')
    self.assertEqual(
        [*sigils['ritual_ZN18QXmlEntityResolverC1Ev']], ['address'])

  def test_both_methods_are_abstract(self) -> None:
    """No QXmlEntityResolver is made itself, and none of a class that
    leaves 'resolveEntity' or 'errorString' unwritten."""
    from cutienator.QtCore5Compat import QXmlEntityResolver
    self.assertEqual(
        sorted(QXmlEntityResolver.__missing_implementations__),
        ['errorString', 'resolveEntity'])
    with self.assertRaises(MissingImplementation):
      QXmlEntityResolver()

    class NoResolve(QXmlEntityResolver):
      """Leaves 'resolveEntity' unwritten."""

      def errorString(self) -> str:
        """A text."""
        return 'no'

    class NoError(QXmlEntityResolver):
      """Leaves 'errorString' unwritten."""

      def resolveEntity(self, publicId: str, systemId: str) -> Any:
        """Nothing resolved."""
        return True, None

    for unfinished in (NoResolve, NoError):
      with self.assertRaises(MissingImplementation):
        unfinished()

  def test_the_default_handler_has_qt_s_own(self) -> None:
    """QXmlDefaultHandler is made as before, and its 'resolveEntity'
    is Qt's own: True and no input source; anything but text is
    refused; a class built on it cannot write the function anew yet."""
    from cutienator.QtCore5Compat import QXmlDefaultHandler
    handler = self._orSkip(QXmlDefaultHandler)
    _KEPT.append(handler)
    self.assertEqual(
        self._orSkip(lambda: handler.resolveEntity('a', 'b')), (True, None))
    with self.assertRaises(TypeException):
      handler.resolveEntity(1, 'b')
    with self.assertRaises(TypeException):
      handler.resolveEntity('a', None)

    class Counting(QXmlDefaultHandler):
      """Writes another function Qt calls, and not 'resolveEntity'."""

      def startDocument(self) -> bool:
        """Goes on."""
        return True

    counting = Counting()
    _KEPT.append(counting)
    self.assertEqual(counting.resolveEntity('a', 'b'), (True, None))

    class Resolving(QXmlDefaultHandler):
      """Writes 'resolveEntity', which its Cute++ class does not take."""

      def resolveEntity(self, publicId: str, systemId: str) -> Any:
        """Nothing resolved."""
        return True, None

    with self.assertRaises(NotImplementedError) as caught:
      Resolving().uglySide.getAddress()
    self.assertIn('resolveEntity', str(caught.exception))
    self.assertIn('Resolving', str(caught.exception))

  def test_c_calls_what_the_program_wrote(self) -> None:
    """C++ calls 'resolveEntity' of the program with the two
    identifiers; None given back writes no address; what the function
    gives first is what C++ gets."""
    seen = []  # type: List[Tuple[str, str]]

    def written(publicId: str, systemId: str) -> Any:
      seen.append((publicId, systemId))
      return len(seen) == 1, None

    resolver = self._resolver(written)
    self.assertEqual(self._asked(resolver), (True, None))
    self.assertEqual(self._asked(resolver), (False, None))
    self.assertEqual(seen, [('public', 'system')] * 2)
    self.assertEqual(resolver.errorString(), 'not resolved')

  def test_the_input_source_given_back_is_qt_s(self) -> None:
    """A QXmlInputSource the program made and gives back is written
    into the pointer Qt handed, and Python lets go of it: Qt's reader
    removes it once read, as the test does here."""
    from cutienator.occult import Rituals
    from cutienator.QtCore5Compat import QXmlInputSource
    made = []  # type: List[Any]

    def written(publicId: str, systemId: str) -> Any:
      source = QXmlInputSource()
      made.append(source)
      return True, source

    resolver = self._resolver(written)
    done, address = self._asked(resolver)
    self.assertIs(done, True)
    source = made[0]
    self.assertEqual(address, source.uglySide.getAddress())
    self.assertIs(source.uglySide.isOwned(), False)
    #  As Qt's reader: the one given the input source removes it.
    Rituals.callFrom(
        'QtCore5Compat', QXmlInputSource.__delete_ritual__, address)

  def test_what_is_given_back_is_checked(self) -> None:
    """Something that is no QXmlInputSource, or no pair, given back is
    kept as an exception and raised where Python called; C++ is told to
    stop, and nothing is written."""

    def written(publicId: str, systemId: str) -> Any:
      return True, 'no source'

    resolver = self._resolver(written)
    with self.assertRaises(TypeError):
      self._asked(resolver)

  def test_super_has_nothing_to_run(self) -> None:
    """'super().resolveEntity' of a class of a program has no function
    of Qt to run, and says so."""
    from cutienator.QtCore5Compat import QXmlEntityResolver
    resolver = self._resolver(lambda publicId, systemId: (True, None))
    with self.assertRaises(NotImplementedError) as caught:
      QXmlEntityResolver.resolveEntity(resolver, 'a', 'b')
    self.assertIn('abstract method', str(caught.exception))


if __name__ == '__main__':
  from unittest import main
  main()
