"""
TestMadeAtOnce checks that what the constructor of a class reads is read as
the program makes the object, and not as it first uses it: the clock, a file,
a folder, and the language, font and colors of the program. By hand.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import time

from cutienator.QtCore import QByteArray, QCborArray, QCborValue
from cutienator.QtCore import QCoreApplication, QDeadlineTimer, QDir
from cutienator.QtCore import QDirIterator, QEventLoop, QEventLoopLocker
from cutienator.QtCore import QFile, QIODevice, QJsonValue, QList, QLocale
from cutienator.QtCore import QMap, QModelRoleData, QPointF, QSize
from cutienator.QtCore import QStringList, QTemporaryDir, QTimer, QUrl
from cutienator.QtCore import QVariant, Qt
from cutienator.QtGui import QColor, QFont, QIcon, QImage, QPalette, QPixmap
from cutienator.QtGui import QTextTableCell
from cutienator.QtWidgets import QApplication, QHeaderView, QStyleOption
from cutienator.QtWidgets import QStyleOptionHeader, QTableWidget

from tests.cute.own_program import runProgram
from tests.in_folder import InFolder

#  What needs an application waits for it, where a program names it before.
EARLY = """
from cutienator.QtGui import QFont, QGuiApplication, QPixmap
SMALL, LETTERS = QPixmap(3, 4), QFont('Some', 7)
app = QGuiApplication([])
print(SMALL.width(), SMALL.height(), LETTERS.pointSize())
"""


class TestMadeAtOnce(InFolder):
  """The classes named in 'CuteMixin.__prompt_classes__', some of each kind,
  and a function a class declares again."""

  @classmethod
  def setUpClass(cls) -> None:
    """Pictures and widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication([])

  def test_clock(self) -> None:
    """The time runs from where it is made."""
    one = QDeadlineTimer(60000)
    time.sleep(0.05)
    self.assertLess(one.remainingTime(), 59960)
    self.assertGreater(one.remainingTime(), 30000)
    self.assertTrue(QDeadlineTimer(0).hasExpired())

  def test_language(self) -> None:
    """The one the program had, whatever it sets after."""
    before = QLocale()
    self.addCleanup(QLocale.setDefault, before)
    QLocale.setDefault(QLocale('en_US'))
    one = QLocale()
    QLocale.setDefault(QLocale('da_DK'))
    self.assertEqual((one.name(), QLocale().name()), ('en_US', 'da_DK'))

  def test_font_and_colors(self) -> None:
    """Those of the application at that time, in a style option as well."""
    font, colors = QApplication.font(), QApplication.palette()
    self.addCleanup(QApplication.setFont, font)
    self.addCleanup(QApplication.setPalette, colors)
    role, was = QPalette.ColorRole.Window, colors.color(
        QPalette.ColorRole.Window)
    one, seen, option = QFont(), QPalette(), QStyleOption()
    large, other = QFont(font), QPalette(colors)
    large.setPointSize(font.pointSize() + 20)
    other.setColor(role, QColor(1, 2, 3))
    QApplication.setFont(large)
    QApplication.setPalette(other)
    self.assertEqual(one.pointSize(), font.pointSize())
    self.assertEqual(seen.color(role), was)
    self.assertEqual(option.palette.color(role), was)
    self.assertEqual(QFont().pointSize(), font.pointSize() + 20)
    self.assertEqual(QPalette().color(role), QColor(1, 2, 3))

  def test_files(self) -> None:
    """The picture that lay there, though another does by now."""
    def write(side: int) -> None:
      """Writes a picture."""
      picture = QImage(side, side, QImage.Format.Format_RGB32)
      picture.fill(Qt.GlobalColor.red)
      self.assertTrue(picture.save('there.png'))

    write(3)
    image, pixmap = QImage('there.png'), QPixmap('there.png')
    icon = QIcon('there.png')
    write(5)
    self.assertEqual((image.width(), pixmap.width()), (3, 3))
    self.assertEqual([*icon.availableSizes()], [QSize(3, 3)])
    os.remove('there.png')
    self.assertEqual(QImage('there.png').width(), 0)

  def test_folders(self) -> None:
    """A folder is made, and one is read, at once."""
    held = QTemporaryDir(self.folder + '/made-XXXXXX')
    made = [each for each in os.listdir('.') if each.startswith('made-')]
    self.assertEqual(len(made), 1)
    self.assertTrue(os.path.samefile(held.path(), made[0]))
    del held
    self.assertEqual(os.listdir('.'), [])
    self.write('a/one.txt')
    walk = QDirIterator('a', QDir.Filter.Files)
    os.remove('a/one.txt')
    self.assertTrue(walk.hasNext())
    self.assertTrue(walk.next().endswith('one.txt'))

  def test_loop_kept_running(self) -> None:
    """A loop ends as the last QEventLoopLocker goes, and one that is never
    used counts."""
    loop, held = QEventLoop(), []
    held.append(QEventLoopLocker(loop))
    held.append(QEventLoopLocker(loop))
    QTimer.singleShot(0, held.pop)
    QTimer.singleShot(60, held.pop)
    begun = time.monotonic()
    self.assertEqual(loop.exec(), 0)
    self.assertGreater(time.monotonic() - begun, 0.04)
    self.assertEqual(held, [])

  def test_copies(self) -> None:
    """A copy holds what the other was as it was copied, whatever becomes of
    that before the copy is used."""
    for one, change, read, was in (
        (QPointF(1, 2), lambda x: x.setX(9), lambda x: x.x(), 1),
        (QCborValue(1), lambda x: x.swap(QCborValue(9)),
         lambda x: x.toInteger(), 1),
        (QJsonValue(1), lambda x: x.swap(QJsonValue(9)),
         lambda x: x.toInt(), 1),
        (QModelRoleData(3), lambda x: x.setData(QVariant(5)),
         lambda x: x.data().isValid(), False),
        (QStringList(['a']), lambda x: x.append('b'), lambda x: [*x], ['a']),
        (QList[QPointF]([QPointF(1, 1)]),
         lambda x: x.append(QPointF(2, 2)), len, 1),
        (QMap[int, int]({1: 1}), lambda x: x.insert(2, 2), len, 1),
        (QUrl('a:b'), lambda x: x.setPath('c'), lambda x: x.path(), 'b'),
        (QColor(1, 2, 3), lambda x: x.setRed(9), lambda x: x.red(), 1),
        (QFont('Some', 7), lambda x: x.setPointSize(9),
         lambda x: x.pointSize(), 7)):
      with self.subTest(kind=type(one).__name__):
        copy = type(one)(one)
        change(one)
        self.assertEqual(read(copy), was)
        self.assertNotEqual(read(one), was)

  def test_made_of_others(self) -> None:
    """What is made of another object, of a list or of memory reads it at
    once as well."""
    point, items = QPointF(1, 2), [QCborValue(1)]
    sized, several = QVariant(point), QCborArray(items)
    data = bytearray(b'abc')
    held = QByteArray(data)
    point.setX(9)
    items.append(QCborValue(2))
    data[0:1] = b'x'
    self.assertEqual(sized.toPointF(), QPointF(1, 2))
    self.assertEqual(several.size(), 1)
    self.assertEqual(bytes(held), b'abc')

  def test_copy_of_nothing(self) -> None:
    """An empty cell of a text, and an iterator that stands nowhere, are
    copied as in C++; only their use says what they are."""
    for kind in (QTextTableCell, QCborArray.Iterator):
      with self.subTest(kind=kind.__name__):
        copy = kind(kind())
        self.assertIsInstance(copy, kind)
    self.assertFalse(QTextTableCell(QTextTableCell()).isValid())

  def test_before_the_application(self) -> None:
    """A picture named before the application is made after it."""
    self.assertEqual(runProgram(EARLY).split(), ['3', '4', '7'])

  def test_declared_again(self) -> None:
    """QHeaderView hides the 'initStyleOption' of QFrame behind one of its
    own, which a program may write and hand on."""

    class Header(QHeaderView):
      """Notes what it is asked for, and hands it on."""

      def initStyleOption(self, option: QStyleOptionHeader) -> None:
        """Qt fills it in first."""
        super().initStyleOption(option)
        told.append(option.orientation)

    told, table = [], QTableWidget(2, 2)
    one = Header(Qt.Orientation.Horizontal)
    table.setHorizontalHeader(one)
    table.resize(200, 100)
    table.grab()
    self.assertGreater(len(told), 0)
    self.assertEqual({*told}, {Qt.Orientation.Horizontal})
    option = QStyleOptionHeader()
    option.orientation = Qt.Orientation.Vertical
    plain = QHeaderView(Qt.Orientation.Horizontal)
    plain.initStyleOption(option)
    self.assertEqual(option.orientation, Qt.Orientation.Horizontal)

  def test_handed_a_name(self) -> None:
    """A QFile reads nothing until it is opened, as in C++."""
    one = QFile('late.txt')
    self.write('late.txt', b'here')
    self.assertTrue(one.open(QIODevice.OpenModeFlag.ReadOnly))
    self.assertEqual(bytes(one.readAll()), b'here')
    one.close()
    QCoreApplication.processEvents()

  def test_made_once(self) -> None:
    """A second '__init__' makes no second C++ object: the one there is
    stays, with what it holds."""
    one = QPointF(QPointF(1., 2.))
    place = one.uglySide.getAddress()
    one.__init__(QPointF(3., 4.))
    self.assertEqual(one.uglySide.getAddress(), place)
    self.assertEqual((one.x(), one.y()), (1., 2.))

  def test_what_a_call_reads(self) -> None:
    """What the call that makes an object holds on to says whether it can
    wait. A name that is not bound yet is nothing it holds."""
    one = QPointF(1., 2.)

    def look(value: object, isBound: bool = True) -> bool:
      """Asks about a call that reads the value."""
      call = lambda: held
      if isBound:
        held = value
      found = one._readsOthers(call)
      held = value
      self.assertIs(call(), value)
      return found

    self.assertTrue(look(QPointF(3., 4.)))
    self.assertTrue(look([1]))
    self.assertFalse(look(5))
    self.assertFalse(look([1], False))

  def test_nothing_to_let_go(self) -> None:
    """An object with no shared pointer has none to let go of, and stays; a
    function no class of Qt has is none Qt needs an object of."""
    one = QPointF(1., 2.)
    self.assertFalse(one._letGoShared('gone'))
    self.assertEqual(one.x(), 1.)
    gives = ('QPointF', 'address', 'value')
    self.assertFalse(QPointF._isNeededByQt('nothingOfQt', gives))
