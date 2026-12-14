"""
Defects the cleanup of 2026-12-12 listed and nobody began, mended by
hand on 2026-12-14: the ledger's P43 (a QVariant holding the address of
a QObject Qt has removed), P44 (a serializer of QtProtobuf made from
Python was nobody's), P50 (copies of a QStringView), and one found on
the way: a QStringView made of a text went on reading where the text
had been for one call.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
from typing import TYPE_CHECKING
from unittest import SkipTest, TestCase, main

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


class TestLedgerCleanup20261214(TestCase):
  """Hand work of 2026-12-14 on the defects of the cleanup."""

  @staticmethod
  def _orSkip(make: Callable[[], Any]) -> Any:
    """Gives what 'make' gives; skips where the package of Qt is not
    installed on this machine."""
    try:
      return make()
    except NotImplementedError as error:
      raise SkipTest(' '.join(str(error).split())[:160])

  def _getApplication(self) -> Any:
    """Gives the application, made at the first asking."""
    from cutienator.QtCore import QCoreApplication
    held = QCoreApplication.instance()
    if held is None:
      held = QCoreApplication([])
      type(self).__application__ = held
    return held

  #  P43

  def test_a_variant_of_a_removed_object_is_refused(self) -> None:
    """A QVariant holding the address of a QObject Qt has removed gives
    RuntimeError where it ended the program; one whose object is there
    gives the object."""
    from cutienator.QtCore import QCoreApplication, QEvent, QObject, QVariant
    self._getApplication()
    child = QObject()
    variant = QVariant.fromValue(child)
    self.assertIs(variant.value(), child)
    child.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    self.assertTrue(child.uglySide.isGone())
    with self.assertRaises(RuntimeError) as caught:
      variant.value()
    self.assertIn('Qt has removed', ' '.join(str(caught.exception).split()))

  def test_an_ugly_tells_of_an_address_whose_object_is_gone(self) -> None:
    """'Ugly.isGoneAt' is True for the address of an object Qt removed
    whose Ugly is still held, False for one that is there, and False
    where no Ugly stands."""
    from cutienator.occult import Ugly
    from cutienator.QtCore import QCoreApplication, QEvent, QObject
    self._getApplication()
    thing = QObject()
    address = thing.uglySide.getAddress()
    self.assertIs(Ugly.isGoneAt(address), False)
    self.assertIs(Ugly.isGoneAt(8), False)
    thing.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    self.assertIs(Ugly.isGoneAt(address), True)

  #  P44

  def test_a_serializer_made_from_python_is_pythons_own(self) -> None:
    """A QProtobufSerializer and a QProtobufJsonSerializer made from
    Python are Python's own, and removed by it."""

    def make() -> Any:
      """Makes one of each, C++ object and all."""
      from cutienator.QtProtobuf import (
        QProtobufJsonSerializer, QProtobufSerializer)
      return QProtobufSerializer(), QProtobufJsonSerializer()

    for serializer in self._orSkip(make):
      with self.subTest(cls=type(serializer).__name__):
        self.assertTrue(serializer.uglySide.isOwned())

  #  A QStringView of a text, and P50

  def test_a_view_of_a_text_keeps_its_letters(self) -> None:
    """A QStringView made of a text of Python reads its own letters for
    as long as it lives, whatever is made and removed meanwhile."""
    from cutienator.QtCore import QString, QStringView
    texts = ['text number %d of the views' % n for n in range(100)]
    views = [QStringView(text) for text in texts]
    self.assertEqual([str(view) for view in views], texts)
    made = [QString('x' * 40) for n in range(1000)]
    del made
    self.assertEqual([str(view) for view in views], texts)
    self.assertEqual(views[7].size(), len(texts[7]))
    self.assertEqual(str(QStringView('')), '')
    self.assertEqual(QStringView('').size(), 0)
    half = 'half \ud800 of a pair'
    self.assertEqual(str(QStringView(half)), half)
    self.assertEqual(QStringView('\U0001f600').size(), 2)

  def test_a_copy_of_a_view_reads_the_same_letters(self) -> None:
    """'copy.copy' of a QStringView gives a view of the same letters,
    where they are, which outlives the first; 'copy.deepcopy' one of
    letters of its own."""
    from cutienator.QtCore import QStringView
    first = QStringView('the letters')
    second, third = copy.copy(first), copy.deepcopy(first)
    self.assertIsNot(second, first)
    self.assertEqual(second.data(), first.data())
    self.assertNotEqual(third.data(), first.data())
    self.assertEqual((str(second), str(third)), ('the letters',) * 2)
    del first
    self.assertEqual(str(second), 'the letters')
    self.assertEqual(copy.copy(QStringView()).size(), 0)


if __name__ == '__main__':
  main()
