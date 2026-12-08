"""
TestLedgerByHandQtDesigner tests the item of the ledger of QtDesigner
written by hand on 2026-12-07 that stays in Qt's public API:
'QDesignerPromotionInterface.promotedClasses' on Qt's list of promoted
classes. They run against the real target files. Where a check stands on a ritual the
target files here do not have yet (one written by hand on 2026-12-07), it
is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication when
  none is made yet."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


def _createProperty(name: str, number: Any = None, enum: Any = None) -> Any:
  """Gives a DomProperty of an attribute name, holding a number or the
  name of a member of an enum."""
  from cutienator.QtDesigner import DomProperty
  made = DomProperty()
  made.setAttributeName(name)
  if number is not None:
    made.setElementNumber(number)
  if enum is not None:
    made.setElementEnum(enum)
  return made


class _OrSkip:
  """The '_orSkip' of the tests of this file."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])


class TestLedgerByHandQtDesigner(_OrSkip, BaseTest):
  """The map of properties and the list of promoted classes."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QAbstractFormBuilder   # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QDesignerPromotionInterface  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_promoted_class_list(self) -> None:
    """The list of Qt of promoted classes, made of a list or tuple of
    Python, each element a copy Python owns."""
    from cutienator.QtCore import QList
    from cutienator.QtDesigner import QDesignerPromotionInterface
    PromotedClass = QDesignerPromotionInterface.PromotedClass
    kind = QList[PromotedClass]
    made = kind([PromotedClass(), PromotedClass(), PromotedClass()])
    self.assertEqual(self._orSkip(lambda: len(made)), 3)
    for element in made:
      self.assertIsInstance(element, PromotedClass)
      self.assertIsNone(element.baseItem)
      self.assertIsNone(element.promotedItem)
    self.assertEqual(len(kind((PromotedClass(),))), 1)
    self.assertEqual(len(kind()), 0)
    with self.assertRaises(TypeError):
      kind([PromotedClass(), 5])

  def test_promoted_classes_written_by_python(self) -> None:
    """Qt calls the 'promotedClasses' a class of Python wrote, and gets
    its list."""
    from cutienator.QtCore import QList
    from cutienator.QtDesigner import QDesignerPromotionInterface
    from cutienator.occult import Rituals
    PromotedClass = QDesignerPromotionInterface.PromotedClass
    self.assertNotIn('__virtual_left_out__',
                     vars(QDesignerPromotionInterface))
    self.assertIn('promotedClasses', vars(QDesignerPromotionInterface)[
        '__virtual_functions__'])
    given = []  # type: List[Any]

    class Promotion(QDesignerPromotionInterface):
      """Gives what 'given' holds."""

      def promotedClasses(self) -> Any:
        """The promoted classes."""
        return given[0]

      def referencedPromotedClassNames(self) -> Any:
        """None referenced."""
        return set()

      def addPromotedClass(self, a: Any, b: Any, c: Any, d: Any) -> bool:
        """Adds nothing."""
        return False

      def removePromotedClass(self, a: Any, b: Any) -> bool:
        """Removes nothing."""
        return False

      def changePromotedClassName(self, a: Any, b: Any, c: Any) -> bool:
        """Changes nothing."""
        return False

      def setPromotedClassIncludeFile(self, a: Any, b: Any, c: Any) -> bool:
        """Sets nothing."""
        return False

      def promotionBaseClasses(self) -> Any:
        """No base classes."""
        return []

    promotion = Promotion()
    ritual = 'ritual_ZNK27QDesignerPromotionInterface15promotedClassesEv'

    def askQt() -> Any:
      """What Qt's 'promotedClasses()' gives, through the C++ object."""
      address = Rituals.callFrom(
          'QtDesigner', ritual, promotion.uglySide.getAddress())
      return QList[PromotedClass]._cuteOwning(address)

    given.append(QList[PromotedClass]([PromotedClass(), PromotedClass()]))
    found = self._orSkip(askQt)
    self.assertIsInstance(found, QList[PromotedClass])
    self.assertEqual(len(found), 2)
    given[0] = (PromotedClass(),)
    self.assertEqual(len(askQt()), 1)
    given[0] = []
    self.assertEqual(len(askQt()), 0)
    given[0] = [5]
    with self.assertRaises(TypeError):
      askQt()
