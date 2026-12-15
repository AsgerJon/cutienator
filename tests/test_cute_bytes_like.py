"""
TestCuteBytesLike tests that Python's own bytes are taken wherever Qt takes a
QByteArray or a QByteArrayView, on his word of 2026-12-15: the class
BytesLike, the form 'CuteSpace' puts beside each that names one of the two
classes, and the lists, maps, signals, structs and results that ask for the
same. They run against the real target files.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

_SVG = (b'<svg xmlns="http://www.w3.org/2000/svg" width="10" height="20"/>')


def _kinds(raw: bytes) -> List[Any]:
  """The bytes as each thing that stands for them."""
  from cutienator.QtCore import QByteArray
  return [raw, bytearray(raw), memoryview(raw), QByteArray(raw)]


class TestCuteBytesLike(BaseTest):
  """Python's bytes where Qt takes a QByteArray."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtGui import QGuiApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QGuiApplication(sys.argv[:1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Functions  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_byte_array_is_made(self) -> None:
    """Of bytes, a bytearray, a memoryview, and of a text, in UTF-8."""
    from cutienator.QtCore import QByteArray, QByteArrayView
    for given in _kinds(b'f\0o'):
      self.assertEqual(bytes(QByteArray(given)), b'f\0o')
      self.assertEqual(bytes(QByteArrayView(given)), b'f\0o')
    self.assertEqual(bytes(QByteArray('foo')), b'foo')
    self.assertEqual(bytes(QByteArray(chr(0xE6))), b'\xc3\xa6')
    for wrong in (None, 3, [1, 2]):
      with self.assertRaises(DispatchException):
        QByteArray(wrong)

  def test_bytes_are_looked_for(self) -> None:
    """The functions of a QByteArray take them, two bytes and more, where
    the form for one letter was asked before and refused them."""
    from cutienator.QtCore import QByteArray
    array = QByteArray(b'abcabc')
    for two in _kinds(b'bc'):
      with self.subTest(given=type(two).__name__):
        self.assertEqual(array.indexOf(two), 1)
        self.assertEqual(array.indexOf(two, 2), 4)
        self.assertEqual(array.lastIndexOf(two), 4)
        self.assertEqual(array.count(two), 2)
        self.assertTrue(array.contains(two))
        self.assertTrue(array.endsWith(two))
        self.assertFalse(array.startsWith(two))
        self.assertLess(array.compare(two), 0)
        self.assertTrue(QByteArray(b'bc') == two)
        self.assertFalse(QByteArray(b'bd') == two)
        self.assertTrue(array < two)
        self.assertEqual(bytes(QByteArray(b'1').append(two)), b'1bc')
        self.assertEqual(bytes(QByteArray(b'12').insert(1, two)), b'1bc2')
        self.assertEqual(
          bytes(QByteArray(b'abca').replace(two, b'-')), b'a-a')
    self.assertEqual(array.indexOf('b'), 1)
    with self.assertRaises(ValueError):
      array.indexOf('bc')

  def test_functions_of_other_classes(self) -> None:
    """A static one, one with two, one with text beside it, and a
    constructor."""
    from cutienator.QtCore import QCborValue, QCryptographicHash
    from cutienator.QtCore import QMessageAuthenticationCode, QMimeData
    from cutienator.QtCore import QUrl, QUuid
    md5 = QCryptographicHash.Algorithm.Md5
    wanted = b'900150983cd24fb0d6963f7d28e17f72'
    space = QUuid.createUuid()
    made = {str(QUuid.createUuidV5(space, one).toString())
            for one in _kinds(b'abc')}
    self.assertEqual(len(made), 1)
    for given in _kinds(b'abc'):
      with self.subTest(given=type(given).__name__):
        self.assertEqual(
          bytes(QCryptographicHash.hash(given, md5).toHex()), wanted)
        code = QMessageAuthenticationCode.hash(given, given, md5)
        self.assertEqual(code.size(), 16)
        mime = QMimeData()
        mime.setData('text/plain', given)
        self.assertEqual(bytes(mime.data('text/plain')), b'abc')
        self.assertEqual(QUrl.fromEncoded(given).toString(), 'abc')
        self.assertTrue(QCborValue(given).isByteArray())
    self.assertTrue(QCborValue('abc').isString())

  def test_a_hash_into_memory(self) -> None:
    """'hashInto', which looks at what it is handed itself: one message and
    one in parts."""
    from cutienator.QtCore import QCryptographicHash
    from cutienator.QtCore import QMessageAuthenticationCode
    md5 = QCryptographicHash.Algorithm.Md5
    found = []
    for given in (b'abcd', [b'ab', bytearray(b'cd')]):
      place = bytearray(16)
      QCryptographicHash.hashInto(place, given, md5)
      code = bytearray(16)
      QMessageAuthenticationCode.hashInto(code, given, b'key', md5)
      found.append((bytes(place), bytes(code)))
    self.assertEqual(found[0], found[1])
    with self.assertRaises(TypeException):
      QMessageAuthenticationCode.hashInto(bytearray(16), 'abc', b'key', md5)

  def test_a_form_for_any_object(self) -> None:
    """A form a class wrote for memory of every sort goes on taking bytes,
    with its own look at their size, and a stream, whose form is for an
    address, writes them."""
    from cutienator.QtCore import QBuffer, QIODevice, QTextStream
    from cutienator.QtGui import QRhi, QRhiBuffer
    for given in (b'ab', bytearray(b'ab')):
      buffer = QBuffer()
      buffer.open(QIODevice.OpenModeFlag.WriteOnly)
      stream = QTextStream(buffer)
      stream << given
      stream.flush()
      self.assertEqual(bytes(buffer.data()), b'ab')
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    held = rhi.newBuffer(
      QRhiBuffer.Type.Immutable, QRhiBuffer.UsageFlag.VertexBuffer, 8)
    self.assertTrue(held.create())
    batch = rhi.nextResourceUpdateBatch()
    with self.assertRaises(ValueError):
      batch.uploadStaticBuffer(held, b'short')
    batch.release()

  def test_bytes_are_no_name_of_a_file(self) -> None:
    """A picture in bytes is the picture, where a text is the name of a
    file that has one."""
    try:
      from cutienator.QtSvg import QSvgRenderer
      renderer = QSvgRenderer(_SVG)
    except (ImportError, NotImplementedError) as missing:
      self.skipTest('QtSvg is not here: %s' % missing)
    size = renderer.defaultSize()
    self.assertEqual((size.width(), size.height()), (10, 20))
    self.assertTrue(renderer.load(memoryview(_SVG)))
    self.assertFalse(QSvgRenderer('no file of this name.svg').isValid())

  def test_bytes_are_text_where_qt_takes_text_alone(self) -> None:
    """As worktoy has it, and as before."""
    from cutienator.QtCore import QObject
    one = QObject()
    one.setObjectName(b'name')
    self.assertEqual(one.objectName(), 'name')

  def test_text_is_not_taken_for_bytes(self) -> None:
    """A function with no form for text refuses it."""
    from cutienator.QtCore import QCryptographicHash, QMimeData
    with self.assertRaises(DispatchException):
      QMimeData().setData('text/plain', 'abc')
    with self.assertRaises(DispatchException):
      QCryptographicHash.hash('abc', QCryptographicHash.Algorithm.Md5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Lists, maps, structs, signals  # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_lists_and_maps(self) -> None:
    """A QList, a QSet and a QHash of QByteArray hold what was handed over
    as bytes, and keep it."""
    from cutienator.QtCore import QByteArray, QHash, QList
    for given in _kinds(b'some bytes'):
      elements = QList[QByteArray]([given, b'more'])
      elements.append(given)
      named = QHash[int, QByteArray]({1: given})
      named.insert(2, given)
      gc.collect()
      self.assertEqual(
        [bytes(one) for one in elements],
        [b'some bytes', b'more', b'some bytes'])
      self.assertEqual(
        (bytes(named[1]), bytes(named[2])), (b'some bytes', b'some bytes'))
    with self.assertRaises(TypeError):
      QList[QByteArray](['text'])

  def test_the_names_of_the_roles_of_a_model(self) -> None:
    """'roleNames' of a program gives a dict of bytes, which Qt reads."""
    from cutienator.QtCore import QAbstractListModel, QSortFilterProxyModel

    class Names(QAbstractListModel):
      """A model of one row."""

      def rowCount(self, parent: Any = None) -> int:
        """One row."""
        return 1

      def data(self, index: Any, role: Any = None) -> Any:
        """Nothing in it."""
        return None

      def roleNames(self) -> Any:
        """Two names."""
        return {1: b'first', 2: bytearray(b'second')}

    model, proxy = Names(), QSortFilterProxyModel()
    proxy.setSourceModel(model)
    names = {key: bytes(name) for key, name in proxy.roleNames().items()}
    self.assertEqual(names, {1: b'first', 2: b'second'})

  def test_a_data_member(self) -> None:
    """A data member that is a QByteArray is written from bytes."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShaderDescription
    variable = QShaderDescription.InOutVariable()
    for given in _kinds(b'position'):
      variable.name = given
      self.assertIsInstance(variable.name, QByteArray)
      self.assertEqual(bytes(variable.name), b'position')
    with self.assertRaises(TypeException):
      variable.name = 'position'

  def test_a_signal(self) -> None:
    """A signal of a program that hands over a QByteArray takes them, and
    a form for bytes themselves comes first."""
    from cutienator.QtCore import QByteArray, QObject
    from cutienator.cute import Signal

    class Told(QObject):
      """A signal of bytes."""

      told = Signal(QByteArray)

    sender, got = Told(), []

    def note(array: Any) -> None:
      """Notes what came."""
      got.append((type(array), bytes(array)))

    sender.told.connect(note)
    for given in _kinds(b'abc'):
      sender.told.emit(given)
    self.assertEqual(got, [(QByteArray, b'abc')] * 4)
    with self.assertRaises(TypeError):
      sender.told.emit('abc')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Classes of a program # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_overload_of_a_program(self) -> None:
    """A form a program writes for a QByteArray takes them, one for bytes
    is nearer, and a slot is one slot."""
    from cutienator.QtCore import QByteArray, QObject
    from cutienator.cute import Slot

    class Taker(QObject):
      """Two names with forms."""

      @overload(QByteArray)
      def take(self, data: Any) -> Any:
        """A QByteArray."""
        return type(data), bytes(data)

      @overload(str)
      def take(self, data: str) -> Any:
        """A text."""
        return str, data

      @overload(QByteArray)
      def near(self, data: Any) -> Any:
        """A QByteArray."""
        return QByteArray

      @overload(bytes)
      def near(self, data: bytes) -> Any:
        """Bytes."""
        return bytes

      @overload(QByteArray)
      @Slot
      def onData(self, data: Any) -> None:
        """A slot."""

    taker = Taker()
    for given in _kinds(b'abc'):
      self.assertEqual(taker.take(given), (QByteArray, b'abc'))
    self.assertEqual(taker.take('abc'), (str, 'abc'))
    self.assertIs(taker.near(b'abc'), bytes)
    self.assertIs(taker.near(memoryview(b'abc')), QByteArray)
    meta = taker.metaObject()
    slots = [bytes(meta.method(place).name())
             for place in range(meta.methodCount())]
    self.assertEqual(slots.count(b'onData'), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What is held # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_reads_the_bytes_holds_them(self) -> None:
    """A view, and what is made of one, reads the same after everything
    else let go of the bytes and the memory was used again."""
    from cutienator.QtCore import QByteArray, QByteArrayMatcher
    from cutienator.QtCore import QByteArrayView, QLatin1String
    from cutienator.QtNetwork import QHttpHeaders
    words = 'a needle in the hay'
    raw = words.encode()
    makers = (
      (QByteArrayView, bytes),
      (lambda given: QHttpHeaders().value('none', given), bytes),
      (QLatin1String, lambda one: one.toString().encode()),
      (lambda given: QLatin1String(QByteArrayView(given)),
       lambda one: one.toString().encode()),
      (lambda given: QByteArrayMatcher(QByteArrayView(given)),
       lambda one: raw if one.indexIn(b'12%s' % raw) == 2 else b''))
    for make, read in makers:
      for place in range(4):
        made = make(_kinds(words.encode())[place])
        gc.collect()
        stirred = [QByteArray(b'Z' * len(words)) for _ in range(300)]
        self.assertEqual(stirred[-1].size(), len(words))
        self.assertEqual(read(made), words.encode())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The class itself # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_fits(self) -> None:
    """'fit' changes what stands for one of the two classes and nothing
    else."""
    from cutienator.QtCore import QByteArray, QByteArrayView, QUrl
    from cutienator.cute import BytesLike
    array = QByteArray(b'abc')
    self.assertIs(BytesLike.fit(QByteArray, array), array)
    self.assertEqual(bytes(BytesLike.fit(QByteArray, b'abc')), b'abc')
    self.assertIs(type(BytesLike.fit(QByteArrayView, array)), QByteArrayView)
    for wanted, given in ((QByteArray, 'abc'), (QUrl, b'abc'), (bytes, b'a'),
                          (QByteArray, None), ('QByteArray', b'abc')):
      self.assertIs(BytesLike.fit(wanted, given), given)
    view = BytesLike.typeFor('QByteArrayView')
    self.assertIs(view, BytesLike.typeFor('QByteArrayView'))
    self.assertIsInstance(array, view)
    self.assertNotIsInstance(
      QByteArrayView(b'abc'), BytesLike.typeFor('QByteArray'))
    self.assertTrue(BytesLike.isBytes(memoryview(b'abc')))
    self.assertFalse(BytesLike.isBytes('abc'))

  def test_a_signal_goes_by_the_forms_written(self) -> None:
    """The forms put beside those of the class body are told apart."""
    from cutienator.QtCore import QBuffer
    from cutienator.cute import BytesLike
    dispatcher = vars(QBuffer)['setData']
    every = dispatcher._getDeclaredSigs()
    written = BytesLike.getWrittenSigs(dispatcher)
    self.assertEqual(len(every), len(written) + 1)
    self.assertEqual([one for one in every if BytesLike.isForm(one)],
                     [one for one in every if one not in written])
