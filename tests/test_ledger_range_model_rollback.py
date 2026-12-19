"""
TestLedgerRangeModelRollback tests what 'QRangeModelImplBase' gives and
does around its QRangeModel, built by hand on 2026-12-19 (row 6 of the
remaining ledger). 'getImplementation(model)' gave the implementation
inside a QRangeModel and handed the model over for good: a model whose
implementation was asked for was never removed, and an implementation
used after Qt removed its model read freed memory, and the program
ended. Now the implementation holds its model and asks for it before
each use. 'blockDataChangedDispatch' was a stub; it gives a
'QScopedValueRollback[bool]', the cute class of Qt's
QScopedValueRollback<bool>, used as a 'with' block. Qt's flag is read
through the rollback's own reference to it, its first member. What each
test expects was first seen with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import sys
from typing import Any, Callable

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.QtCore import (
  QCoreApplication, QEvent, QModelIndex, QObject, QRangeModel,
  QRangeModelImplBase, QScopedValueRollback)


class TestLedgerRangeModelRollback(BaseTest):
  """The implementation of a QRangeModel, and the block of its flag."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a model wants."""
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QCoreApplication(sys.argv[:1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _settle() -> None:
    """Runs what Qt removes later, and Python's collector."""
    for _ in range(3):
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
      gc.collect()

  @staticmethod
  def _place(held: Any) -> int:
    """The address of Qt's flag: the first member of the C++ rollback is
    the reference to it."""
    address = held.__ugly_side__.getAddress()
    return ctypes.c_void_p.from_address(address).value

  @staticmethod
  def _flag(place: int) -> bool:
    """Qt's flag, read at its address."""
    return ctypes.c_bool.from_address(place).value

  def _refused(self, call: Callable[[], Any]) -> str:
    """Runs a call that must raise RuntimeError; gives the message."""
    with self.assertRaises(RuntimeError) as context:
      call()
    return str(context.exception)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE IMPLEMENTATION AND ITS MODEL # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_implementation_of_a_model(self) -> None:
    """It answers for its model, and gives the model back."""
    model = QRangeModel(['a', 'b'])
    impl = QRangeModelImplBase.getImplementation(model)
    self.assertEqual(impl.rowCount(QModelIndex()), 2)
    self.assertIs(impl.itemModel(), model)

  def test_none_is_refused(self) -> None:
    """Qt reads the model without a look: None ended the program."""
    with self.assertRaises(DispatchException):
      QRangeModelImplBase.getImplementation(None)

  def test_used_after_delete_later(self) -> None:
    """Each use after Qt removed the model raises: it read freed memory,
    and the program ended."""
    model = QRangeModel(['a', 'b'])
    impl = QRangeModelImplBase.getImplementation(model)
    index = model.index(1, 0)
    model.deleteLater()
    self._settle()
    said = self._refused(lambda: impl.rowCount(QModelIndex()))
    self.assertIn('QRangeModel', said)
    self._refused(impl.itemModel)
    self._refused(lambda: impl.data(index, 0))
    self._refused(impl.blockDataChangedDispatch)

  def test_used_after_the_parent_went(self) -> None:
    """The same where the parent of the model is removed."""
    parent = QObject()
    model = QRangeModel(['a', 'b'], parent)
    impl = QRangeModelImplBase.getImplementation(model)
    del model
    parent.deleteLater()
    self._settle()
    self._refused(lambda: impl.rowCount(QModelIndex()))

  def test_the_model_goes_when_let_go_of(self) -> None:
    """The implementation holds its model; once both are let go of, the
    model goes: it was kept for good."""
    seen = []
    model = QRangeModel(['a', 'b'])
    model.destroyed.connect(lambda *_: seen.append('destroyed'))
    impl = QRangeModelImplBase.getImplementation(model)
    del model
    self._settle()
    self.assertEqual(seen, [])
    self.assertEqual(impl.rowCount(QModelIndex()), 2)
    del impl
    self._settle()
    self.assertEqual(seen, ['destroyed'])

  def test_a_model_nothing_else_holds(self) -> None:
    """One line: the implementation holds the model it was asked of."""
    impl = QRangeModelImplBase.getImplementation(QRangeModel(['a']))
    self._settle()
    self.assertEqual(impl.rowCount(QModelIndex()), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE BLOCK  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_block_sets_and_undoes_the_flag(self) -> None:
    """Qt's flag is set in the block and undone after it."""
    model = QRangeModel(['a', 'b'])
    impl = QRangeModelImplBase.getImplementation(model)
    with impl.blockDataChangedDispatch() as held:
      self.assertIsInstance(held, QScopedValueRollback[bool])
      place = self._place(held)
      self.assertTrue(self._flag(place))
    self.assertFalse(self._flag(place))

  def test_nested_blocks(self) -> None:
    """The inner block gives back what the outer one set."""
    model = QRangeModel(['a'])
    impl = QRangeModelImplBase.getImplementation(model)
    with impl.blockDataChangedDispatch() as outer:
      place = self._place(outer)
      with impl.blockDataChangedDispatch():
        self.assertTrue(self._flag(place))
      self.assertTrue(self._flag(place))
    self.assertFalse(self._flag(place))

  def test_held_without_a_block(self) -> None:
    """Held without 'with', the block ends as the object goes."""
    model = QRangeModel(['a'])
    impl = QRangeModelImplBase.getImplementation(model)
    held = impl.blockDataChangedDispatch()
    place = self._place(held)
    self.assertTrue(self._flag(place))
    del held
    gc.collect()
    self.assertFalse(self._flag(place))

  def test_commit_keeps_the_value(self) -> None:
    """After 'commit' the flag keeps what it holds, as in C++."""
    model = QRangeModel(['a'])
    impl = QRangeModelImplBase.getImplementation(model)
    with impl.blockDataChangedDispatch() as held:
      place = self._place(held)
      held.commit()
    self.assertTrue(self._flag(place))

  def test_used_after_the_block(self) -> None:
    """After the block each use raises; ending it again does nothing."""
    model = QRangeModel(['a'])
    impl = QRangeModelImplBase.getImplementation(model)
    with impl.blockDataChangedDispatch() as held:
      pass
    self._refused(held.commit)
    self._refused(held.__enter__)
    held.__exit__(None, None, None)

  def test_an_exception_goes_on(self) -> None:
    """An exception of the block goes on, and the block ends."""
    model = QRangeModel(['a'])
    impl = QRangeModelImplBase.getImplementation(model)
    with self.assertRaises(KeyError):
      with impl.blockDataChangedDispatch() as held:
        raise KeyError('mine')
    self._refused(held.commit)

  def test_the_model_goes_while_held(self) -> None:
    """Once Qt removed the model, nothing is written there: each use
    raises, and letting go ends well."""
    model = QRangeModel(['a'])
    impl = QRangeModelImplBase.getImplementation(model)
    held = impl.blockDataChangedDispatch()
    model.deleteLater()
    self._settle()
    said = self._refused(held.commit)
    self.assertIn('QRangeModel', said)
    self._refused(held.__enter__)
    del held
    self._settle()

  def test_the_model_goes_inside_the_block(self) -> None:
    """The end of the block writes nothing where the model was."""
    model = QRangeModel(['a'])
    impl = QRangeModelImplBase.getImplementation(model)
    with impl.blockDataChangedDispatch() as held:
      model.deleteLater()
      self._settle()
    self.assertTrue(held.__ugly_side__.isEmptied())

  def test_a_bare_implementation_is_refused(self) -> None:
    """One Python made has no model for Qt to read."""
    with self.assertRaises(TypeError):
      QRangeModelImplBase(None).blockDataChangedDispatch()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE CLASS TEMPLATE # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class_template(self) -> None:
    """'QScopedValueRollback[bool]' is made once; Qt hands out no other,
    and a program makes none."""
    made = QScopedValueRollback[bool]
    self.assertIs(made, QScopedValueRollback[bool])
    self.assertEqual(made.__name__, 'QScopedValueRollback[bool]')
    self.assertTrue(issubclass(made, QScopedValueRollback))
    with self.assertRaises(TypeError):
      _ = QScopedValueRollback[int]
    with self.assertRaises(TypeError):
      _ = made[bool]
    with self.assertRaises(EldritchError):
      made()
    with self.assertRaises(EldritchError):
      QScopedValueRollback()
