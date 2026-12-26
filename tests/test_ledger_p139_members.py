"""
TestLedgerP139Members tests a member of an enumerating class where Qt wants a
value of any type: in a QDebug, in a QVariant, through a 'Signal(object)', in
a list and a dict, and read back out of a QDataStream. Before 2026-12-17
'debug << Qt.Key.Key_A', 'signal.emit(Qt.Key.Key_A)' and 'QVariant([Qt.Key.
Key_A])' were refused (the ledger's P139 and P147), and a member of a class
whose numbers have no sign came back as another number (P148).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import tempfile
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.cute import CuteValue, Signal, Slot, qint8, qint64, quint8
from cutienator.cute import quint64
from cutienator.QtCore import QByteArray, QCborSimpleType
from cutienator.QtCore import QCborStreamReader, QDataStream
from cutienator.QtCore import QDebug, QDir, QEvent, QIODeviceBase
from cutienator.QtCore import QModelRoleData, QObject, QSettings, QString
from cutienator.QtCore import QPoint, Qt, QVariant
from cutienator.QtGui import QImage, QStandardItem
from cutienator.QtWidgets import QApplication, QLabel, QLineEdit, QStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

KEY = Qt.Key.Key_A
BOTH = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop


class Talker(QObject):
  """Hands anything over."""

  told = Signal(object)
  listed = Signal(list)
  mapped = Signal(dict)

  def __init__(self) -> None:
    """Nothing heard so far."""
    super().__init__()
    self.heard = []

  @Slot(object)
  def hear(self, value: object) -> None:
    """Keeps it."""
    self.heard.append(value)


class TestLedgerP139Members(BaseTest):
  """Tests members of enumerating classes as values of any type."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  @staticmethod
  def _written(*values: Any) -> str:
    """What a QDebug writes of some values."""
    text = QString()
    debug = QDebug(text)
    for value in values:
      debug << value
    del debug
    return str(text)

  def _streamed(self, member: Any) -> Any:
    """A member out of a QDataStream it was written into."""
    data = QByteArray()
    stream = QDataStream(data, QIODeviceBase.OpenModeFlag.WriteOnly)
    stream << member
    del stream
    return QDataStream(data) >> type(member)

  #@ TESTS

  def test_debug(self) -> None:
    """A QDebug writes a member as C++ names it."""
    flags = 'QFlags<Qt::AlignmentFlag>('
    self.assertEqual(self._written(KEY), 'Qt::Key_A ')
    self.assertEqual(QDebug.toString(KEY), 'Qt::Key_A')
    self.assertEqual(bytes(QDebug.toBytes(KEY)), b'Qt::Key_A')
    self.assertTrue(QDebug.toString(BOTH).startswith(flags))
    self.assertIn('AlignTop', QDebug.toString(BOTH))
    self.assertEqual(QDebug.toString(QImage.Format.Format_RGB32),
                     'QImage::Format_RGB32')
    self.assertEqual(QDebug.toString(QEvent.Type(2000)),
                     'QEvent::Type(2000)')
    self.assertEqual(self._written((KEY, 5)), 'std::tuple(Qt::Key_A, 5) ')
    self.assertEqual(self._written([KEY]), 'QList(QVariant(int, 65)) ')
    #  One Qt's meta-types do not know has an operator of its own, or is its
    #  number (2026-12-26, the ledger's P343).
    self.assertEqual(
        QDebug.toString(QDir.Filter.Dirs), 'QDir::Filters( Dirs ) ')
    self.assertEqual(QDebug.toString(QDir.SortFlag.Time), '1')

  def test_variant(self) -> None:
    """'QVariant.fromValue' keeps the type, 'QVariant()' the number."""
    held = QVariant.fromValue(KEY)
    self.assertEqual(held.typeName(), 'Qt::Key')
    self.assertIs(held.value(), KEY)
    self.assertIs(held.value(Qt.Key), KEY)
    self.assertEqual(held.value(int), 65)
    self.assertEqual(held.value(str), 'Key_A')
    held = QVariant.fromValue(BOTH)
    self.assertEqual(held.typeName(), 'QFlags<Qt::AlignmentFlag>')
    self.assertIs(held.value(), BOTH)
    for member in (KEY, BOTH, QDir.Filter.Dirs):
      self.assertEqual(QVariant(member).typeName(), 'int')
      self.assertEqual(QVariant(member).value(), member.value)
      self.assertIs(QVariant(member).value(type(member)), member)
    held = QVariant.fromValue(QDir.Filter.Dirs)
    self.assertEqual(held.typeName(), 'QFlags<QDir::Filter>')
    self.assertIs(held.value(), QDir.Filter.Dirs)
    held = QVariant.fromValue(QCborSimpleType.Null)
    self.assertEqual(held.typeName(), 'QCborSimpleType')
    self.assertIs(held.value(), QCborSimpleType.Null)
    self.assertEqual(
        QVariant.fromValue(QDir.SortFlag.Time).typeName(), 'int')
    own = QEvent.Type(2000)
    self.assertIs(QVariant.fromValue(own).value(QEvent.Type), own)
    with self.assertRaises(TypeError):
      QVariant(999999).value(Qt.GlobalColor)

  def test_list_and_dict(self) -> None:
    """In a list and a dict a member is its number, as in C++."""
    self.assertEqual(QVariant([KEY, 1]).value(), [65, 1])
    self.assertEqual(QVariant({'a': BOTH}).value(), {'a': 33})
    self.assertEqual(QVariant.fromValue([[KEY]]).value(), [[65]])
    self.assertEqual(QVariant([KEY]).value()[0], KEY)
    item = QStandardItem('a')
    item.setData([KEY, 'x'], Qt.ItemDataRole.UserRole)
    self.assertEqual(item.data(Qt.ItemDataRole.UserRole).value(), [65, 'x'])

  def test_settings(self) -> None:
    """What a QSettings keeps of members is read by any program."""
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'one.ini')
      settings = QSettings(path, QSettings.Format.IniFormat)
      settings.setValue('one', KEY)
      settings.setValue('flags', BOTH)
      settings.setValue('many', [KEY, BOTH])
      settings.sync()
      with open(path) as file:
        text = file.read()
      del settings
    self.assertIn('one=65', text)
    self.assertIn('flags=33', text)
    self.assertIn('many=65, 33', text)
    self.assertNotIn('Variant', text)

  def test_signal(self) -> None:
    """A slot of 'object' is handed the member itself."""
    talker = Talker()
    talker.told.connect(talker.hear)
    talker.listed.connect(talker.heard.append)
    talker.mapped.connect(talker.heard.append)
    own = QEvent.Type(2000)
    for member in (KEY, BOTH, QImage.Format.Format_RGB32, own):
      talker.told.emit(member)
      self.assertIs(talker.heard.pop(), member)
    talker.told.emit(QDir.Filter.Dirs)
    self.assertEqual(talker.heard.pop(), QDir.Filter.Dirs)
    talker.listed.emit([KEY, 2])
    self.assertEqual(talker.heard.pop(), [KEY, 2])
    talker.mapped.emit({'key': KEY})
    self.assertEqual(talker.heard.pop(), {'key': KEY})
    alone = object()
    talker.told.emit(alone)
    self.assertIs(talker.heard.pop(), alone)

  def test_properties_of_qt(self) -> None:
    """A property of Qt that is a member gives the member."""
    label, line = QLabel('a'), QLineEdit('a')
    self.assertTrue(label.setProperty('alignment', BOTH))
    self.assertIs(label.property('alignment').value(), BOTH)
    self.assertIs(line.property('echoMode').value(),
                  QLineEdit.EchoMode.Normal)
    self.assertIs(label.property('textFormat').value(),
                  Qt.TextFormat.AutoText)

  def test_role_data(self) -> None:
    """A QModelRoleData takes one as well."""
    data = QModelRoleData(0)
    data.setData(KEY)
    self.assertIs(data.data().value(), KEY)

  def test_no_sign(self) -> None:
    """Members whose numbers have no sign, in one byte and in four."""
    array = QCborStreamReader.Type.Array
    self.assertEqual(array.value, 128)
    custom = QStyle.ComplexControl.CC_CustomBase
    self.assertEqual(custom.value, 0xf0000000)
    for member in (array, custom, Qt.LayoutDirection.RightToLeft, KEY):
      self.assertIs(self._streamed(member), member)
      self.assertIs(CuteValue.fromVariant(CuteValue.toVariant(member)),
                    member)
    self.assertEqual(
        QVariant().emplace(array, QCborStreamReader.Type).value, 128)

  def test_every_member(self) -> None:
    """Every member of the enumerating classes of 'Qt', there and back."""
    count = 0
    for name in dir(Qt):
      held = getattr(Qt, name)
      if not isinstance(held, type) or not hasattr(held, '__cast_as__'):
        continue
      for member in held:
        back = CuteValue.fromVariant(CuteValue.toVariant(member))
        self.assertEqual(getattr(back, 'value', back), member.value, name)
        count += 1
    self.assertGreater(count, 900)

  def test_in_place(self) -> None:
    """The number 'emplace' gives holds the box it lies in."""
    for value, kind in ((-5, qint8), (7, int), (2.5, float), (True, bool),
                        (2 ** 63, quint64)):
      given = [QVariant().emplace(value, kind).value for _ in range(9)]
      self.assertEqual(given, [value] * 9, kind.__name__)
    box = QVariant()
    number = box.emplace(5, int)
    number.value = 9
    self.assertEqual(box.value(), 9)

  def test_sized_numbers(self) -> None:
    """'value' of a sized number."""
    self.assertEqual(QVariant(5).value(quint8), 5)
    self.assertIs(type(QVariant(5).value(quint8)), quint8)
    self.assertEqual(QVariant('12').value(qint64), 12)
    self.assertEqual(QVariant.fromValue(quint64(2 ** 63)).value(quint64),
                     2 ** 63)
    with self.assertRaises(OverflowError):
      QVariant(300).value(quint8)
    with self.assertRaises(TypeError):
      QVariant(QPoint(1, 2)).value(quint8)
