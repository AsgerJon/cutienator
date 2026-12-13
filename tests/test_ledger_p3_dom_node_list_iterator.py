"""
The ledger's P3: 'begin', 'cbegin', 'constBegin', 'end', 'cend' and
'constEnd' of QDomNodeList each give a cute
'QDomNodeList.const_iterator', the class Qt writes as 'It' and names
'const_iterator' in its public part. Each of the six named a class
'QDomNodeList.It' that does not exist, and raised MissingVariable. The
class and its four rituals are written by hand, on 2026-12-13; see
'bin/dev_tooling/by_hand.txt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
from typing import TYPE_CHECKING
from unittest import TestCase, main

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


def _namesOf(nodes: Any) -> List[str]:
  """Gives the name of each node a walk gives."""
  return [node.nodeName() for node in nodes]


class TestLedgerP3DomNodeListIterator(TestCase):
  """The iterator of a QDomNodeList is a cute class of its own."""

  def setUp(self) -> None:
    """A document of one element holding three, and their list."""
    from cutienator.QtXml import QDomDocument
    self.doc = QDomDocument()
    done = self.doc.setContent('<root><a/><b><b/></b><c/></root>', False)
    self.assertTrue(done[0])
    self.root = self.doc.documentElement()
    self.nodes = self.root.childNodes()

  def test_the_six_give_the_class(self) -> None:
    """Each of the six functions gives a QDomNodeList.const_iterator
    that holds the list."""
    from cutienator.QtXml import QDomNodeList
    for name in (
        'begin', 'cbegin', 'constBegin', 'end', 'cend', 'constEnd'):
      it = getattr(self.nodes, name)()
      self.assertIsInstance(it, QDomNodeList.const_iterator, name)
      self.assertIn(self.nodes, it.__stands_on__, name)

  def test_the_package_names_the_class(self) -> None:
    """The table of late names of QtXml holds the class, as
    PackageGenerator writes it for a class that names its
    '__qt_class__'."""
    from cutienator import QtXml
    from cutienator.QtXml import QDomNodeList
    key = ('_q_dom_node_list', 'QDomNodeList.const_iterator')
    self.assertEqual(
        QtXml.__late_names__[key], 'QDomNodeList.const_iterator')
    self.assertEqual(
        QDomNodeList.const_iterator.__qt_class__,
        'QDomNodeList::const_iterator')

  def test_it_reads_where_it_stands(self) -> None:
    """'it[0]' is C++'s '*it'; 'it[n]' reads 'n' steps on, or back."""
    from cutienator.QtXml import QDomNode
    it = self.nodes.begin()
    self.assertIsInstance(it[0], QDomNode)
    self.assertEqual(it[0].nodeName(), 'a')
    self.assertEqual(it[1].nodeName(), 'b')
    self.assertEqual(it[2].nodeName(), 'c')
    self.assertEqual(self.nodes.end()[-1].nodeName(), 'c')
    #  Reading leaves the iterator where it stands.
    self.assertEqual(it[0].nodeName(), 'a')

  def test_it_steps_on_and_back(self) -> None:
    """'it += 1' is C++'s '++it', 'it -= 1' is '--it'; the object stays
    the same one."""
    it = self.nodes.begin()
    same = it
    it += 1
    self.assertIs(it, same)
    self.assertEqual(it[0].nodeName(), 'b')
    it += 1
    self.assertEqual(it[0].nodeName(), 'c')
    it -= 2
    self.assertEqual(it[0].nodeName(), 'a')
    it += 3
    self.assertTrue(it == self.nodes.end())

  def test_plus_gives_a_new_one(self) -> None:
    """'it + n', 'n + it' and 'it - n' give a new iterator that holds
    the list; the first stays where it stands."""
    from cutienator.QtXml import QDomNodeList
    it = self.nodes.begin()
    other = it + 2
    self.assertIsNot(other, it)
    self.assertIsInstance(other, QDomNodeList.const_iterator)
    self.assertIn(self.nodes, other.__stands_on__)
    self.assertEqual(other[0].nodeName(), 'c')
    self.assertEqual(it[0].nodeName(), 'a')
    self.assertEqual((1 + it)[0].nodeName(), 'b')
    self.assertEqual((other - 1)[0].nodeName(), 'b')
    self.assertTrue(it + 0 == it)
    self.assertIsNot(it + 0, it)

  def test_it_compares(self) -> None:
    """Two iterators are equal where they stand at the same node."""
    begin, end = self.nodes.begin(), self.nodes.end()
    self.assertTrue(begin == self.nodes.cbegin())
    self.assertTrue(begin == self.nodes.constBegin())
    self.assertTrue(end == self.nodes.cend())
    self.assertTrue(end == self.nodes.constEnd())
    self.assertTrue(begin != end)
    self.assertFalse(begin == end)
    self.assertFalse(begin != self.nodes.begin())
    self.assertTrue(begin + 3 == end)
    #  Something else than an iterator is never equal.
    self.assertFalse(begin == 0)
    self.assertTrue(begin != 'a')

  def test_a_walk_gives_each_node_and_stays(self) -> None:
    """'for node in it' gives each node from where the iterator stands
    to the last, as going through the list does, and leaves the
    iterator where it stands."""
    it = self.nodes.begin()
    self.assertEqual(_namesOf(it), ['a', 'b', 'c'])
    self.assertEqual(_namesOf(it), _namesOf(self.nodes))
    self.assertEqual(it[0].nodeName(), 'a')
    self.assertEqual(_namesOf(it + 1), ['b', 'c'])
    self.assertEqual(_namesOf(self.nodes.end()), [])

  def test_a_walk_of_no_nodes_ends(self) -> None:
    """The walk ends for a list of an element with no children, where
    Qt's 'begin()' stands at no node, and for a list of nothing."""
    from cutienator.QtXml import QDomNodeList
    childless = self.doc.createElement('x').childNodes()
    self.assertEqual(childless.size(), 0)
    self.assertEqual(_namesOf(childless.begin()), [])
    nothing = QDomNodeList()
    self.assertEqual(_namesOf(nothing.begin()), [])
    self.assertTrue(nothing.begin() == nothing.end())

  def test_a_walk_back_past_the_first_ends(self) -> None:
    """An iterator stepped back past the first node stands at no node:
    it reads a null QDomNode, and a walk from it gives nothing."""
    it = self.nodes.begin()
    it -= 1
    self.assertTrue(it[0].isNull())
    self.assertEqual(_namesOf(it), [])

  def test_a_list_by_tag_name(self) -> None:
    """The iterator of a list of the elements of one name finds each,
    at any depth, in the order of the document."""
    found = self.doc.elementsByTagName('b')
    self.assertEqual(found.size(), 2)
    self.assertEqual(_namesOf(found.begin()), ['b', 'b'])
    it = found.begin()
    it += 2
    self.assertTrue(it == found.end())

  def test_it_holds_its_list(self) -> None:
    """The iterator keeps the QDomNodeList that gave it, so reading it
    after the last other reference to the list is dropped is safe."""
    it = self.root.childNodes().begin()
    gc.collect()
    self.assertEqual(_namesOf(it), ['a', 'b', 'c'])
    self.assertEqual((it + 2)[0].nodeName(), 'c')

  def test_python_cannot_make_one(self) -> None:
    """One made in Python has no C++ iterator: its first use raises."""
    from cutienator.QtXml import QDomNodeList
    made = QDomNodeList.const_iterator()
    with self.assertRaises(TypeError):
      made[0]
    with self.assertRaises(TypeError):
      iter(made)

  def test_what_qt_does_not_write_is_refused(self) -> None:
    """Qt's iterator steps one node at a time: there is no 'it - other'
    and no order, and a wrong argument is refused in Python."""
    it = self.nodes.begin()
    with self.assertRaises(TypeError):
      it - self.nodes.end()
    with self.assertRaises(TypeError):
      it < self.nodes.end()
    with self.assertRaises(TypeError):
      it + 'a'
    with self.assertRaises(Exception):
      it['a']


if __name__ == '__main__':
  main()
