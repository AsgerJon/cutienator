"""
'AbstractCute' (the ledger's P64, his go of 2026-12-13): an abstract
method of Qt in a cute class. A class of a program has to write it, as
worktoy's 'abstract' holds it to; an eldritch object, one Qt made of a
class of its own that writes the method in C++, runs the function under
'AbstractCute', the call to Qt, where worktoy's 'abstract' gave None.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.waitaminute.meta import MissingImplementation

from cutienator.cute import AbstractCute, CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Tuple


class QtLeftOpen(CuteMixin, metaclass=MetaCute):
  """A class of the test's own with two abstract methods, one alone and
  one under '@overload'. The function under each stands for the call to
  Qt: it says so in what it gives."""

  @AbstractCute
  def rowCount(self, parent: int) -> Tuple[str, Any]:
    """Stands for Qt's 'rowCount'."""
    return ('Qt', self, parent)

  @overload(int, str)
  @overload(str)
  @AbstractCute
  def data(self, *args: Any) -> Tuple[str, Any]:
    """Stands for Qt's 'data'."""
    return ('Qt', self, *args)


class Written(QtLeftOpen):
  """A class of a program that writes both."""

  def rowCount(self, parent: int) -> Tuple[str, Any]:
    return ('Python', parent)

  @overload(int, str)
  def data(self, role: int, name: str) -> Tuple[str, Any]:
    return ('Python', role, name)

  @overload(str)
  def data(self, name: str) -> Tuple[str, Any]:
    return ('Python', name)


class HalfWritten(QtLeftOpen):
  """A class of a program that leaves 'data' unwritten."""

  def rowCount(self, parent: int) -> Tuple[str, Any]:
    return ('Python', parent)


class AsksQt(QtLeftOpen):
  """A class of a program whose functions ask the class they are built
  on, as 'super().rowCount(parent)'."""

  def rowCount(self, parent: int) -> Any:
    return super().rowCount(parent)

  def data(self, *args: Any) -> Any:
    return super().data(*args)


class TestAbstractCute(unittest.TestCase):
  """What worktoy holds a class to, and what an object Qt made runs."""

  def test_it_is_an_abstract_of_worktoy(self) -> None:
    """To worktoy it is an 'abstract': the cute class is not made, and
    neither is a class leaving one unwritten. The message names what is
    missing."""
    self.assertIsInstance(QtLeftOpen.__dict__['rowCount'], abstract)
    self.assertIsInstance(QtLeftOpen.__dict__['rowCount'], AbstractCute)
    with self.assertRaises(MissingImplementation) as caught:
      QtLeftOpen()
    self.assertIn('rowCount', str(caught.exception))
    self.assertIn('data', str(caught.exception))
    with self.assertRaises(MissingImplementation) as caught:
      HalfWritten()
    self.assertIn('data', str(caught.exception))
    self.assertNotIn('rowCount', str(caught.exception))

  def test_a_class_writing_each_is_made(self) -> None:
    """A class of a program that writes each is made, and its own
    functions run."""
    written = Written()
    self.assertEqual(written.rowCount(3), ('Python', 3))
    self.assertEqual(written.data(1, 'a'), ('Python', 1, 'a'))
    self.assertEqual(written.data('a'), ('Python', 'a'))

  def test_an_object_qt_made_runs_the_function(self) -> None:
    """An object made as cutienator makes the cute object of one Qt
    hands out, by 'cls.__new__(cls)', runs the function under
    'AbstractCute': alone, and under '@overload' through worktoy's
    dispatcher."""
    handed = QtLeftOpen.__new__(QtLeftOpen)
    self.assertEqual(handed.rowCount(3), ('Qt', handed, 3))
    self.assertEqual(handed.data(1, 'a'), ('Qt', handed, 1, 'a'))
    self.assertEqual(handed.data('a'), ('Qt', handed, 'a'))

  def test_a_class_built_on_it_inherits_the_function(self) -> None:
    """An object Qt made of a class that leaves one unwritten runs the
    function for that one, and what the class wrote for the other."""
    handed = HalfWritten.__new__(HalfWritten)
    self.assertEqual(handed.rowCount(3), ('Python', 3))
    self.assertEqual(handed.data('a'), ('Qt', handed, 'a'))

  def test_super_reaches_the_function(self) -> None:
    """'super().rowCount(parent)' in a class of a program reaches the
    function under 'AbstractCute', where the body the dev tooling writes
    refuses an object of a Cute++ class."""
    asking = AsksQt()
    self.assertEqual(asking.rowCount(3), ('Qt', asking, 3))
    self.assertEqual(asking.data('a'), ('Qt', asking, 'a'))

  def test_read_on_the_class_it_gives_itself(self) -> None:
    """Read on the class it gives itself, with the name and the
    docstring of the function under it."""
    declared = QtLeftOpen.rowCount
    self.assertIsInstance(declared, AbstractCute)
    self.assertEqual(declared.__name__, 'rowCount')
    self.assertEqual(declared.__doc__, "Stands for Qt's 'rowCount'.")

  def test_worktoy_alone_refuses_a_body(self) -> None:
    """worktoy's own 'abstract' still refuses a function with a body:
    the body is what 'AbstractCute' adds."""
    with self.assertRaises(TypeError):
      @abstract
      def rowCount(self, parent: int) -> int:
        return 0


@unittest.skipIf(
    os.environ.get('QT_QPA_PLATFORM', '') != 'offscreen' and (
        not os.environ.get('DISPLAY')
        and not os.environ.get('WAYLAND_DISPLAY')),
    'no display to make a QListWidget on')
class TestEldritchModel(unittest.TestCase):
  """The model of a QListWidget, an object of Qt's own 'QListModel'
  shown as a QAbstractListModel: what the ledger's P64 was seen on."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application, or takes the one there is."""
    from cutienator.QtWidgets import QApplication
    cls.application = QApplication.instance() or QApplication(sys.argv)

  def test_the_model_answers_as_qt_does(self) -> None:
    """'rowCount' and 'data', abstract methods of QAbstractItemModel,
    give Qt's answers on the model of a QListWidget, where they gave
    None."""
    from cutienator.QtCore import QAbstractListModel, QModelIndex
    from cutienator.QtWidgets import QListWidget
    listWidget = QListWidget()
    listWidget.addItem('a')
    listWidget.addItem('b')
    model = listWidget.model()
    self.assertIsInstance(model, QAbstractListModel)
    self.assertEqual(model.rowCount(QModelIndex()), 2)
    index = model.index(1, 0, QModelIndex())
    self.assertEqual(model.data(index, 0).value(), 'b')

  def test_the_validator_of_a_spin_box_answers(self) -> None:
    """'validate', an abstract method of QValidator kept by hand, calls
    Qt on the validator of the line edit inside a QSpinBox, an object of
    a class of Qt's own shown as a QValidator (the ledger's P79)."""
    from cutienator.QtGui import QValidator
    from cutienator.QtWidgets import QLineEdit, QSpinBox
    spinBox = QSpinBox()
    spinBox.setRange(0, 99)
    validator = spinBox.findChild(QLineEdit).validator()
    self.assertIs(type(validator), QValidator)
    self.assertFalse(validator.uglySide.isOurs())
    self.assertEqual(
        validator.validate('12', 2), (QValidator.State.Acceptable, '12', 2))
    self.assertIs(validator.validate('abc', 3)[0], QValidator.State.Invalid)
    self.assertIs(validator.validate('500', 3)[0], QValidator.State.Invalid)

  def test_a_class_of_a_program_is_held_to_them(self) -> None:
    """A class of a program built on QAbstractListModel that leaves
    'rowCount' unwritten is not made; one asking Qt for it by 'super()'
    is told Qt has none of its own."""
    from cutienator.QtCore import QAbstractListModel, QModelIndex

    class LeavesRowCount(QAbstractListModel):
      def data(self, index: Any, role: int) -> Any:
        return None

    class AsksForRowCount(QAbstractListModel):
      def rowCount(self, parent: Any) -> int:
        return super().rowCount(parent)

      def data(self, index: Any, role: int) -> Any:
        return None

    with self.assertRaises(MissingImplementation):
      LeavesRowCount()
    with self.assertRaises(NotImplementedError) as caught:
      AsksForRowCount().rowCount(QModelIndex())
    self.assertIn('abstract method', str(caught.exception))


if __name__ == '__main__':
  unittest.main()
