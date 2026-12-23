"""
TestGaps20261212Gui tests the gap items of group 'gui' covered by hand on
2026-12-12: 'QColorSpace.PrimaryPoints.fromPrimaries'; Python's way
through the rectangles of a QRegion ('__iter__', '__reversed__') and its
'in', which is Qt's 'contains'; the iterators of QTextBlock and QTextFrame
as iterators of Python, on Qt's operators '++' and '--', and the 'in' of
a QTextBlock; 'nativeEvent' of a QWindow of a program, which Qt calls;
'stationary' of a QTest.QTouchEventSequence of a program; 'relations' of
a QAccessibleInterface of a program, and of a QAccessibleWidget Python
made, which keeps Qt's own of its class; and the abstract methods and
the constructor of QWindowsMimeConverter. For the items that stay stubs
(the 'data_ptr' of seven classes, as the ledger's ruling (b) has it), it
checks they raise saying why. They run against the real target files.
Where a check stands on a ritual the target files here do not have yet
(written by hand on 2026-12-12: the target file of QtGui was made before
its ritual files, and Summon makes it again), or on Qt's platform plugin
for Windows, it is skipped, saying so.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple


def _app() -> Any:
  """Gives the application of the tests: a QApplication where none is
  made yet, which a QAccessibleWidget wants and which is a
  QGuiApplication, else the one there is."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


def _interfaceClass() -> type:
  """Gives a class of a program built on QAccessibleInterface writing its
  abstract methods and nothing more."""
  from cutienator.QtCore import QRect
  from cutienator.QtGui import QAccessible, QAccessibleInterface

  class Plain(QAccessibleInterface):
    """An interface of nothing, answering Qt's questions plainly."""

    def isValid(self) -> bool:
      """It is valid."""
      return True

    def object(self) -> Any:
      """It stands for no QObject."""
      return None

    def childAt(self, x: int, y: int) -> Any:
      """It has no child."""
      return None

    def parent(self) -> Any:
      """It has no parent."""
      return None

    def child(self, index: int) -> Any:
      """It has no child."""
      return None

    def childCount(self) -> int:
      """It has no child."""
      return 0

    def indexOfChild(self, child: Any) -> int:
      """It has no child."""
      return -1

    def text(self, t: Any) -> str:
      """Its text."""
      return 'plain'

    def setText(self, t: Any, text: str) -> None:
      """It takes no text."""

    def rect(self) -> QRect:
      """It has no place."""
      return QRect()

    def role(self) -> Any:
      """It is a client."""
      return QAccessible.Role.Client

    def state(self) -> Any:
      """It has the state of nothing."""
      return QAccessible.State()

  return Plain


class _Stand:
  """Stands for the object of a program whose function a hand-written
  turn calls, giving what it is made with: the checks of what such a
  function gives are Python's alone, done before C++ sees any of it."""

  def __init__(self, given: Any) -> None:
    self.given = given

  def _askVirtual(self, name: str, *args: Any) -> Any:
    """Calls the function of a name, as 'CuteMixin' does."""
    return getattr(self, name)(*args)

  def relations(self, match: Any) -> Any:
    """Gives what it was made with."""
    return self.given

  def formatsForMime(self, mimeType: str, mimeData: Any) -> Any:
    """Gives what it was made with."""
    return self.given


class TestGaps20261212Gui(BaseTest):
  """The gap items of group 'gui'."""

  #  Each QWindowsMimeConverter a test makes on Qt's plugin for Windows,
  #  kept for the whole run: Qt keeps calling a converter until the
  #  program ends, and one whose object Python let go of would raise in
  #  a later test using the clipboard or drag and drop.
  keptConverters = []  # type: List[Any]

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QWindow and a QTextDocument want."""
    cls.app = _app()

  def _needGui(self) -> None:
    """Skips a test needing a QGuiApplication where an earlier module of
    the run made a QCoreApplication."""
    from cutienator.QtGui import QGuiApplication
    if not isinstance(self.app, QGuiApplication):
      self.skipTest('the application of this run is no QGuiApplication')

  def _needs(self, *names: str) -> None:
    """Skips the test where the target file of QtGui here does not offer
    one of the rituals named."""
    from cutienator.occult import Rituals
    missing = Rituals.getMissing('QtGui')
    for name in names:
      if name in missing:
        self.skipTest('needs the target files of the next four horsemen '
                      'run: %s' % name)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QColorSpace.PrimaryPoints.fromPrimaries
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_primary_points_from_primaries(self) -> None:
    """The points of each set of primaries Qt knows by name, a new
    PrimaryPoints Python owns; sRGB has Qt's red at (0.64, 0.33)."""
    from cutienator.QtGui import QColorSpace
    points = QColorSpace.PrimaryPoints.fromPrimaries(
        QColorSpace.Primaries.SRgb)
    self.assertIsInstance(points, QColorSpace.PrimaryPoints)
    self.assertTrue(points.isValid())
    self.assertAlmostEqual(points.redPoint.x(), 0.64)
    self.assertAlmostEqual(points.redPoint.y(), 0.33)
    self.assertAlmostEqual(points.bluePoint.y(), 0.06)
    for primaries in list(QColorSpace.Primaries)[1:]:
      self.assertTrue(
          QColorSpace.PrimaryPoints.fromPrimaries(primaries).isValid())
    photo = QColorSpace.PrimaryPoints.fromPrimaries(
        QColorSpace.Primaries.ProPhotoRgb)
    self.assertAlmostEqual(photo.greenPoint.y(), 0.8404)

  def test_primary_points_from_primaries_refused(self) -> None:
    """Anything but a member of QColorSpace.Primaries is refused with
    TypeException, and 'Custom', which names no points, with
    ValueError, before C++."""
    from cutienator.QtGui import QColorSpace
    for bad in (1, None, 'SRgb', QColorSpace.TransferFunction.SRgb):
      with self.assertRaises(TypeException):
        QColorSpace.PrimaryPoints.fromPrimaries(bad)
    with self.assertRaises(ValueError):
      QColorSpace.PrimaryPoints.fromPrimaries(
          QColorSpace.Primaries.Custom)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRegion: reversed(region) for rbegin, rend, crbegin, crend
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_region_iteration(self) -> None:
    """A region gives its rectangles as 'rects' does, from the first
    and, by reversed(), from the last; copies made at the call."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QRegion
    region = QRegion(QRect(0, 0, 10, 10)) + QRect(20, 20, 5, 5)
    region += QRect(40, 0, 3, 3)

    def shapes(rects: Any) -> List[Tuple[int, int, int, int]]:
      """The places and sizes of rectangles."""
      return [(r.x(), r.y(), r.width(), r.height()) for r in rects]
    forwards = shapes(region)
    self.assertEqual(forwards, shapes(region.rects()))
    self.assertEqual(len(forwards), region.rectCount())
    self.assertEqual(shapes(reversed(region)), forwards[::-1])
    self.assertEqual(list(QRegion()), [])
    self.assertEqual(list(reversed(QRegion())), [])
    #  Copied at the call: a change of the region after it changes none.
    going = iter(region)
    region += QRect(100, 100, 1, 1)
    self.assertEqual(shapes(going), forwards)
    for name in ('rbegin', 'rend', 'crbegin', 'crend'):
      with self.assertRaises(NotImplementedError) as caught:
        getattr(region, name)()
      self.assertIn('reversed(x)', str(caught.exception))

  def test_region_in(self) -> None:
    """'in' of a region is Qt's 'contains': a point inside, a rectangle
    overlapping; anything else is refused, never a quiet False."""
    from cutienator.QtCore import QPoint, QRect
    from cutienator.QtGui import QRegion
    region = QRegion(QRect(0, 0, 10, 10)) + QRect(20, 20, 5, 5)
    for point in (QPoint(1, 1), QPoint(22, 22), QPoint(15, 15),
                  QPoint(-1, 0)):
      self.assertIs(point in region, region.contains(point))
    self.assertIn(QPoint(1, 1), region)
    self.assertNotIn(QPoint(15, 15), region)
    #  Overlapping is enough, as in Qt; no rectangle of the region is it.
    self.assertIn(QRect(5, 5, 20, 20), region)
    self.assertNotIn(QRect(11, 0, 5, 5), region)
    for rect in region:
      self.assertIn(rect, region)
    for bad in ('a', 5, None, (1, 1)):
      with self.assertRaises(TypeError):
        _ = bad in region

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QTextBlock.iterator and QTextFrame.iterator: '++' and '--'
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _document(self) -> Any:
    """A document of three fragments in its first block, a second block,
    a frame holding a block, and a block after it."""
    from cutienator.QtGui import QTextCharFormat, QTextCursor
    from cutienator.QtGui import QTextDocument, QTextFrameFormat
    document = QTextDocument()
    cursor = QTextCursor(document)
    bold = QTextCharFormat()
    bold.setFontWeight(700)
    cursor.insertText('ab', QTextCharFormat())
    cursor.insertText('CD', bold)
    cursor.insertText('ef', QTextCharFormat())
    cursor.insertBlock()
    cursor.insertText('second')
    cursor.insertFrame(QTextFrameFormat())
    cursor.insertText('in frame')
    cursor.movePosition(QTextCursor.MoveOperation.End)
    cursor.insertText('after')
    return document

  def test_text_block_iteration(self) -> None:
    """A block gives its fragments in their order, and by reversed() from
    the last; 'next(it)' reads and steps by Qt's 'operator++()' and stops
    at the end, where it does not step."""
    self._needGui()
    from cutienator.QtGui import QTextBlock, QTextFragment
    document = self._document()
    block = document.firstBlock()
    texts = [fragment.text() for fragment in block]
    self.assertEqual(texts, ['ab', 'CD', 'ef'])
    self.assertEqual(
        [fragment.text() for fragment in reversed(block)],
        ['ef', 'CD', 'ab'])
    going = block.begin()
    self.assertIs(iter(going), going)
    first = next(going)
    self.assertIsInstance(first, QTextFragment)
    self.assertEqual(first.text(), 'ab')
    self.assertEqual([fragment.text() for fragment in going], ['CD', 'ef'])
    self.assertTrue(going.atEnd())
    self.assertTrue(going == block.end())
    with self.assertRaises(StopIteration):
      next(going)
    self.assertTrue(going == block.end())
    self.assertEqual(list(QTextBlock()), [])
    self.assertEqual(list(reversed(QTextBlock())), [])
    self.assertEqual(list(QTextBlock.iterator()), [])

  def test_text_block_in(self) -> None:
    """'in' of a block is Qt's 'contains', a place in the document; a
    fragment, or anything else but an 'int', is refused."""
    self._needGui()
    document = self._document()
    first = document.firstBlock()
    second = first.next()
    for position in range(0, 16):
      self.assertIs(position in first, first.contains(position))
    self.assertIn(0, first)
    self.assertIn(6, first)
    self.assertNotIn(7, first)
    self.assertIn(7, second)
    fragment = next(iter(first))
    for bad in (fragment, 'ab', None, 1.5):
      with self.assertRaises(TypeError):
        _ = bad in first

  def test_text_frame_iteration(self) -> None:
    """A frame gives its blocks and the frames inside it, each child
    frame as a whole, in their order, and by reversed() from the last."""
    self._needGui()
    from cutienator.QtGui import QTextBlock, QTextFrame
    document = self._document()
    root = document.rootFrame()

    def named(children: Any) -> List[Any]:
      """The text of each block, and 'frame' for each frame."""
      return [child.text() if isinstance(child, QTextBlock) else (
          'frame' if isinstance(child, QTextFrame) else child)
              for child in children]
    forwards = named(root)
    self.assertEqual(forwards, ['abCDef', 'second', 'frame', 'after'])
    self.assertEqual(named(reversed(root)), forwards[::-1])
    inner = [child for child in root if isinstance(child, QTextFrame)][0]
    self.assertEqual(named(inner), ['in frame'])
    self.assertEqual(named(reversed(inner)), ['in frame'])
    going = root.begin()
    self.assertIs(iter(going), going)
    self.assertEqual(next(going).text(), 'abCDef')
    self.assertEqual(len(list(going)), 3)
    with self.assertRaises(StopIteration):
      next(going)
    self.assertEqual(list(QTextFrame.iterator()), [])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QWindow.nativeEvent of a program
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_window_native_event(self) -> None:
    """A window of a program writing 'nativeEvent' is made, and Qt's
    virtual call reaches it with the event type, the address of the
    message, and takes back its result; a plain window runs Qt's own."""
    self._needGui()
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QWindow

    class Native(QWindow):
      """A window that reads the native events Qt hands it."""

      def __init__(self) -> None:
        super().__init__()
        self.seen = []  # type: List[Tuple[Any, ...]]

      def nativeEvent(self, eventType: Any,
                      message: Any) -> Tuple[bool, int]:
        """Stops an event whose first byte is 7, giving Qt the result
        4660 and that byte."""
        self.seen.append((bytes(eventType), message))
        if message is None:
          return False, 0
        first = ctypes.c_uint8.from_address(message).value
        return first == 7, 4660 + first

    window = Native()
    kind = QByteArray(b'xcb_generic_event_t')
    event = (ctypes.c_uint8 * 4)(7, 1, 2, 3)
    result = ctypes.c_longlong(0)
    #  Qt's own call of the virtual function, as its platform plugin makes
    #  it, through the ritual of the cute function.
    stopped = window.uglySide.call(
        'ritual_ZN7QWindow11nativeEventERK10QByteArrayPvPx',
        window._valueOf(kind), ctypes.addressof(event),
        ctypes.addressof(result))
    self.assertTrue(stopped)
    self.assertEqual(result.value, 4667)
    self.assertEqual(
        window.seen, [(b'xcb_generic_event_t', ctypes.addressof(event))])
    #  Qt's own, through the cute function of the class of Qt.
    self.assertEqual(QWindow.nativeEvent(window, kind, None), (False, 0))
    self.assertEqual(QWindow().nativeEvent(kind, None), (False, 0))
    self.assertEqual(len(window.seen), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QBrush.data_ptr and the stubs of data_ptr
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_data_ptr_stubs(self) -> None:
    """The data_ptr of seven classes stays a stub, as the ledger's ruling
    (b) has it, whose message names the header of the data it would
    give, of Qt's private class, or for QBrush Qt's public QBrushData,
    and the road. That of QPixmap names 'handle', which gives what the
    pointer points at since 2026-12-15."""
    from cutienator.QtGui import QBrush, QIcon, QImage, QKeySequence
    from cutienator.QtGui import QPen, QPicture, QPixmap
    expected = (
        (QBrush, 'qbrush.h'), (QIcon, 'qicon_p.h'),
        (QImage, 'qimage_p.h'), (QKeySequence, 'qkeysequence_p.h'),
        (QPen, 'qpen_p.h'), (QPicture, 'qpicture_p.h'),
    )
    with self.assertRaises(NotImplementedError) as caught:
      QPixmap.data_ptr()
    self.assertIn("'QPixmap.data_ptr' has no cute function",
                  str(caught.exception))
    self.assertIn("'handle()'", str(caught.exception))
    for cls, header in expected:
      with self.assertRaises(NotImplementedError) as caught:
        cls.data_ptr()
      said = str(caught.exception)
      self.assertIn("'%s.data_ptr' has no cute function" % cls.__name__,
                    said)
      self.assertIn(header, said)
      self.assertIn('ruling (b)', said)
      self.assertIn('The road', said)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QTest.QTouchEventSequence.stationary of a program
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_touch_sequence_stationary(self) -> None:
    """A sequence of a program writing 'stationary' is made, Qt's virtual
    call reaches it, Qt's own runs through 'super()', and Qt is handed
    back the sequence itself."""
    self._needGui()
    from cutienator.QtGui import QEventPoint, QTest, QWindow
    window = QWindow()
    #  On a sequence whose class writes none, Qt's own by Qt's virtual
    #  call, which needs no ritual of 2026-12-12.
    plain = QTest.QTouchEventSequence(window, None, False)
    self.assertIs(plain.stationary(5), plain)
    self.assertEqual(plain.point(5).state(), QEventPoint.State.Stationary)
    self._needs('ritual_cute_touch_sequence_stationary_own')

    class Counting(QTest.QTouchEventSequence):
      """Notes each touch made stationary, and has Qt's own do it."""

      def stationary(self, touchId: int) -> Any:
        """Notes the touch and runs Qt's own."""
        self.seen.append(touchId)
        return super().stationary(touchId)

    sequence = Counting(window, None, False)
    sequence.seen = []
    address = sequence.uglySide.call(
        'ritual_ZN5QTest19QTouchEventSequence10stationaryEi', 3)
    self.assertEqual(address, sequence.uglySide.getAddress())
    self.assertEqual(sequence.seen, [3])
    self.assertEqual(
        sequence.point(3).state(), QEventPoint.State.Stationary)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QAccessibleInterface.relations of a program
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_accessible_relations_override(self) -> None:
    """An interface of a program writing 'relations' is made, and Qt's
    virtual call reaches it, handed the relations asked for, and takes
    back the pairs it gave as Qt's QList of std::pair."""
    self._needGui()
    from cutienator.occult import Rituals
    from cutienator.QtGui import QAccessible
    plain = _interfaceClass()
    other = plain()
    #  On an interface whose class writes none, Qt's own by Qt's virtual
    #  call, which needs no ritual of 2026-12-12: no pairs.
    self.assertEqual(other.relations(), [])
    self._needs(
        'ritual_cute_accessible_relations_make',
        'ritual_cute_accessible_relations_add',
        'ritual_cute_accessible_relations_own')

    class Labelled(plain):
      """An interface labelled by another."""

      def relations(self, match: Any = QAccessible.AllRelations) -> Any:
        """Gives the one pair, noting what Qt asked for."""
        self.asked.append(match)
        return [(other, QAccessible.RelationFlag.Labelled)]

    labelled = Labelled()
    labelled.asked = []
    listed = Rituals.callFrom(
        'QtGui',
        'ritual_ZNK20QAccessibleInterface9relationsE6QFlagsIN11QAccessible1'
        '2RelationFlagEE',
        labelled._addressAs('QAccessibleInterface'), -1)
    try:
      count = Rituals.callFrom(
          'QtGui', 'ritual_cute_accessible_relations_size', listed)
      relation = ctypes.c_uint(0)
      found = Rituals.callFrom(
          'QtGui', 'ritual_cute_accessible_relation_at', listed, 0,
          ctypes.addressof(relation))
    finally:
      Rituals.callFrom(
          'QtGui',
          'ritual_drop_QAccessibleInterface__QList_std_pair_QAccessibleInt'
          'erface_QAccessible_Relation',
          listed)
    self.assertEqual(count, 1)
    self.assertEqual(found, other._addressAs('QAccessibleInterface'))
    self.assertEqual(relation.value, 2)
    self.assertEqual(labelled.asked, [QAccessible.AllRelations])

  def test_accessible_widget_relations(self) -> None:
    """A QAccessibleWidget Python made gives the relations of Qt's
    QAccessibleWidget, as Qt's virtual call reaches them: the line edit a
    label is the buddy of is labelled by that label."""
    from cutienator.QtWidgets import QApplication
    if not isinstance(self.app, QApplication):
      self.skipTest('the application of this run is no QApplication')
    from cutienator.QtGui import QAccessible
    from cutienator.QtWidgets import QAccessibleWidget, QLabel, QLineEdit
    from cutienator.QtWidgets import QWidget
    window = QWidget()
    label = QLabel('Name', window)
    edit = QLineEdit(window)
    label.setBuddy(edit)
    made = QAccessibleWidget(edit)
    self.assertTrue(made.uglySide.isOurs())
    found = made.relations()
    self.assertEqual(len(found), 1)
    other, relation = found[0]
    #  The label's own interface, the one Qt keeps for it.
    own = QAccessible.queryAccessibleInterface(label)
    self.assertEqual(other._addressAs('QAccessibleInterface'),
                     own._addressAs('QAccessibleInterface'))
    self.assertEqual(relation.value, QAccessible.RelationFlag.Label.value)
    labelled = made.relations(QAccessible.RelationFlag.Labelled)
    self.assertEqual(labelled, [])

  def test_accessible_relations_refused(self) -> None:
    """What a 'relations' of a program gives that is no iterable of pairs
    of an interface and a relation is refused before C++."""
    from cutienator.QtGui import QAccessible, QAccessibleInterface
    other = _interfaceClass()()
    label = QAccessible.RelationFlag.Label
    for bad in (5, None, [(other,)], ['ab'], [(None, label)],
                [(other, 1)], [(other, QAccessible.Role.Client)],
                [(other, label, label)], [b'xy']):
      with self.assertRaises(TypeException):
        QAccessibleInterface._handRelationsToQt(
            _Stand(bad), QAccessible.AllRelations)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QWindowsMimeConverter
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _converterClass(self) -> type:
    """A converter of a program writing all six abstract methods."""
    from cutienator.QtGui import QWindowsMimeConverter

    class Plain(QWindowsMimeConverter):
      """Converts nothing."""

      def canConvertFromMime(self, formatetc: bytes, mimeData: Any) -> bool:
        """Takes no format."""
        return False

      def convertFromMime(self, formatetc: bytes, mimeData: Any,
                          pmedium: Any) -> bool:
        """Converts nothing."""
        return False

      def formatsForMime(self, mimeType: str, mimeData: Any) -> List[bytes]:
        """Gives no format."""
        return []

      def canConvertToMime(self, mimeType: str, pDataObj: Any) -> bool:
        """Takes no type."""
        return False

      def convertToMime(self, mimeType: str, pDataObj: Any,
                        preferredType: Any) -> Any:
        """Converts nothing."""
        return None

      def mimeForFormat(self, formatetc: bytes) -> str:
        """Names no type."""
        return ''

    return Plain

  def test_windows_mime_converter_abstract(self) -> None:
    """The class itself, and a class leaving one of its six abstract
    methods unwritten, are refused by worktoy."""
    from worktoy.waitaminute.meta import MissingImplementation
    from cutienator.QtGui import QWindowsMimeConverter

    class Half(QWindowsMimeConverter):
      """Writes one of the six."""

      def canConvertFromMime(self, formatetc: bytes, mimeData: Any) -> bool:
        """Takes no format."""
        return False

    with self.assertRaises(MissingImplementation):
      QWindowsMimeConverter()
    with self.assertRaises(MissingImplementation):
      Half()

  def test_windows_mime_converter_platform(self) -> None:
    """A converter is refused before C++ where the application runs on
    another platform plugin than Qt's plugin for Windows; on it, it is
    made at once."""
    self._needGui()
    from cutienator.QtGui import QGuiApplication
    plain = self._converterClass()
    if QGuiApplication.platformName() not in ('windows', 'direct2d'):
      with self.assertRaises(RuntimeError) as caught:
        plain()
      self.assertIn(QGuiApplication.platformName(), str(caught.exception))
      return
    self._needs('ritual_ZN21QWindowsMimeConverterC1Ev')
    converter = plain()
    type(self).keptConverters.append(converter)
    self.assertTrue(converter.uglySide.isOurs())

  def test_windows_mime_formats_refused(self) -> None:
    """What a 'formatsForMime' of a program gives that is no iterable of
    bytes is refused before C++, and bytes of another size than
    Windows' FORMATETC where Windows' size is known."""
    from cutienator.QtGui import QWindowsMimeConverter
    for bad in (5, None, [1], ['abc'], [b'x', 7]):
      with self.assertRaises(TypeException):
        QWindowsMimeConverter._handFormatsToQt(_Stand(bad), 'x', None)
    self._needs('ritual_cute_windows_mime_formatetc_size')
    with self.assertRaises(ValueError):
      QWindowsMimeConverter._handFormatsToQt(_Stand([b'x']), 'x', None)
