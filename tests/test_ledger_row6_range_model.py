"""
TestLedgerRow6RangeModel tests the constructor of the cute QRangeModel,
written by hand on 2026-12-14 (the ledger's row 6, Function Templates):
Qt's constructor is a function template over the type of the range, and
the cute one takes that type from the list it is handed, on the sixteen
rituals 'ritual_cute_range_model_of_<name>' of 'q_range_model.cpp'. The
tests run against the real target files. Where the target file of
QtCore here does not have those rituals yet, each test is skipped,
saying so: Summon makes them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _cells(model: Any) -> List[List[str]]:
  """Gives what a model shows, row by row, each cell as text."""
  return [[model.data(model.index(row, column)).toString()
           for column in range(model.columnCount())]
          for row in range(model.rowCount())]


class TestLedgerRow6RangeModel(BaseTest):
  """The constructor of QRangeModel, by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a model wants."""
    cls.app = _app()

  def setUp(self) -> None:
    """Skips where the target file of QtCore has not the rituals."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QRangeModel
    name = 'ritual_cute_range_model_of_QString'
    if name not in Rituals.getSigils('QtCore'):
      self.skipTest("the sigil file of QRangeModel has no '%s'" % name)
    try:
      QRangeModel(['a'])
    except NotImplementedError as missing:
      self.skipTest('the target file of QtCore is older: %s' % missing)

  def test_every_ritual_has_its_sigil_and_its_list(self) -> None:
    """Each ritual the cute class names is in the sigil file, and the
    sigil file has none of the name beyond them."""
    from cutienator.QtCore import QRangeModel
    import cutienator.occult as occult
    path = os.path.join(
        os.path.dirname(occult.__file__), 'rituals', 'QtCoreRituals',
        'q_range_model.json')
    with open(path) as file:
      sigils = json.load(file)['sigils']
    written = {name for name in sigils
               if name.startswith('ritual_cute_range_model_of_')}
    named = {*QRangeModel._getRangeRituals().values()}
    self.assertEqual(written, named)
    self.assertEqual(len(named), 16)
    for specialization, ritual in QRangeModel._getRangeRituals().items():
      make = specialization._getMadeSpecialization().__list_rituals__[
        'make']
      self.assertEqual(
          ritual[len('ritual_cute_range_model_of_'):],
          make[len('ritual_list_make_'):])

  def test_a_list_of_text_is_one_column(self) -> None:
    """'QList[str]' gives a model of one column holding the text."""
    from cutienator.QtCore import QList, QRangeModel
    model = QRangeModel(QList[str](['a', 'b', 'c']))
    self.assertEqual(model.rowCount(), 3)
    self.assertEqual(model.columnCount(), 1)
    self.assertEqual(_cells(model), [['a'], ['b'], ['c']])
    self.assertTrue(model.uglySide.isOurs())

  def test_lists_of_numbers(self) -> None:
    """A list of each type of number gives a model of that number."""
    from cutienator.QtCore import QList, QRangeModel
    whole = QRangeModel(QList[int]([1, 2, 3]))
    self.assertEqual(_cells(whole), [['1'], ['2'], ['3']])
    self.assertEqual(whole.data(whole.index(0, 0)).typeName(), 'int')
    real = QRangeModel(QList[float]([1.5, 2]))
    self.assertEqual(_cells(real), [['1.5'], ['2']])
    self.assertEqual(real.data(real.index(0, 0)).typeName(), 'double')
    names = ('float', 'quint32', 'qint64', 'quint64', 'qsizetype',
             'qint16', 'quint16', 'quint8', 'qint8')
    for name in names:
      model = QRangeModel(QList[name]([1, 0]))
      self.assertEqual(_cells(model), [['1'], ['0']], name)
    truth = QRangeModel(QList['bool']([True, False]))
    self.assertEqual(_cells(truth), [['true'], ['false']])

  def test_a_list_of_variants(self) -> None:
    """'QList[QVariant]' gives a model holding each value as it is."""
    from cutienator.QtCore import QList, QRangeModel, QVariant
    model = QRangeModel(QList[QVariant]([QVariant('a'), QVariant(2)]))
    self.assertEqual(_cells(model), [['a'], ['2']])
    self.assertEqual(model.data(model.index(0, 0)).typeName(), 'QString')
    self.assertEqual(model.data(model.index(1, 0)).typeName(), 'int')

  def test_a_list_of_lists_is_a_table(self) -> None:
    """A list of lists gives a table, each inner list a row."""
    from cutienator.QtCore import QList, QRangeModel, QStringList
    from cutienator.QtCore import QVariant
    text = QRangeModel(QList[QStringList]([['a', 'b'], ['c', 'd']]))
    self.assertEqual(text.rowCount(), 2)
    self.assertEqual(text.columnCount(), 2)
    self.assertEqual(_cells(text), [['a', 'b'], ['c', 'd']])
    rows = QList[QList[QVariant]]([[QVariant(1), QVariant('x')]])
    mixed = QRangeModel(rows)
    self.assertEqual(_cells(mixed), [['1', 'x']])

  def test_a_list_of_python(self) -> None:
    """A list or tuple of Python is a list of QVariant, and a list of
    rows a table of QVariant."""
    from cutienator.QtCore import QRangeModel, QUrl, QVariant
    model = QRangeModel(['a', 1, 2.5, True])
    self.assertEqual(_cells(model), [['a'], ['1'], ['2.5'], ['true']])
    names = [model.data(model.index(row, 0)).typeName()
             for row in range(4)]
    self.assertEqual(names, ['QString', 'int', 'double', 'bool'])
    self.assertEqual(_cells(QRangeModel(('a', 'b'))), [['a'], ['b']])
    table = QRangeModel([('Ada', 36), ['Bo', 41]])
    self.assertEqual(_cells(table), [['Ada', '36'], ['Bo', '41']])
    empty = QRangeModel([])
    self.assertEqual(empty.rowCount(), 0)
    kept = QRangeModel([QVariant('v'), QUrl('https://qt.io')])
    self.assertEqual(_cells(kept), [['v'], ['https://qt.io']])

  def test_the_model_owns_a_copy(self) -> None:
    """Changing the list afterwards changes nothing in the model, and
    changing the model changes nothing in the list."""
    from cutienator.QtCore import QList, QRangeModel, QVariant
    source = QList[str](['a', 'b'])
    model = QRangeModel(source)
    source.append('c')
    self.assertEqual(model.rowCount(), 2)
    self.assertTrue(model.setData(model.index(0, 0), QVariant('z')))
    self.assertEqual(_cells(model), [['z'], ['b']])
    self.assertEqual([*source], ['a', 'b', 'c'])

  def test_the_model_can_be_changed(self) -> None:
    """Rows and columns are put in and taken out through the model, and
    a change is told by 'dataChanged'."""
    from cutienator.QtCore import QRangeModel, QVariant
    table = QRangeModel([[1, 2], [3, 4]])
    told = []
    table.dataChanged.connect(lambda *given: told.append(len(given)))
    self.assertTrue(table.setData(table.index(1, 1), QVariant('new')))
    self.assertEqual(told, [3])
    self.assertEqual(_cells(table), [['1', '2'], ['3', 'new']])
    self.assertTrue(table.insertColumns(1, 1))
    self.assertEqual(_cells(table), [['1', '', '2'], ['3', '', 'new']])
    self.assertTrue(table.insertRows(0, 1))
    self.assertEqual(table.rowCount(), 3)
    self.assertTrue(table.removeRows(0, 2))
    self.assertEqual(_cells(table), [['3', '', 'new']])

  def test_the_parent(self) -> None:
    """A parent is handed on to Qt, and None is no parent."""
    from cutienator.QtCore import QList, QObject, QRangeModel
    parent = QObject()
    model = QRangeModel(['a'], parent)
    self.assertIs(QObject.parent(model), parent)
    typed = QRangeModel(QList[int]([1]), parent)
    self.assertIs(QObject.parent(typed), parent)
    self.assertIsNone(QObject.parent(QRangeModel(['a'], None)))
    self.assertIsNone(QObject.parent(QRangeModel(QList[int]([1]), None)))

  def test_a_class_built_on_it_takes_a_function_over(self) -> None:
    """A class of Python built on QRangeModel is asked by Qt."""
    from cutienator.QtCore import QRangeModel, Qt

    class Still(QRangeModel):
      """A model nothing of which can be chosen."""

      def flags(self, index: Any) -> Any:
        """No flag at all."""
        return Qt.ItemFlag.NoItemFlags

    model = Still(['a', 'b'])
    self.assertEqual(model.rowCount(), 2)
    self.assertEqual(model.flags(model.index(0, 0)),
                     Qt.ItemFlag.NoItemFlags)

  def test_what_is_refused(self) -> None:
    """A list of a specialization with no ritual, rows mixed with
    values, rows of unlike length, and what is no list at all."""
    from cutienator.QtCore import QList, QRangeModel, QUrl
    with self.assertRaises(TypeException):
      QRangeModel(QList[QUrl]([QUrl('a')]))
    with self.assertRaises(TypeError):
      QRangeModel([('a',), 3])
    with self.assertRaises(TypeError):
      QRangeModel([(1, 2), (3,)])
    with self.assertRaises(DispatchException):
      QRangeModel('abc')
    #  Objects of the program are rows as well, since the ledger's P221.
    thing = object()
    model = QRangeModel([thing])
    self.assertIs(model.index(0, 0).data().value(), thing)
    with self.assertRaises(TypeError):
      QRangeModel()
