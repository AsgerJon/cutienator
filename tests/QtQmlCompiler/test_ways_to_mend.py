"""
TestWaysToMend makes what a program that reads QML says about a wrong line,
and how it is to be mended. By hand: Charon has no two objects of these
classes to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QList
from cutienator.QtQmlCompiler import QQmlSA

from tests.kept_test import KeptTest


class TestWaysToMend(KeptTest):
  """QQmlSA.DocumentEdit, QQmlSA.FixSuggestion and their like."""

  @classmethod
  def setUpClass(cls) -> None:
    """The package has to be there."""
    super().setUpClass()
    if 'QtQmlCompiler' not in Rituals.getInstalledParts():
      raise SkipTest('QtQmlCompiler is not installed here')

  def test_edit(self) -> None:
    """A file, a place in it, and what is to stand there."""
    place = QQmlSA.SourceLocation(5, 3, 2, 1)
    one = QQmlSA.DocumentEdit('a.qml', place, 'needle')
    self.assertEqual(
        (one.filename(), one.location(), one.replacement()),
        ('a.qml', place, 'needle'))
    copy = QQmlSA.DocumentEdit(one)
    self.assertTrue(copy == one)
    self.assertFalse(copy != one)
    for other in (
        QQmlSA.DocumentEdit('b.qml', place, 'needle'),
        QQmlSA.DocumentEdit('a.qml', place, 'hay'),
        QQmlSA.DocumentEdit(
            'a.qml', QQmlSA.SourceLocation(6, 3, 2, 1), 'needle')):
      self.assertTrue(other != one)
      self.assertFalse(other == one)

  def test_suggestion(self) -> None:
    """In words, with one edit or more."""
    place = QQmlSA.SourceLocation(5, 3, 2, 1)
    first = QQmlSA.DocumentEdit('a.qml', place, 'needle')
    second = QQmlSA.DocumentEdit('b.qml', place, 'hay')
    one = QQmlSA.FixSuggestion('write it so', place, first)
    self.assertEqual(one.description(), 'write it so')
    self.assertEqual(one.location(), place)
    self.assertEqual([*one.documentEdits()], [first])
    many = QQmlSA.FixSuggestion(
        'write it so', place, QList[QQmlSA.DocumentEdit]([first]))
    self.assertTrue(one == many)
    self.assertFalse(one != many)
    copy = QQmlSA.FixSuggestion(one)
    self.assertTrue(copy == one)
    copy.addDocumentEdit(second)
    self.assertEqual([*copy.documentEdits()], [first, second])
    #  The copy went its own way.
    self.assertEqual([*one.documentEdits()], [first])
    self.assertTrue(copy != one)
    self.assertFalse(copy == one)
    self.assertFalse(one.isAutoApplicable())
    one.setAutoApplicable()
    self.assertTrue(one.isAutoApplicable())
    self.assertTrue(one != many)

  def test_lists_of_nothing(self) -> None:
    """The lists of what a type has, before there is one."""
    for kind in (QQmlSA.Binding.Bindings, QQmlSA.Method.Methods):
      with self.subTest(kind=kind.__name__):
        one = kind()
        self.assertEqual([*one], [])
        self.assertEqual([*kind(one)], [])

  def test_literals(self) -> None:
    """Which kinds of values are written as they are."""
    kinds = QQmlSA.BindingType
    literal = {kinds.StringLiteral, kinds.RegExpLiteral,
               kinds.NumberLiteral, kinds.BoolLiteral, kinds.Null}
    for kind in kinds:
      self.assertEqual(
          QQmlSA.Binding.isLiteralBinding(kind), kind in literal, kind)
