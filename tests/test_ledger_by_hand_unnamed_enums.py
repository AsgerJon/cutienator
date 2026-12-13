"""
The enums Qt writes in a class without a name, as 'enum { Type = 1,
UserType = 65536 };' in QGraphicsItem (the ledger's row 34, written by
hand on 2026-12-13). Each has a class under a name cutienator invented,
as 'QGraphicsItem.ItemType', which says so itself ('isInvented'). Each
name of such an enum is a name of the class around it, as in C++, the
very member the enum has: 'QGraphicsItem.Type is
QGraphicsItem.ItemType.Type'. It is a member of an enum and never a
plain number, and it does what Qt's number does where Qt takes or gives
that number.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import sys
import unittest
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  Each name with its part, its class, the name cutienator invented for
#  its enum and Qt's number for it, in Qt 6.12.0.
NAMES = (
    ('QtCore', 'QCalendar', 'Year', 'Unspecified', -2147483648),
    ('QtCore', 'QCoreApplication', 'CompiledVersion', 'ApplicationFlags',
     0x060c00),
    ('QtCore', 'QObjectData', 'Limit', 'CheckForParentChildLoopsWarnDepth',
     4096),
    ('QtGui', 'QWheelEvent', 'DeltaStep', 'DefaultDeltasPerStep', 120),
    ('QtWidgets', 'QGraphicsItem', 'ItemType', 'Type', 1),
    ('QtWidgets', 'QGraphicsItem', 'ItemType', 'UserType', 65536),
    ('QtWidgets', 'QGraphicsPathItem', 'ItemType', 'Type', 2),
    ('QtWidgets', 'QGraphicsRectItem', 'ItemType', 'Type', 3),
    ('QtWidgets', 'QGraphicsEllipseItem', 'ItemType', 'Type', 4),
    ('QtWidgets', 'QGraphicsPolygonItem', 'ItemType', 'Type', 5),
    ('QtWidgets', 'QGraphicsLineItem', 'ItemType', 'Type', 6),
    ('QtWidgets', 'QGraphicsPixmapItem', 'ItemType', 'Type', 7),
    ('QtWidgets', 'QGraphicsTextItem', 'ItemType', 'Type', 8),
    ('QtWidgets', 'QGraphicsSimpleTextItem', 'ItemType', 'Type', 9),
    ('QtWidgets', 'QGraphicsItemGroup', 'ItemType', 'Type', 10),
    ('QtWidgets', 'QGraphicsWidget', 'ItemType', 'Type', 11),
    ('QtWidgets', 'QGraphicsProxyWidget', 'ItemType', 'Type', 12),
    ('QtSvgWidgets', 'QGraphicsSvgItem', 'ItemType', 'Type', 13),
    ('QtMultimediaWidgets', 'QGraphicsVideoItem', 'ItemType', 'Type', 14),
)


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication
  where none is made yet."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerByHandUnnamedEnums(unittest.TestCase):
  """The names of the enums Qt writes in a class without a name."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which the graphics items want."""
    cls.app = _app()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TESTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_each_name_is_a_member_of_its_class(self) -> None:
    """Each name is had through its class, is a member of an enum with
    Qt's number and its own name, and is no plain number."""
    from cutienator.cute import CuteNum
    for partName, className, _, name, number in NAMES:
      with self.subTest(className=className, name=name):
        part = importlib.import_module('cutienator.%s' % partName)
        member = getattr(getattr(part, className), name)
        self.assertIsInstance(member, CuteNum)
        self.assertNotIsInstance(member, int)
        self.assertEqual(member.value, number)
        self.assertEqual(member.name, name)
        self.assertEqual(member, number)

  def test_the_short_name_is_the_member_of_the_invented_enum(self) -> None:
    """'QGraphicsItem.Type' is 'QGraphicsItem.ItemType.Type', the very
    same member, and so for each; the enum says its name is invented,
    and its docstring says whose the name is."""
    for partName, className, enumName, name, _ in NAMES:
      with self.subTest(className=className, name=name):
        part = importlib.import_module('cutienator.%s' % partName)
        cuteClass = getattr(part, className)
        enumClass = getattr(cuteClass, enumName)
        self.assertIs(getattr(cuteClass, name), getattr(enumClass, name))
        self.assertIs(enumClass.isInvented(), True)
        self.assertFalse(enumClass.isScoped())
        said = ' '.join(enumClass.__doc__.split())
        self.assertIn("cutienator's own, not Qt's", said)
        self.assertIn("'%s.%s' is '%s.%s.%s'" % (
            className, name, className, enumName, name), said)

  def test_an_enum_qt_named_is_not_invented(self) -> None:
    """An enum under Qt's own name says so, 'ItemType' of
    QListWidgetItem as 'AspectRatioMode' of Qt; and 'invented' is a
    bool or is refused."""
    from worktoy.keenum import Kee
    from worktoy.waitaminute import TypeException
    from cutienator.cute import CuteNum
    from cutienator.QtCore import Qt
    from cutienator.QtWidgets import QListWidgetItem
    self.assertIs(QListWidgetItem.ItemType.isInvented(), False)
    self.assertIs(Qt.AspectRatioMode.isInvented(), False)
    self.assertIs(QListWidgetItem.UserType,
                  QListWidgetItem.ItemType.UserType)

    class Wrong(CuteNum, invented='yes'):
      """Says 'invented' with what is no bool."""

      One = Kee[int](1)

    with self.assertRaises(TypeException):
      Wrong.isInvented()

  def test_a_name_inside_a_namespace_class(self) -> None:
    """The name of a class written inside a namespace of Qt:
    'QtConcurrent::Median::BufferSize', of the invented 'Size'."""
    from cutienator import QtConcurrent
    Median = QtConcurrent.Median
    self.assertEqual(Median.BufferSize.value, 7)
    self.assertEqual(Median.BufferSize.name, 'BufferSize')
    self.assertIs(Median.BufferSize, Median.Size.BufferSize)
    self.assertIs(Median.Size.isInvented(), True)

  def test_members_qt_writes_in_a_namespace_without_a_class(self) -> None:
    """The ledger's P74: Qt writes members in a namespace with no
    enumerating class. Each has one in a file of its own in the package
    of its namespace, and is a name of that package, as C++ has it."""
    from cutienator import QtConcurrent
    from cutienator.cute import CuteNum
    from cutienator.QtConcurrent import ReduceQueueLimits
    from cutienator.QtConcurrent import ReduceQueueStartLimit
    from cutienator.QtScxml import QScxmlExecutableContent as content
    #  The name is the one Qt's documentation gives, so not invented.
    self.assertFalse(ReduceQueueLimits.isInvented())
    self.assertEqual(
        ReduceQueueLimits.getQtName(), 'QtConcurrent.ReduceQueueLimits')
    self.assertIs(
        ReduceQueueStartLimit, ReduceQueueLimits.ReduceQueueStartLimit)
    self.assertIsInstance(ReduceQueueStartLimit, CuteNum)
    self.assertEqual(ReduceQueueStartLimit, 20)
    self.assertEqual(QtConcurrent.ReduceQueueThrottleLimit, 30)
    self.assertIn('ReduceQueueThrottleLimit', QtConcurrent.__all__)
    #  Four enums of one member each, under one invented name.
    self.assertTrue(content.NoId.isInvented())
    self.assertEqual(
        content.NoId.getQtName(), 'QScxmlExecutableContent.NoId')
    names = ('NoContainer', 'NoString', 'NoInstruction', 'NoEvaluator')
    self.assertEqual([member.name for member in content.NoId], [*names])
    for name in names:
      with self.subTest(name=name):
        member = getattr(content, name)
        self.assertIs(member, getattr(content.NoId, name))
        self.assertIsInstance(member, CuteNum)
        self.assertEqual(member, -1)
        self.assertIn(name, content.__all__)
    self.assertIsNot(content.NoString, content.NoContainer)

  def test_a_class_built_on_another_has_both(self) -> None:
    """QGraphicsPathItem has its own 'Type' and the 'UserType' of
    QGraphicsItem, the very member; the 'Type' of each class is its
    own."""
    from cutienator.QtWidgets import QGraphicsItem, QGraphicsPathItem
    from cutienator.QtWidgets import QGraphicsRectItem
    self.assertIs(QGraphicsPathItem.UserType, QGraphicsItem.UserType)
    self.assertIs(QGraphicsItem.UserType, QGraphicsItem.ItemType.UserType)
    self.assertIs(QGraphicsPathItem.Type, QGraphicsPathItem.ItemType.Type)
    self.assertIsNot(QGraphicsPathItem.Type, QGraphicsItem.Type)
    self.assertIsNot(QGraphicsPathItem.Type, QGraphicsRectItem.Type)
    self.assertEqual(QGraphicsItem.UserType + 1, 65537)

  def test_type_gives_the_number_of_the_name(self) -> None:
    """Qt's 'type()' of an item gives the number its class names
    'Type', and an object has the name as its class has it."""
    from cutienator.QtWidgets import QGraphicsEllipseItem
    from cutienator.QtWidgets import QGraphicsLineItem, QGraphicsRectItem
    from cutienator.QtWidgets import QGraphicsSimpleTextItem
    for itemClass in (QGraphicsRectItem, QGraphicsEllipseItem,
                      QGraphicsLineItem, QGraphicsSimpleTextItem):
      with self.subTest(itemClass=itemClass.__name__):
        item = itemClass()
        self.assertEqual(item.type(), itemClass.Type)
        self.assertIs(item.Type, itemClass.Type)

  def test_a_name_goes_where_qt_takes_its_number(self) -> None:
    """'QCalendar.Unspecified' is taken where Qt takes the 'int' of a
    year: February of no year has 29 days."""
    from cutienator.QtCore import QCalendar
    calendar = QCalendar()
    self.assertEqual(calendar.daysInMonth(2, QCalendar.Unspecified), 29)
    self.assertEqual(calendar.daysInMonth(2, 2025), 28)

  def test_a_subclass_of_a_program_counts_from_user_type(self) -> None:
    """A class of a program writes 'type' anew from 'UserType', as
    Qt's documentation has it, and Qt calls it."""
    from cutienator.QtWidgets import QGraphicsItem, QGraphicsRectItem

    class Own(QGraphicsRectItem):
      """An item of a type of the program."""

      def type(self) -> int:
        """The first number a program may use, and one."""
        return QGraphicsItem.UserType + 1

    item = Own()
    self.assertEqual(item.type(), 65537)
    self.assertGreater(item.type(), QGraphicsItem.UserType.value)
