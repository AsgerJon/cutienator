"""
TestQtCoreQVariantValue tests what was written by hand in QVariant:
'value' and 'fromValue', Qt's templates, and '__cast_as__', by which a
value is taken wherever Qt takes a QVariant. They run against the real
target files of QtCore and QtGui.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestQtCoreQVariantValue(BaseTest):
  """In and out of a QVariant, as Qt does it."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def test_a_value_of_qt(self) -> None:
    """A QColor goes in by its QMetaType and comes out as a copy, as it
    is or converted by Qt."""
    from cutienator.QtCore import QVariant
    from cutienator.QtGui import QColor
    red = QColor('red')
    box = QVariant(red)
    self.assertEqual(box.typeName(), 'QColor')
    out = box.value()
    self.assertIsInstance(out, QColor)
    self.assertIsNot(out, red)
    self.assertEqual(out.name(), '#ff0000')
    self.assertEqual(box.value(QColor).name(), '#ff0000')
    self.assertEqual(box.value(str), '#ff0000')
    self.assertEqual(QVariant('#00ff00').value(QColor).name(), '#00ff00')
    self.assertEqual(QVariant.fromValue(red).value().name(), '#ff0000')

  def test_types_of_python(self) -> None:
    """Numbers, text and lists, as asked for, converted by Qt."""
    from cutienator.QtCore import QVariant
    self.assertEqual(QVariant('5').value(int), 5)
    self.assertEqual(QVariant('5').value(), '5')
    self.assertEqual(QVariant(5).value(float), 5.0)
    self.assertEqual(QVariant.fromValue([1, 'a']).value(), [1, 'a'])
    self.assertEqual(QVariant.fromValue([1, 'a']).value(list), [1, 'a'])
    self.assertEqual(QVariant.fromValue(5).typeName(), 'int')
    self.assertEqual(QVariant.fromValue(2 ** 40).typeName(), 'qlonglong')
    self.assertEqual(QVariant.fromValue(0.5).typeName(), 'double')
    self.assertEqual(QVariant.fromValue('a').typeName(), 'QString')
    self.assertEqual(QVariant.fromValue(True).typeName(), 'bool')
    self.assertEqual(QVariant.fromValue(2 ** 40).value(), 2 ** 40)
    for large in (2 ** 63, -2 ** 63 - 1, 2 ** 64 + 5):
      with self.subTest(large=large):
        with self.assertRaises(OverflowError):
          QVariant.fromValue(large)

  def test_nothing_and_refusals(self) -> None:
    """An empty box gives None, and no value of a class; what Qt cannot
    convert, or Python cannot take, is refused."""
    from cutienator.QtCore import QUrl, QVariant
    from cutienator.QtGui import QColor
    self.assertIsNone(QVariant().value())
    with self.assertRaises(TypeError):
      QVariant().value(int)
    with self.assertRaises(TypeError):
      QVariant(QUrl('x')).value(QColor)
    with self.assertRaises(TypeError):
      QVariant(5).value(object)
    with self.assertRaises(TypeError):
      QVariant(5)._findConverted('NoSuchTypeOfQt')
    #  Any object of Python is carried since the ledger's P221.
    thing = object()
    self.assertIs(QVariant.fromValue(thing).value(), thing)

  def test_an_object(self) -> None:
    """A QObject goes in by its address and comes out as itself, asked
    for as its class or one it is built on; another class is refused."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QObject, QTimer, QUrl, QVariant
    timer = QTimer()
    box = QVariant.fromValue(timer)
    self.assertIs(box.value(), timer)
    self.assertIs(box.value(QTimer), timer)
    self.assertIs(box.value(QObject), timer)
    with self.assertRaises(TypeError):
      box.value(type(self.app))
    with self.assertRaises(TypeError):
      QVariant(QUrl('x')).value(QTimer)
    nothing = ctypes.c_void_p(0)
    empty = QVariant._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_cute_variant_of', QVariant.__qobject_star__,
        ctypes.addressof(nothing)))
    self.assertIsNone(empty.value(QTimer))

  def test_an_enum(self) -> None:
    """A number comes out as an enum or flag of Qt, where it is one."""
    from cutienator.QtCore import QVariant, Qt
    self.assertEqual(QVariant(4).value(Qt.AlignmentFlag),
                     Qt.AlignmentFlag.AlignHCenter)
    with self.assertRaises(TypeError):
      QVariant(12345).value(Qt.ItemDataRole)

  def test_cast(self) -> None:
    """A value is made a QVariant where Qt takes one; an enum, None and
    what Qt has no QVariant of are not."""
    from cutienator.QtCore import QVariant, Qt
    from cutienator.QtGui import QColor
    self.assertIsInstance(QVariant.__cast_as__(QColor('red')), QVariant)
    for refused in (None, Qt.AlignmentFlag.AlignLeft, object()):
      with self.subTest(refused=refused):
        self.assertIs(QVariant.__cast_as__(refused), NotImplemented)

  def test_where_qt_takes_and_gives_a_qvariant(self) -> None:
    """A QColor is taken where Qt takes a QVariant; a function of Python
    standing in for one of Qt giving a QVariant may give a QColor."""
    from cutienator.QtCore import QAbstractListModel, QVariant
    from cutienator.QtGui import QColor, QStandardItem

    class Model(QAbstractListModel):
      """One row, blue in role 8."""

      def rowCount(self, parent: Any = None) -> int:
        """One row."""
        return 1

      def data(self, index: Any, role: int = 0) -> Any:
        """Blue in role 8, nothing else."""
        return QColor('blue') if role == 8 else QVariant()

    item = QStandardItem('a')
    item.setData(QColor('red'), 256)
    self.assertEqual(item.data(256).value().name(), '#ff0000')
    model = Model()
    self.assertEqual(model.index(0, 0).data(8).value().name(), '#0000ff')
    self.assertIsNone(model.index(0, 0).data(0).value())
