"""
TestCuteSlot tests 'Slot': methods marked as slots, put in the extra
method list of their class, and called by Qt by their text or number.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import TYPE_CHECKING, List

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

from cutienator.cute import ClassInfo, Signal, Slot

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


def _makeApp() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class _Odd:
  """No class of Qt: no slot takes it."""


class _Plain:
  """No QObject: only the marks and forms are read."""

  @Slot
  def hinted(self, text: str, count: int) -> None:
    """Types from the hints."""

  @Slot(str)
  def written(self, text) -> None:
    """Types written, as PySide6 writes them."""

  @Slot()
  def bare(self) -> None:
    """A slot taking nothing."""

  def notSlot(self, text: str) -> None:
    """Not marked."""

  @Slot
  def volume(self) -> int:
    """Gives a number back."""

  @Slot
  def listed(self, names: List[str], options: dict) -> bytes:
    """Takes a list and a dict, gives bytes."""


class TestCuteSlot(BaseTest):
  """The marks and forms of slots, read without Qt; and slots of a
  QObject called by Qt."""

  def test_marks(self) -> None:
    """'@Slot' gives the method back, marked."""
    self.assertTrue(callable(_Plain.hinted))
    self.assertTrue(_Plain.hinted.__cute_slot__)
    self.assertIsNone(_Plain.hinted.__cute_slot_types__)
    self.assertEqual(_Plain.written.__cute_slot_types__, (str,))
    self.assertFalse(hasattr(_Plain.notSlot, '__cute_slot__'))

  def test_forms(self) -> None:
    """The forms of the slots of a class, by name."""
    forms = Slot.findForms(_Plain)
    self.assertEqual(forms, {
        'hinted': [(str, int)],
        'written': [(str,)],
        'bare': [()],
        'volume': [()],
        'listed': [(List[str], dict)],
    })

  def test_returns(self) -> None:
    """What each slot gives back, by its return hint: None for '->
    None'."""
    slots = Slot.findSlots(_Plain)
    self.assertEqual({name: entries[0][1] for name, entries in
                      slots.items()}, {
        'hinted': None, 'written': None, 'bare': None, 'volume': int,
        'listed': bytes})

  def test_refused(self) -> None:
    """No type, a hint disagreeing, types over overloads, and no
    method: TypeError."""

    class NoType:
      @Slot
      def onChanged(self, text) -> None:
        """Not hinted."""

    class Disagree:
      @Slot(int)
      def onChanged(self, text: str) -> None:
        """Hinted otherwise."""

    with self.assertRaises(TypeError):
      Slot.findForms(NoType)
    with self.assertRaises(TypeError):
      Slot.findForms(Disagree)
    with self.assertRaises(TypeError):
      Slot(str)(overload(int)(lambda self, a: None))
    with self.assertRaises(TypeError):
      Slot(staticmethod(lambda: None))
    with self.assertRaises(TypeError):
      Slot('text')

  def test_on_a_qobject(self) -> None:
    """Qt calls slots of a program by their text: a signal connected by
    text, a timer, an override by name, and the forms of overloads."""
    from cutienator.QtCore import QCoreApplication, QObject, QTimer
    _makeApp()
    seen = []  # type: List[Any]

    class Sender(QObject):
      changed = Signal(str)
      counted = Signal(int)

    class Receiver(QObject):

      @Slot
      def onChanged(self, text: str) -> None:
        seen.append(('changed', text))

      @Slot
      def go(self) -> None:
        seen.append(('go',))

      @Slot
      @overload(int)
      def took(self, value: int) -> None:
        seen.append(('int', value))

      @overload(str)
      def took(self, value: str) -> None:
        seen.append(('str', value))

    class Louder(Receiver):

      def onChanged(self, text: str) -> None:
        seen.append(('louder', text.upper()))

    self.assertEqual(Slot.findForms(Receiver), {
        'onChanged': [(str,)], 'go': [()], 'took': [(int,)]})
    sender, receiver, louder = Sender(), Receiver(), Louder()
    meta = receiver.metaObject()
    self.assertGreaterEqual(meta.indexOfSlot('onChanged(QString)'), 0)
    self.assertGreaterEqual(meta.indexOfSlot('go()'), 0)
    self.assertLess(meta.indexOfSlot('took(QString)'), 0)
    QObject.connect(sender, '2changed(QString)', receiver,
                    '1onChanged(QString)')
    QObject.connect(sender, '2changed(QString)', louder,
                    '1onChanged(QString)')
    QObject.connect(sender, '2counted(qlonglong)', receiver,
                    '1took(qlonglong)')
    sender.changed.emit('hello')
    sender.counted.emit(7)
    self.assertEqual(seen, [('changed', 'hello'), ('louder', 'HELLO'),
                            ('int', 7)])
    del seen[:]
    QTimer.singleShot(0, receiver, '1go()')
    for _ in range(10):
      QCoreApplication.processEvents()
    self.assertEqual(seen, [('go',)])

  def test_lists_and_bytes(self) -> None:
    """A signal and a slot of lists, dicts and bytes, connected by
    text."""
    from cutienator.QtCore import QObject
    _makeApp()
    seen = []  # type: List[Any]

    class Sender(QObject):
      names = Signal(List[str])
      options = Signal(dict)
      data = Signal(bytes)

    class Receiver(QObject):

      @Slot
      def onNames(self, names: List[str]) -> None:
        seen.append(names)

      @Slot
      def onOptions(self, options: dict) -> None:
        seen.append(options)

      @Slot
      def onData(self, data: bytes) -> None:
        seen.append(data)

    sender, receiver = Sender(), Receiver()
    for signal, slot in (('names(QStringList)', 'onNames(QStringList)'),
                         ('options(QVariantMap)', 'onOptions(QVariantMap)'),
                         ('data(QByteArray)', 'onData(QByteArray)')):
      QObject.connect(sender, '2' + signal, receiver, '1' + slot)
    sender.names.emit(['a', 'b'])
    sender.options.emit({'loud': True, 'count': 3, 'tags': ['x']})
    sender.data.emit(b'\x00\x01')
    self.assertEqual(seen, [['a', 'b'],
                            {'loud': True, 'count': 3, 'tags': ['x']},
                            b'\x00\x01'])

  def test_class_info(self) -> None:
    """'@ClassInfo' puts class infos in the method list of the class;
    a class built on it has them too."""
    from cutienator.QtCore import QObject

    @ClassInfo({'D-Bus Interface': 'org.example.Player'}, author='me')
    class Player(QObject):
      """No signals or slots: the class infos alone."""

    class Louder(Player):
      """Built on it."""

    for objectClass in (Player, Louder):
      meta = objectClass().metaObject()
      index = meta.indexOfClassInfo('D-Bus Interface')
      self.assertGreaterEqual(index, 0)
      self.assertEqual(meta.classInfo(index).value(), 'org.example.Player')
      index = meta.indexOfClassInfo('author')
      self.assertEqual(meta.classInfo(index).value(), 'me')
    self.assertEqual(Louder.getClassInfo(), {
        'D-Bus Interface': 'org.example.Player', 'author': 'me'})

    @ClassInfo(**{'D-Bus Interface': 'org.example.Other'})
    class Other(Louder):
      """Its own wins over the one it is built on."""

    self.assertEqual(Other.getClassInfo()['D-Bus Interface'],
                     'org.example.Other')
    self.assertEqual(Other.getClassInfo()['author'], 'me')
    class Keyed(QObject, **{'D-Bus Interface': 'org.example.Keyed'},
                author='me', _strictMRO=True):
      """Given by the class statement, in one pass."""

    self.assertEqual(Keyed.getClassInfo(), {
        'D-Bus Interface': 'org.example.Keyed', 'author': 'me'})
    meta = Keyed().metaObject()
    index = meta.indexOfClassInfo('D-Bus Interface')
    self.assertEqual(meta.classInfo(index).value(), 'org.example.Keyed')
    class Inherits(Keyed):
      """Built on it, with none of its own."""

    class Renames(Keyed, **{'D-Bus Interface': 'org.example.Renamed'}):
      """Built on it, with its own interface."""

    for objectClass, expected in ((Inherits, 'org.example.Keyed'),
                                  (Renames, 'org.example.Renamed')):
      self.assertEqual(objectClass.getClassInfo()['D-Bus Interface'],
                       expected)
      self.assertEqual(objectClass.getClassInfo()['author'], 'me')
      meta = objectClass().metaObject()
      index = meta.indexOfClassInfo('D-Bus Interface')
      self.assertEqual(meta.classInfo(index).value(), expected)
      index = meta.indexOfClassInfo('author')
      self.assertEqual(meta.classInfo(index).value(), 'me')
    self.assertEqual(Keyed.getClassInfo()['D-Bus Interface'],
                     'org.example.Keyed')
    with self.assertRaises(TypeException):
      class Wrong(QObject, number=5):
        """A class info that is not text."""
    with self.assertRaises(TypeException):
      ClassInfo({'number': 5})
    with self.assertRaises(TypeException):
      ClassInfo('not a dict')
    with self.assertRaises(TypeException):
      ClassInfo(a='b')(object)
    with self.assertRaises(TypeError):
      QObject.setClassInfo({'a': 'b'})

  def test_class_info_one_line(self) -> None:
    """A class info the extra method list cannot hold, a NUL, or a tab or
    a line break in its name, raises ValueError at the class statement,
    never telling Qt a part of it or another (finding 81 of the review of
    2026-12-12); a tab in its value crosses, and so does a value of many
    lines, as XML, and a backslash (the ledger's P58, 2026-12-20)."""
    from cutienator.QtCore import QObject
    for info in ({'a\tb': 'c'}, {'a\nb': 'c'}, {'other': 'a\x00b'}):
      with self.assertRaises(ValueError):
        @ClassInfo(info)
        class Refused(QObject):
          """A class info its line cannot hold."""

    xml = '<interface name="org.example.Hi">\n  <a b="c\\d"/>\n</interface>'
    told = {'tabbed': 'a\tb', 'D-Bus Introspection': xml,
            'slashed': 'a\\nb\\'}

    @ClassInfo(told)
    class Tabbed(QObject):
      """A tab, line breaks and backslashes in values."""

    meta = Tabbed().metaObject()
    for name, value in told.items():
      index = meta.indexOfClassInfo(name)
      self.assertEqual(meta.classInfo(index).value(), value)

  def test_refused_class_info_leaves_the_class(self) -> None:
    """A class info 'setClassInfo' refuses, or a method list it cannot
    make again, leaves the class as it was: its class infos, its method
    list, and the objects made of it (the review of 2026-12-12, the
    verifier of group "signal")."""
    from unittest import mock
    from cutienator.QtCore import QObject
    _makeApp()

    @ClassInfo({'D-Bus Interface': 'org.example.Kept'})
    class Kept(QObject):
      """Its class infos and its method list stay."""
      changed = Signal(int)

    class Bare(QObject):
      """No class info of its own: none after a refusal."""
      changed = Signal(int)

    kept = {'D-Bus Interface': 'org.example.Kept'}
    lists = Signal.__class_lists__
    held = lists[Kept]
    with self.assertRaises(ValueError):
      Kept.setClassInfo({'bad': 'a\x00b'})
    refusing = mock.patch.object(
        Signal, '_findClassList', side_effect=RuntimeError('refused'))
    with refusing, self.assertRaises(RuntimeError):
      Kept.setClassInfo({'author': 'me'})
    self.assertEqual(Kept.getClassInfo(), kept)
    self.assertIs(lists[Kept], held)
    meta = Kept().metaObject()
    self.assertEqual(meta.className(), 'Kept')
    index = meta.indexOfClassInfo('D-Bus Interface')
    self.assertEqual(meta.classInfo(index).value(), 'org.example.Kept')
    self.assertEqual(meta.indexOfClassInfo('author'), -1)
    bareList = lists[Bare]
    with self.assertRaises(ValueError):
      Bare.setClassInfo({'nul': 'a\x00b'})
    with refusing, self.assertRaises(RuntimeError):
      Bare.setClassInfo({'author': 'me'})
    self.assertNotIn('__class_info__', vars(Bare))
    self.assertIs(lists[Bare], bareList)
    seen = []  # type: List[Any]
    bare = Bare()
    bare.changed.connect(seen.append)
    bare.changed.emit(3)
    self.assertEqual(seen, [3])
    Kept.setClassInfo({'author': 'me'})
    self.assertEqual(Kept.getClassInfo(), dict(kept, author='me'))
    meta = Kept().metaObject()
    self.assertEqual(
        meta.classInfo(meta.indexOfClassInfo('author')).value(), 'me')

  @unittest.skipIf(sys.version_info < (3, 14), 'hints read on demand')
  def test_hint_of_own_class(self) -> None:
    """A slot hinting its own class, in a module reading its hints on
    demand, from Python 3.14 on, is made with its class (finding 82)."""
    from cutienator.QtCore import QObject
    _makeApp()
    source = ('class Peer(QObject):\n'
              '  @Slot\n'
              '  def meet(self, other: Peer) -> Peer:\n'
              '    return other\n')
    space = {'QObject': QObject, 'Slot': Slot}
    exec(compile(source, '<peer>', 'exec', dont_inherit=True), space)
    peer = space['Peer']
    self.assertEqual(Slot.findSlots(peer), {'meet': [((peer,), peer)]})
    meta = peer().metaObject()
    self.assertGreaterEqual(meta.indexOfSlot('meet(QObject*)'), 0)

  def test_hint_text(self) -> None:
    """The text of a hint not read yet: written as text, or a
    'ForwardRef'; None for one read."""
    from typing import ForwardRef
    self.assertEqual(Slot.hintText('Peer'), 'Peer')
    self.assertEqual(Slot.hintText(ForwardRef('Peer')), 'Peer')
    self.assertIsNone(Slot.hintText(int))
    self.assertIs(Slot._evalHint(ForwardRef('int'), {}, 'here'), int)
    with self.assertRaises(TypeError):
      Slot._evalHint(ForwardRef('NothingNamedSo'), {}, 'here')

  def test_bad_type_refused_with_class(self) -> None:
    """A slot of a type Qt cannot be told of: TypeError at the class
    statement."""
    from cutienator.QtCore import QObject

    with self.assertRaises(TypeError):
      class Receiver(QObject):
        @Slot
        def onOdd(self, odd: _Odd) -> None:
          """Takes what Qt has no name for."""
