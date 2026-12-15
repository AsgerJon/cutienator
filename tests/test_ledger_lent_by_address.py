"""
TestLedgerLentByAddress tests that an object Qt only borrows stays Python's
own where it is handed to Qt by its address, and goes when the program lets
go of it (the ledger's P106, written by hand on 2026-12-15): a QPainter, a
QStyleOption, the QByteArray of a stream, an image read into. And that the
few objects whose address Qt keeps live for as long as Qt uses them. And two
faults found with it: a painter that outlives 'paintEvent' or its widget
ended the program (P107), and a call that converts what it is handed, or the
first use of a class, kept every object of the function that made the call
until Python's collector ran (P108). They run against the real target files,
on Qt's platform 'offscreen'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import weakref
from typing import TYPE_CHECKING

from worktoy.keenum import Kee
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import CuteFlags, CuteMixin, CuteNum, MetaCute
from cutienator.cute import ReadSpace
from cutienator.QtCore import QBuffer, QByteArray, QCborStreamWriter
from cutienator.QtCore import QCborValue, QCoreApplication, QDataStream
from cutienator.QtCore import QDebug, QEvent, QIODeviceBase, QJsonDocument
from cutienator.QtCore import QJsonParseError, QObject, QPoint, QRect
from cutienator.QtCore import QRegularExpression, QRegularExpressionMatch
from cutienator.QtCore import QSize, QString, QTextStream, QVariant
from cutienator.QtCore import QXmlStreamWriter, Qt
from cutienator.QtGui import QColor, QFont, QFontMetrics, QIcon, QImage
from cutienator.QtGui import QImageReader, QPainter, QPainterStateGuard
from cutienator.QtGui import QPdfWriter, QPixmap, QTransform
from cutienator.QtWidgets import QApplication, QListWidget, QListWidgetItem
from cutienator.QtWidgets import QPushButton, QStyle, QStyleOptionButton
from cutienator.QtWidgets import QStylePainter, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Optional

_MODE = QIODeviceBase.OpenModeFlag
_ADDING = _MODE.WriteOnly | _MODE.Append


def _stir() -> List[Any]:
  """Has Python and C++ use the memory that is free once more."""
  gc.collect()
  return [QByteArray(b'x' * size) for size in range(8, 800, 8)]


def _remove(thing: QObject) -> None:
  """Has Qt remove a QObject now."""
  thing.deleteLater()
  QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


def _image() -> QImage:
  """A small picture to paint on."""
  image = QImage(20, 10, QImage.Format.Format_ARGB32)
  image.fill(QColor('white'))
  return image


class _Shares(QWidget):
  """Gives Qt a painter of its own for what is painted on it."""

  def __init__(self) -> None:
    """Keeps the picture painted on in its place."""
    super().__init__()
    self.picture = _image()
    self.given = []  # type: List[Any]

  def sharedPainter(self) -> Optional[QPainter]:
    """One painter, the first time Qt asks."""
    if self.given:
      return None
    painter = QPainter(self.picture)
    self.given.append(painter.uglySide)
    return painter


class _Forgets(QWidget):
  """Paints an icon with a painter nothing ends."""

  def paintEvent(self, event: QEvent) -> None:
    """The painter goes as the function returns."""
    picture = QPixmap(8, 8)
    picture.fill(Qt.GlobalColor.red)
    painter = QPainter(self)
    QIcon(picture).paint(painter, QRect(0, 0, 8, 8))
    self.seen = weakref.ref(painter)


class _Keeps(QWidget):
  """Paints, ends nothing, and keeps its painters."""

  def __init__(self, raises: bool = False) -> None:
    """None is kept yet."""
    super().__init__()
    self.kept = []  # type: List[Any]
    self.inner = None  # type: Optional[QWidget]
    self.raises = raises

  def paintEvent(self, event: QEvent) -> None:
    """Each painter outlives the call."""
    self.kept.append(QPainter(self))
    self.kept[-1].fillRect(QRect(0, 0, 8, 8), QColor('blue'))
    if self.inner is not None:
      self.inner.grab()
      self.kept[-1].fillRect(QRect(0, 0, 4, 8), QColor('red'))
    if self.raises:
      raise ValueError('in the middle')


class _Styled(QWidget):
  """Paints a button with the painter made for that."""

  def paintEvent(self, event: QEvent) -> None:
    """Once on itself, once on a picture in its own style."""
    button = QStyle.ControlElement.CE_PushButton
    painter = QStylePainter(self)
    painter.drawControl(button, QStyleOptionButton())
    other = QStylePainter(_image(), self)
    other.drawControl(button, QStyleOptionButton())
    other.end()
    self.kept = painter


class _KeepsList(QListWidget):
  """A list paints on its viewport."""

  def paintEvent(self, event: QEvent) -> None:
    """The painter outlives the call."""
    self.kept = QPainter(self.viewport())
    self.kept.fillRect(QRect(0, 0, 8, 8), QColor('blue'))


class _Mark:
  """An object a function has."""


class TestLedgerLentByAddress(BaseTest):
  """
  TestLedgerLentByAddress tests that an object Qt only borrows stays
  Python's own, and that one whose address Qt keeps lives long enough.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application the widgets need."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])

  def _assertOwn(self, *things: Any) -> None:
    """Each is Python's own still, and nothing but the caller holds it."""
    for thing in things:
      self.assertIs(thing.uglySide.isOwned(), True, type(thing).__name__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Borrowed for the call  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_classes_qt_borrows(self) -> None:
    """A class named in the table, and one built on it; not an item, nor
    a class of the same short name in another namespace."""
    self.assertIs(QPainter._isLentClass(), True)
    self.assertIs(QStylePainter._isLentClass(), True)
    self.assertIs(QStyleOptionButton._isLentClass(), True)
    self.assertIs(QTransform._isLentClass(), True)
    self.assertIs(QListWidgetItem._isLentClass(), False)
    self.assertIs(QObject._isLentClass(), False)
    self.assertIs(CuteMixin._isLentClass(), False)
    #  Looked up once.
    self.assertIs(QStylePainter.__dict__['__lent_by_address__'], True)
    self.assertIs(QPainter._isLentClass(), True)

  def test_a_painter_and_a_style_option(self) -> None:
    """Handed to an icon and to a style, both stay Python's own, and go
    with the last name of them."""
    image, picture = _image(), QPixmap(8, 8)
    picture.fill(Qt.GlobalColor.red)
    painter, option = QPainter(image), QStyleOptionButton()
    QIcon(picture).paint(painter, QRect(0, 0, 8, 8))
    QApplication.style().drawControl(
        QStyle.ControlElement.CE_PushButton, option, painter, None)
    painter.end()
    self._assertOwn(painter, option)
    self.assertEqual(image.pixelColor(4, 4).name(), '#ff0000')
    seen = [weakref.ref(painter), weakref.ref(option)]
    del painter, option
    gc.collect()
    self.assertEqual([each() for each in seen], [None, None])

  def test_a_painter_nothing_ends(self) -> None:
    """It goes as 'paintEvent' returns, which ends it."""
    widget = _Forgets()
    widget.resize(8, 8)
    image = widget.grab().toImage()
    self.assertEqual(image.pixelColor(4, 4).name(), '#ff0000')
    self.assertIsNone(widget.seen())
    _remove(widget)

  def test_what_qt_writes_its_answer_into(self) -> None:
    """The object a program hands Qt to be filled stays its own."""
    error = QJsonParseError()
    QJsonDocument.fromJson(b'{]', error)
    self.assertNotEqual(error.offset, -1)
    match = QRegularExpressionMatch()
    place = QString('hello').indexOf(QRegularExpression('l+'), 0, match)
    self.assertEqual((place, match.captured(0)), (2, 'll'))
    box = QRect()
    painter = QPainter(_image())
    painter.drawText(QRect(0, 0, 20, 10), 0, 'a', box)
    painter.end()
    self.assertGreater(box.width(), 0)
    self._assertOwn(error, match, box, painter)

  def test_an_image_read_into(self) -> None:
    """'QImageReader.read(image)' fills it, and it goes with its name."""
    data = QByteArray()
    target = QBuffer(data)
    target.open(_MODE.WriteOnly)
    self.assertTrue(_image().save(target, 'BMP'))
    target.close()
    source = QBuffer(data)
    source.open(_MODE.ReadOnly)
    image = QImage()
    self.assertTrue(QImageReader(source).read(image))
    self.assertEqual((image.width(), image.height()), (20, 10))
    self._assertOwn(image, data)
    _remove(source)
    _remove(target)

  def test_a_stream_handed_on(self) -> None:
    """A stream of Python stays its own when a value is written to it."""
    data = QByteArray()
    stream = QDataStream(data, _MODE.WriteOnly)
    QVariant(7).save(stream)
    cbor = QCborStreamWriter(data)
    QCborValue(7).toCbor(cbor)
    self._assertOwn(stream, cbor, data)

  def test_an_object_qt_takes_over(self) -> None:
    """An item is Qt's where it is handed over, as before; and so is one
    of the classes Qt borrows where Qt goes on using it."""
    item = QListWidgetItem('a')
    self.assertIsNotNone(CuteMixin._addressOf(item))
    self.assertIs(item.uglySide.isOwned(), False)
    size = QSize(3, 4)
    address = size.uglySide.getAddress()
    self.assertEqual(CuteMixin._addressOf(size), address)
    self._assertOwn(size)
    self.assertEqual(CuteMixin._giveAddress(size), address)
    self.assertIs(size.uglySide.isOwned(), False)
    self.assertIsNone(CuteMixin._giveAddress(None))
    #  Named as another class it is built on, as a device to paint on,
    #  an image is disowned: who keeps a device is not known there.
    image = _image()
    self.assertEqual(
        CuteMixin._giveAddress(_image(), 'QPaintDevice') is None, False)
    CuteMixin._addressOf(image, 'QPaintDevice')
    self.assertIs(image.uglySide.isOwned(), False)

  def test_a_painter_a_program_gives_qt(self) -> None:
    """The painter 'sharedPainter' gives is Qt's from then on."""
    widget = _Shares()
    widget.resize(8, 8)
    painter = QPainter(widget)
    _stir()
    painter.fillRect(QRect(0, 0, 8, 8), QColor('blue'))
    self.assertIs(painter.isActive(), True)
    painter.end()
    self.assertIs(widget.given[0].isOwned(), False)
    self.assertEqual(widget.picture.pixelColor(4, 4).name(), '#0000ff')
    _remove(widget)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Kept by Qt # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_a_stream_is_made_on(self) -> None:
    """The stream holds it, and it goes after the stream."""
    for made in (
        lambda data: QDataStream(data, _ADDING),
        lambda data: QTextStream(data, _ADDING),
        QXmlStreamWriter, QCborStreamWriter, QDebug):
      data = QByteArray(b'a')
      stream, seen = made(data), weakref.ref(data)
      del data
      _stir()
      self.assertIsNotNone(seen())
      self._assertOwn(stream, seen())
      del stream
      gc.collect()
      self.assertIsNone(seen())

  def test_the_text_of_a_stream(self) -> None:
    """'setString' holds the text, also what the stream still writes as
    it goes."""
    text = QString('a')
    stream = QTextStream()
    stream.setString(QString('gone'), _ADDING)
    _stir()
    stream << 'b' * 9000
    self.assertEqual(len(str(stream.string())), 9004)
    stream.setString(text, _ADDING)
    stream << 'bc'
    del stream
    gc.collect()
    self.assertEqual(str(text), 'abc')
    self._assertOwn(text)
    QTextStream().setString(None)

  def test_the_bytes_of_a_buffer(self) -> None:
    """A QBuffer holds its bytes until it is handed others; one that is
    open takes no others."""
    first, second, third = [QByteArray(b'x' * n) for n in (5, 6, 7)]
    seen = [weakref.ref(each) for each in (first, second, third)]
    buffer = QBuffer(first)
    del first
    _stir()
    self.assertEqual(buffer.size(), 5)
    buffer.setBuffer(second)
    del second
    _stir()
    self.assertIsNone(seen[0]())
    self.assertEqual(buffer.size(), 6)
    buffer.open(_MODE.ReadOnly)
    buffer.setBuffer(third)
    _stir()
    self.assertEqual(buffer.size(), 6)
    self.assertIsNotNone(seen[1]())
    buffer.close()
    buffer.setBuffer(None)
    del third
    _stir()
    self.assertEqual([each() for each in seen], [None, None, None])
    self.assertEqual(buffer.size(), 0)
    _remove(buffer)

  def test_a_buffer_qt_made(self) -> None:
    """The QBuffer inside a stream is Qt's own: its cute object stays
    until Qt removes it, and the bytes with it."""
    stream = QDataStream(QByteArray(), _MODE.WriteOnly)
    stream.device().close()
    data = QByteArray(b'x' * 500)
    stream.device().setBuffer(data)
    seen = weakref.ref(data)
    del data
    _stir()
    self.assertIsNotNone(seen())
    self.assertEqual(stream.device().size(), 500)

  def test_a_guard_and_its_painter(self) -> None:
    """The guard holds the painter, and takes back each 'save' as it
    goes. None is refused: it ended the program."""
    painter = QPainter(_image())
    painter.setPen(QColor('red'))
    guard = QPainterStateGuard(painter)
    painter.setPen(QColor('blue'))
    self._assertOwn(painter, guard)
    del guard
    gc.collect()
    self.assertEqual(painter.pen().color().name(), '#ff0000')
    guard = QPainterStateGuard(painter, QPainterStateGuard.InitialState.Save)
    seen = weakref.ref(painter)
    del painter
    _stir()
    self.assertIs(seen().isActive(), True)
    del guard
    gc.collect()
    self.assertIsNone(seen())
    with self.assertRaises(DispatchException):
      QPainterStateGuard(None)

  def test_guards_that_swap(self) -> None:
    """Each holds both painters from then on, once each."""
    one, other = [QPainterStateGuard(QPainter(_image())) for _ in 'ab']
    for _ in range(3):
      one.swap(other)
    self.assertEqual(len(one._readObjects()), 2)
    self.assertEqual(len(other._readObjects()), 2)
    self._assertOwn(one, other)
    del one
    _stir()
    other.save()
    other.restore()
    other.swap(other)
    self.assertEqual(len(other._readObjects()), 2)

  def test_a_debug_and_its_copy(self) -> None:
    """A copy writes into the same text, and holds it; so do two that
    swap."""
    text = QString()
    debug = QDebug(text)
    copy = QDebug(debug)
    self.assertIs(copy._readObjects()[0], text)
    copy << 'a'
    del debug, copy
    gc.collect()
    self.assertIn('a', str(text))
    one, other = QDebug(QString()), QDebug(text)
    one.swap(other)
    self._assertOwn(one, other)
    del other
    _stir()
    one << 'b'
    del one
    gc.collect()
    self.assertIn('b', str(text))

  def test_kept_by_an_object_nobody_watches(self) -> None:
    """Where nobody tells when the C++ object goes, as for a stream Qt
    lent or took, what it keeps is never removed by Python."""
    stream, text = QTextStream(), QString('a')
    stream.uglySide.disown()
    self.assertEqual(
        stream._keptAddressOf(text), text.uglySide.getAddress())
    self.assertIs(text.uglySide.isOwned(), False)
    self.assertIsNone(stream._keptAddressOf(None))

  def test_bytes_a_point_is_not(self) -> None:
    """A QPoint handed to be filled stays Python's own, without one Qt
    is handed nothing."""
    widget, place = QWidget(), QPoint(1, 2)
    widget.redirected(place)
    self._assertOwn(place)
    _remove(widget)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What reads an object that is gone  # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_painter_that_outlives_paint_event(self) -> None:
    """It is ended as 'paintEvent' returns, or raises: painting on with
    it paints nothing, where it ended the program after 'grab'."""
    widget = _Keeps()
    widget.resize(8, 8)
    image = widget.grab().toImage()
    self.assertEqual(image.pixelColor(4, 4).name(), '#0000ff')
    raising = _Keeps(raises=True)
    with self.assertRaises(ValueError):
      raising.grab()
    for each in (widget, raising):
      self.assertEqual(len(each.kept), 1)
      self.assertIs(each.kept[0].isActive(), False)
      each.kept[0].drawRect(QRect(0, 0, 2, 2))
      del each.kept[:]
      _stir()
      _remove(each)

  def test_a_painter_on_a_viewport(self) -> None:
    """The painter of a list paints on another widget, and is ended all
    the same."""
    widget = _KeepsList()
    widget.resize(60, 60)
    widget.grab()
    self.assertIs(widget.kept.isActive(), False)
    _remove(widget)

  def test_a_style_painter_on_a_widget(self) -> None:
    """It only borrows the widget, which goes with its last name: it
    stayed for good."""
    widget = _Styled()
    widget.resize(20, 20)
    widget.grab()
    self.assertIs(widget.kept.isActive(), False)
    self.assertIs(widget.uglySide.isKept(), False)
    seen = weakref.ref(widget)
    del widget
    gc.collect()
    self.assertIsNone(seen())

  def test_a_widget_painted_while_another_is(self) -> None:
    """The inner 'paintEvent' ends its own painter, and the outer one
    paints on."""
    widget, widget.inner = _Keeps(), _Keeps()
    for each in (widget, widget.inner):
      each.resize(8, 8)
    image = widget.grab().toImage()
    self.assertEqual(image.pixelColor(2, 4).name(), '#ff0000')
    self.assertEqual(image.pixelColor(6, 4).name(), '#0000ff')
    for each in (widget.inner, widget):
      self.assertIs(each.kept[0].isActive(), False)
    self.assertEqual(CuteMixin.__painters_begun__, dict())
    _remove(widget.inner)
    _remove(widget)

  def test_a_painter_that_outlives_its_device(self) -> None:
    """A QPdfWriter is removed by Qt too, and painted on at any time:
    the painter raises where it is used, and goes without a word. Both
    ended the program."""
    for begun in (False, True, True):
      target = QBuffer()
      target.open(_MODE.WriteOnly)
      writer = QPdfWriter(target)
      painter = QPainter() if begun else QPainter(writer)
      if begun:
        self.assertIs(painter.begin(writer), True)
      painter.drawRect(QRect(0, 0, 9, 9))
      self.assertIs(painter.uglySide.isReading(), True)
      _remove(writer)
      self.assertIs(painter.uglySide.isReading(), False)
      for use in (painter.isActive, painter.end):
        with self.assertRaises(RuntimeError) as caught:
          use()
        self.assertIn('the QWidget a QPainter paints on',
                      str(caught.exception))
      del painter, use
      _stir()
      _remove(target)

  def test_a_guard_on_such_a_painter(self) -> None:
    """The guard reads the painter, and through it the device."""
    target = QBuffer()
    target.open(_MODE.WriteOnly)
    writer = QPdfWriter(target)
    guard = QPainterStateGuard(QPainter(writer))
    guard.save()
    _remove(writer)
    with self.assertRaises(RuntimeError):
      guard.save()
    del guard
    _stir()
    _remove(target)

  def test_what_reads_a_widget_once(self) -> None:
    """A QFontMetrics is made for a widget, and is there after it."""
    widget = QWidget()
    metrics = QFontMetrics(QFont(), widget)
    height = metrics.height()
    self.assertIs(metrics.uglySide.isReading(), False)
    _remove(widget)
    self.assertEqual(metrics.height(), height)

  def test_no_device_is_refused(self) -> None:
    """None for a device or a widget ended the program, each of the
    eight."""
    image, widget = _image(), QWidget()
    for call in (
        lambda: QPainter(None), lambda: QPainter().begin(None),
        lambda: QStylePainter(None), lambda: QStylePainter(image, None),
        lambda: QStylePainter(None, widget),
        lambda: QStylePainter().begin(None),
        lambda: QStylePainter().begin(image, None),
        lambda: QStylePainter().begin(None, widget)):
      with self.assertRaises(DispatchException):
        call()
    _remove(widget)

  def test_a_painter_that_ended_in_time(self) -> None:
    """After 'end' the widget may go, and the painter paints again."""
    widget, image = QWidget(), _image()
    painter = QPainter(widget)
    painter.end()
    _remove(widget)
    self.assertIs(painter.isActive(), False)
    self.assertIs(painter.begin(image), True)
    painter.fillRect(QRect(0, 0, 9, 9), QColor('blue'))
    self.assertIs(painter.end(), True)
    self.assertEqual(image.pixelColor(4, 4).name(), '#0000ff')

  def test_the_device_of_an_ended_painter(self) -> None:
    """It goes with its last name, though the painter is still there."""
    for begun in (False, True):
      image = _image()
      painter = QPainter() if begun else QPainter(image)
      if begun:
        painter.begin(image)
      seen = weakref.ref(image)
      del image
      gc.collect()
      self.assertIsNotNone(seen())
      painter.end()
      gc.collect()
      self.assertIsNone(seen())

  def test_a_ring_of_a_painter_and_its_image(self) -> None:
    """Where the collector takes both, the painter is removed first,
    also one that 'begin' put on the image: it ended the program."""
    for _ in range(5):
      image, painter = _image(), QPainter()
      painter.begin(image)
      painter.drawRect(QRect(0, 0, 9, 9))
      image.painter, painter.image = painter, image
      seen = weakref.ref(image)
      del image, painter
      _stir()
      self.assertIsNone(seen())

  def test_stepping_off(self) -> None:
    """An Ugly Python never owned stood on nothing."""
    thing = QObject()
    thing.uglySide.stepOff()
    self.assertIs(thing.uglySide.isOwned(), False)
    _remove(thing)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What a call leaves behind  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _assertLetsGo(self, what: Callable[[], Any]) -> None:
    """The objects of a function go as it returns, with the collector
    off, though it made the call 'what'."""

    def ask() -> weakref.ref:
      """Has an object of its own beside the call."""
      mark = _Mark()
      what()
      return weakref.ref(mark)

    gc.collect()
    gc.disable()
    try:
      self.assertIsNone(ask()())
    finally:
      gc.enable()

  def test_a_call_that_converts(self) -> None:
    """A text for a QColor, a member for a QPen, a QPixmap for a
    QIcon."""
    painter, button = QPainter(_image()), QPushButton()
    picture = QPixmap(8, 8)
    for what in (
        lambda: painter.setPen('blue'),
        lambda: painter.setPen(Qt.GlobalColor.red),
        lambda: button.setIcon(picture)):
      self._assertLetsGo(what)
    painter.end()
    _remove(button)

  def test_the_first_use_of_a_class(self) -> None:
    """A class made in the middle of a function, whose body reads names
    it never bound, as a cute class is at its first use."""

    def cute() -> None:
      """A class of a program."""
      class _Own(CuteMixin, metaclass=MetaCute):
        """Reads 'int'."""
        size = int(3)
      self.assertEqual(_Own.size, 3)

    def num() -> None:
      """An enumerating class."""
      class _Color(CuteNum):
        """Reads 'Kee' and 'int'."""
        RED = Kee[int](3)
      self.assertEqual(_Color.RED.value, 3)

    for what in (cute, num):
      self._assertLetsGo(what)
    for kind in (MetaCute, type(CuteNum), type(CuteFlags)):
      space = kind.__prepare__('_Any', ())
      self.assertIsInstance(space, ReadSpace)
      space['size'] = 3
      self.assertEqual(space['size'], 3)
      with self.assertRaises(KeyError) as caught:
        space['nowhere']
      self.assertEqual(caught.exception.args, ('nowhere',))
