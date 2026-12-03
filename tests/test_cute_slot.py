"""
TestCuteSlot tests 'Slot': methods marked as slots, put in the extra
method list of their class, and called by Qt by their text or number.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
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

  def test_bad_type_refused_with_class(self) -> None:
    """A slot of a type Qt cannot be told of: TypeError at the class
    statement."""
    from cutienator.QtCore import QObject

    with self.assertRaises(TypeError):
      class Receiver(QObject):
        @Slot
        def onOdd(self, odd: _Odd) -> None:
          """Takes what Qt has no name for."""
