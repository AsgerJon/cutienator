"""
TestLedgerKeptMemory tests what was written by hand on 2026-12-15 for memory
of Python that Qt goes on reading, the ledger's P99, P100 and P101: the
pixels of a QImage, a resource file, the words of a QTranslator, the glyphs
of a QGlyphRun and the arrays of OpenGL. A program that keeps nothing of it
saw garbage before, or ended. They run against the real target files, with
no display. OpenGL needs one, so stand-ins answer for it here, and each such
test says so.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import base64
import ctypes
import gc
import os
import subprocess
import sys
import threading
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  A resource file holding ':/kept/held.txt', as Qt's 'rcc --binary' writes
#  it, and what that file says.
_RESOURCE = '''
cXJlcwAAAAIAAABeAAAAFAAAADoAAAAiYSBjYXQgaW4gYSBoYXQsIGFzIHRoZSBi
b29rIGhhcyBpdAAEAAccdABrAGUAcAB0AAgMJ1Y0AGgAZQBsAGQALgB0AHgAdAAA
AAAAAgAAAAEAAAABAAAAAAAAAAAAAAAAAAIAAAABAAAAAgAAAAAAAAAAAAAADgAA
AAAAAQAAAAAAAAGiesI5sA==
'''
_SAID = b'a cat in a hat, as the book has it'

#  The words 'Open' and 'Close' of 'Window' in Danish, as Qt's 'lrelease'
#  writes them.
_WORDS = '''
PLhkGMrvnJXNIRy/YKG93acAAAAFZGFfREtCAAAAEAAFZr4AAAAmAEo2lQAAAABp
AAAASwMAAAAGAEwAdQBrCAAAAAAGAAAABUNsb3NlBwAAAAZXaW5kb3cBAwAAAAYA
xQBiAG4IAAAAAAYAAAAET3BlbgcAAAAGV2luZG93AYgAAAACAQE=
'''

#  A program that ends with pictures over memory of Python still there: in
#  Qt's cache, which goes after Python, and in a function Python calls last.
_ENDING = '''
import atexit
from cutienator.QtGui import QGuiApplication, QImage, QPixmap, QPixmapCache
app = QGuiApplication([])
def made():
  data = bytearray(bytes([10, 20, 30, 255]) * 4096)
  return QImage(data, 64, 64, QImage.Format.Format_RGB32)
@atexit.register
def last():
  print(made().copy().pixelColor(5, 5).getRgb())
QPixmapCache.insert('kept', QPixmap.fromImage(made()))
pixmap = QPixmap.fromImage(made())
print(pixmap.toImage().pixelColor(5, 5).getRgb())
'''

_PIXEL = (30, 20, 10, 255)


class _Side:
  """Stands in for the Ugly of an object of OpenGL, which needs a display:
  it notes what is called and gives back one address."""

  def __init__(self, address: int = 0) -> None:
    """Nothing called yet, and the C++ object is there."""
    self.address, self.gone, self.asked = address, False, []

  def getAddress(self) -> int:
    """Where the C++ object is."""
    return self.address

  def isGone(self) -> bool:
    """Whether Qt has removed the C++ object."""
    return self.gone

  def call(self, name: str, *args: Any) -> Any:
    """Notes the call."""
    self.asked.append((name, args))
    if 'attributeLocation' in name:
      return -1 if args[0] == b'nothing' else 3
    return self.address


class _Context:
  """Stands in for the QOpenGLContext that is current."""

  def __init__(self, address: int, version: int = 4) -> None:
    """A context with no vertex array object bound."""
    self.uglySide, self.version, self.bound = _Side(address), version, 0

  def format(self) -> Any:
    """Its format, of which the version alone is asked."""
    return self

  def majorVersion(self) -> int:
    """The version."""
    return self.version

  def functions(self) -> Any:
    """Its functions, of which one is called."""
    return self

  def glGetIntegerv(self, name: int, place: Any) -> None:
    """Gives the vertex array object that is bound."""
    if name != 0x85b5:
      raise ValueError(name)
    place[0] = self.bound


class TestLedgerKeptMemory(BaseTest):
  """Memory of Python that Qt goes on reading."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and the class nearly every test needs."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtGui import QImage
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])
    cls.QImage, cls.form = QImage, QImage.Format.Format_RGB32

  def _getImage(self, data: Any = None) -> Any:
    """A QImage of 64 by 64 over memory nothing else holds."""
    if data is None:
      data = bytearray(bytes([10, 20, 30, 255]) * 4096)
    return self.QImage(data, 64, 64, self.form)

  def _countKept(self) -> int:
    """How many memories are kept for pictures."""
    gc.collect()
    return len(self.QImage._cutePixels()[0])

  @staticmethod
  def _stirMemory(size: int = 16384) -> List[Any]:
    """Takes memory anew, where older memory was let go of, if any."""
    gc.collect()
    return [bytes([0x77]) * size for _ in range(400)]

  def _assertPixel(self, image: Any) -> None:
    """The picture still shows its color after memory was taken anew."""
    stirred = self._stirMemory()
    self.assertEqual(image.pixelColor(5, 5).getRgb(), _PIXEL)
    self.assertEqual(len(stirred), 400)

  #@ PICTURES

  def test_copies_show_the_pixels_once_the_image_is_gone(self) -> None:
    """A copy, a QPixmap and a QVariant read the memory the first QImage was
    made over."""
    from cutienator.QtCore import QVariant
    from cutienator.QtGui import QPixmap
    self._assertPixel(self.QImage(self._getImage()))
    self._assertPixel(QPixmap.fromImage(self._getImage()).toImage())
    self._assertPixel(QVariant(self._getImage()).value())
    self._assertPixel(QPixmap.fromImage(self._getImage()).handle().toImage())

  def test_every_kind_of_memory_is_kept(self) -> None:
    """Bytes, a view, an array, a list and an array of 'ctypes'."""
    number = int.from_bytes(bytes([10, 20, 30, 255]), sys.byteorder)
    for data in (
        bytes([10, 20, 30, 255]) * 4096,
        memoryview(bytes([10, 20, 30, 255]) * 4096),
        array.array('I', [number] * 4096), [10, 20, 30, 255] * 4096,
        (ctypes.c_uint * 4096)(*[number] * 4096)):
      with self.subTest(name=type(data).__name__):
        before = self._countKept()
        copied = self.QImage(self._getImage(data))
        del data
        self._assertPixel(copied)
        self.assertEqual(self._countKept(), before + 1)
        del copied
        self.assertEqual(self._countKept(), before)

  def test_the_form_with_bytes_per_line(self) -> None:
    """The form that says how long a line is keeps its memory too."""
    data = bytearray(bytes([10, 20, 30, 255]) * 4800)
    image = self.QImage(
        self.QImage(data, 64, 64, 300, self.form))
    del data
    self.assertEqual(image.bytesPerLine(), 300)
    self._assertPixel(image)

  def test_the_memory_goes_with_the_last_picture(self) -> None:
    """Not before it, in whatever order they go."""
    from cutienator.QtGui import QPixmap
    before = self._countKept()
    first = self._getImage()
    second, third = self.QImage(first), QPixmap.fromImage(first)
    self.assertEqual(self._countKept(), before + 1)
    del first
    self.assertEqual(self._countKept(), before + 1)
    del third
    self.assertEqual(self._countKept(), before + 1)
    del second
    self.assertEqual(self._countKept(), before)

  def test_two_images_that_swap(self) -> None:
    """'swap' hands the memory to the other QImage, which goes on showing
    it."""
    first = self._getImage()
    second = self.QImage(8, 8, self.form)
    first.swap(second)
    del first
    self._assertPixel(second)

  def test_no_picture_keeps_no_memory(self) -> None:
    """Qt makes no picture of a size, a form or a line that cannot be, and
    then never says that it is done."""
    before = self._countKept()
    invalid = self.QImage.Format.Format_Invalid
    for args in (
        (0, 64, self.form), (64, 0, self.form), (64, -1, self.form),
        (64, 64, invalid), (64, 64, 3, self.form)):
      with self.subTest(args=args):
        image = self.QImage(bytearray(16384), *args)
        self.assertTrue(image.isNull())
        self.assertEqual(self._countKept(), before)

  def test_a_bytearray_is_held_until_the_last_picture_is_gone(self) -> None:
    """It cannot be made longer while Qt reads it, and can after."""
    data = bytearray(bytes([10, 20, 30, 255]) * 4096)
    copied = self.QImage(self._getImage(data))
    gc.collect()
    with self.assertRaises(BufferError):
      data.append(1)
    del copied
    gc.collect()
    data.append(1)
    self.assertEqual(len(data), 16385)

  def test_a_picture_shows_what_is_written_into_the_memory(self) -> None:
    """Nothing is copied: the picture is the memory."""
    data = bytearray(bytes([10, 20, 30, 255]) * 4096)
    copied = self.QImage(self._getImage(data))
    data[0:4] = bytes([1, 2, 3, 255])
    self.assertEqual(copied.pixelColor(0, 0).getRgb(), (3, 2, 1, 255))

  def test_a_changed_picture_leaves_the_view_good(self) -> None:
    """Qt copies the pixels as a picture is changed, and lets go of the
    memory; what 'constBits' gave is good as long as it is there."""
    image = self._getImage()
    view = image.constBits()
    image.setPixelColor(5, 5, image.pixelColor(0, 0).darker())
    self.assertNotEqual(image.constBits(), view)
    del image
    stirred = self._stirMemory()
    self.assertEqual(bytes(view[:4]), bytes([10, 20, 30, 255]))
    self.assertEqual(len(stirred), 400)

  def test_a_cleanup_function_of_the_program(self) -> None:
    """A program naming one is called itself, and keeps the memory itself;
    0 is no function, as None."""
    gone, before = [], self._countKept()
    cleanup = ctypes.CFUNCTYPE(None, ctypes.c_void_p)(gone.append)
    address = ctypes.cast(cleanup, ctypes.c_void_p).value
    data = bytearray(bytes([10, 20, 30, 255]) * 4096)
    image = self.QImage(data, 64, 64, self.form, address, 41)
    copied = self.QImage(image)
    self.assertEqual(self._countKept(), before)
    del image
    gc.collect()
    self.assertEqual(gone, [])
    del copied
    gc.collect()
    self.assertEqual(gone, [41])
    copied = self.QImage(self.QImage(data, 64, 64, self.form, 0))
    self.assertEqual(self._countKept(), before + 1)

  def test_an_address_is_the_program_s_own(self) -> None:
    """Nothing is kept for memory named by a number."""
    memory = ctypes.create_string_buffer(bytes([10, 20, 30, 255]) * 4096)
    before = self._countKept()
    image = self.QImage(ctypes.addressof(memory), 64, 64, self.form)
    self.assertEqual(image.pixelColor(5, 5).getRgb(), _PIXEL)
    self.assertEqual(self._countKept(), before)

  def test_a_picture_that_goes_on_another_thread(self) -> None:
    """Qt lets go of the memory on whatever thread the last picture goes."""
    from cutienator.QtGui import QPixmap
    before, box = self._countKept(), [self.QImage(self._getImage())]

    def work() -> None:
      """Makes pictures and forgets them."""
      for _ in range(100):
        QPixmap.fromImage(self._getImage())
        self.QImage(self._getImage())

    threads = [threading.Thread(target=box.clear)]
    threads += [threading.Thread(target=work) for _ in range(4)]
    for thread in threads:
      thread.start()
    for thread in threads:
      thread.join()
    self.assertEqual(self._countKept(), before)

  def test_a_class_of_a_program(self) -> None:
    """One built on QImage, handing the memory on, is kept all the same."""
    QImage, form = self.QImage, self.form

    class Picture(QImage):
      """A picture over memory."""

      def __init__(self, data: object) -> None:
        """Always of one size."""
        QImage.__init__(self, data, 64, 64, form)

    self._assertPixel(QImage(
        Picture(bytearray(bytes([10, 20, 30, 255]) * 4096))))

  def test_the_program_ends_well(self) -> None:
    """A picture in Qt's QPixmapCache goes when Python is gone already, and
    one may be made as Python ends."""
    paths = [each for each in (*sys.path,
                               os.environ.get('PYTHONPATH', '')) if each]
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(paths))
    env.setdefault('QT_QPA_PLATFORM', 'offscreen')
    done = subprocess.run(
        [sys.executable, '-B', '-c', _ENDING], env=env,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        universal_newlines=True, timeout=600)
    said = done.stdout + done.stderr
    self.assertEqual(done.returncode, 0, said[-4000:])
    self.assertEqual(
        done.stdout.split('\n')[:2], [str(_PIXEL)] * 2, said[-4000:])

  #@ RESOURCES

  @staticmethod
  def _readHeld(root: str = '') -> Any:
    """What the file in the resources says, or None where there is none."""
    from cutienator.QtCore import QFile, QIODevice
    file = QFile(':%s/kept/held.txt' % root)
    if not file.open(QIODevice.OpenModeFlag.ReadOnly):
      return None
    said = file.readAll().data()
    file.close()
    return said

  def _letFilesGo(self) -> None:
    """Has Qt remove the files that were read and forgotten."""
    from cutienator.QtCore import QCoreApplication, QEvent
    gc.collect()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def test_a_resource_file_nothing_else_holds(self) -> None:
    """Qt reads it where it is, so it is kept, whatever it came in."""
    from cutienator.QtCore import QResource
    kept = QResource._cuteRegistered()
    for maker in (bytes, bytearray, memoryview, list):
      with self.subTest(name=maker.__name__):
        data, count = maker(base64.b64decode(_RESOURCE)), len(kept)
        self.assertIs(QResource.registerResource(data), True)
        entry = kept[-1]
        self.assertEqual(len(kept), count + 1)
        self.assertIs(entry[0], data)
        del data
        stirred = self._stirMemory(160)
        self.assertEqual(self._readHeld(), _SAID)
        self.assertEqual(len(stirred), 400)
        self._letFilesGo()
        self.assertIs(QResource.unregisterResource(entry[0]), True)
        self.assertEqual(len(kept), count)
        self.assertIsNone(self._readHeld())

  def test_a_resource_file_at_two_places(self) -> None:
    """Each time it is registered it is kept once more."""
    from cutienator.QtCore import QResource
    kept, data = QResource._cuteRegistered(), base64.b64decode(_RESOURCE)
    count = len(kept)
    self.assertTrue(QResource.registerResource(data))
    self.assertTrue(QResource.registerResource(data, '/two'))
    self.assertEqual(len(kept), count + 2)
    self.assertTrue(QResource.unregisterResource(data))
    self.assertEqual(len(kept), count + 1)
    self.assertEqual(self._readHeld('/two'), _SAID)
    self._letFilesGo()
    self.assertFalse(QResource.unregisterResource(data))
    self.assertTrue(QResource.unregisterResource(data, '/two'))
    self.assertEqual(len(kept), count)

  def test_a_resource_file_still_read(self) -> None:
    """Qt says so, and the memory stays where it is."""
    from cutienator.QtCore import QFile, QIODevice, QResource
    kept, data = QResource._cuteRegistered(), base64.b64decode(_RESOURCE)
    count = len(kept)
    self.assertTrue(QResource.registerResource(data))
    file = QFile(':/kept/held.txt')
    self.assertTrue(file.open(QIODevice.OpenModeFlag.ReadOnly))
    self.assertIs(QResource.unregisterResource(data), False)
    self.assertEqual(len(kept), count + 1)
    del data
    stirred = self._stirMemory(160)
    self.assertEqual(file.readAll().data(), _SAID)
    self.assertEqual(len(stirred), 400)

  def test_what_is_no_resource_file(self) -> None:
    """None ended the program; a file cut short is refused as Qt refuses
    one of a disk, and nothing is kept for it."""
    from cutienator.QtCore import QResource
    data, count = base64.b64decode(_RESOURCE), len(
        QResource._cuteRegistered())
    for nothing in (None, 0):
      with self.assertRaises(ValueError):
        QResource.registerResource(nothing)
    for wrong in (b'', b'qres', data[:19], data[:60], b'x' * 160):
      with self.subTest(size=len(wrong)):
        self.assertIs(QResource.registerResource(wrong), False)
    self.assertIs(QResource.registerResource(data, 'no slash'), False)
    self.assertIs(QResource.unregisterResource(data), False)
    self.assertEqual(len(QResource._cuteRegistered()), count)

  #@ WORDS

  def test_words_nothing_else_holds(self) -> None:
    """A QTranslator goes on reading what it loaded."""
    from cutienator.QtCore import QTranslator
    translator, data = QTranslator(), base64.b64decode(_WORDS)
    self.assertIs(translator.load(data, len(data)), True)
    del data
    stirred = self._stirMemory(len(base64.b64decode(_WORDS)))
    self.assertEqual(translator.translate('Window', 'Open'), chr(197) + 'bn')
    self.assertEqual(translator.translate('Window', 'Close'), 'Luk')
    self.assertEqual(len(stirred), 400)

  def test_words_loaded_again_and_wrongly(self) -> None:
    """Other words take the place of the first; what are no words leave
    none, and more bytes than there are is refused."""
    from cutienator.QtCore import QTranslator
    translator, data = QTranslator(), base64.b64decode(_WORDS)
    for _ in range(3):
      self.assertTrue(translator.load(bytearray(data), len(data)))
    self.assertEqual(translator.translate('Window', 'Close'), 'Luk')
    with self.assertRaises(ValueError):
      translator.load(data, len(data) + 1)
    self.assertEqual(translator.translate('Window', 'Close'), 'Luk')
    for size in (3, 0, -1):
      self.assertIs(translator.load(data, size), False)
      self.assertEqual(translator.translate('Window', 'Close'), '')
    self.assertIs(translator.load(None, 40), False)
    memory = ctypes.create_string_buffer(data, len(data))
    self.assertTrue(translator.load(ctypes.addressof(memory), len(data)))
    self.assertEqual(translator.translate('Window', 'Close'), 'Luk')

  #@ GLYPHS

  def test_glyphs_nothing_else_holds(self) -> None:
    """A QGlyphRun and every copy of it go on reading them."""
    from cutienator.QtCore import QPointF
    from cutienator.QtGui import QGlyphRun
    run = QGlyphRun()
    run.setRawData(array.array('I', [7] * 400), QPointF(3, 4), 1)
    copied = QGlyphRun(run)
    stirred = self._stirMemory(1600)
    for each in (run, copied):
      self.assertEqual([*each.glyphIndexes()], [7])
      self.assertEqual(
          [(p.x(), p.y()) for p in each.positions()], [(3.0, 4.0)])
    self.assertEqual(len(stirred), 400)

  def test_glyphs_with_no_place_and_wrong_counts(self) -> None:
    """No positions are none; more glyphs than there are is refused."""
    from cutienator.QtGui import QGlyphRun
    run = QGlyphRun()
    run.setRawData([5, 6, 7], None, 3)
    self.assertEqual([*run.glyphIndexes()], [5, 6, 7])
    self.assertEqual([*run.positions()], [])
    for data, size in (([5, 6, 7], 4), ([5, 6, 7], -1), (b'1234567', 2)):
      with self.assertRaises(ValueError):
        run.setRawData(data, None, size)
    self.assertEqual([*run.glyphIndexes()], [5, 6, 7])
    run.setRawData(None, None, 0)
    self.assertEqual([*run.glyphIndexes()], [])

  #@ OPENGL

  @staticmethod
  def _getArrays() -> dict:
    """What is kept for OpenGL, by the address of the context."""
    from cutienator.QtGui import _q_open_g_l_context as module
    return vars(module).setdefault('__kept_arrays__', dict())

  def test_arrays_are_kept_until_told_anew(self) -> None:
    """A stand-in is the context: the memory of an attribute stays until
    the attribute is told other memory, or an address, for each vertex array
    object apart."""
    from cutienator.QtGui import QOpenGLContext
    context = _Context(0x1230)
    with mock.patch.multiple(
        QOpenGLContext, currentContext=lambda: context,
        format=_Context.format, functions=_Context.functions):
      QOpenGLContext._keepArray(0, 'first')
      QOpenGLContext._keepArray('glVertexPointer', 'corners')
      held = self._getArrays()[0x1230][1]
      self.assertEqual(
          held, {(0, 0): 'first', (0, 'glVertexPointer'): 'corners'})
      QOpenGLContext._keepArray(0, 'second')
      self.assertEqual(held[0, 0], 'second')
      context.bound = 5
      QOpenGLContext._keepArray(0, 'third')
      self.assertEqual((held[0, 0], held[5, 0]), ('second', 'third'))
      QOpenGLContext._keepArray(0, None)
      self.assertNotIn((5, 0), held)
      self.assertEqual(held[0, 0], 'second')
      context.version = 2
      QOpenGLContext._keepArray(0, 'old')
      self.assertEqual(held[0, 0], 'old')

  def test_arrays_go_with_the_context(self) -> None:
    """Stand-ins are the contexts: what was kept for one Qt has removed goes
    the next time anything is kept, and with no context nothing is."""
    from cutienator.QtGui import QOpenGLContext
    first, second = _Context(0x1240), _Context(0x1250)
    current = [first]
    with mock.patch.multiple(
        QOpenGLContext, currentContext=lambda: current[0],
        format=_Context.format, functions=_Context.functions):
      QOpenGLContext._keepArray(0, 'first')
      current[0] = second
      QOpenGLContext._keepArray(0, 'second')
      self.assertIn(0x1240, self._getArrays())
      first.uglySide.gone = True
      QOpenGLContext._keepArray(1, 'third')
      self.assertNotIn(0x1240, self._getArrays())
      second.uglySide.gone, current[0] = True, None
      QOpenGLContext._keepArray(2, 'fourth')
      self.assertEqual(self._getArrays()[0x1250][1],
                       {(0, 0): 'second', (0, 1): 'third'})

  def test_a_shader_program_keeps_its_arrays(self) -> None:
    """Stand-ins answer for OpenGL: each form of 'setAttributeArray' taking
    memory hands it over and keeps it under the number of the attribute."""
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtOpenGL import QOpenGLShaderProgram
    program = QOpenGLShaderProgram.__new__(QOpenGLShaderProgram)
    side = program.__ugly_side__ = _Side()
    corners, kept = [0.5, 1.5, 2.5, 3.5], []
    with mock.patch.object(
        QOpenGLContext, '_keepArray', lambda *args: kept.append(args)):
      program.setAttributeArray(1, corners, 2)
      program.setAttributeArray('corner', corners, 2)
      program.setAttributeArray(2, 0x1406, array.array('f', corners), 2)
      program.setAttributeArray('corner', 0x1406, b'0123', 2)
      self.assertEqual([one[0] for one in kept], [1, 3, 2, 3])
      for _, memory in kept[:3]:
        self.assertEqual(
            [*(ctypes.c_float * 4).from_buffer(memory)], corners)
      self.assertEqual(side.asked[0][1][1], ctypes.addressof(kept[0][1]))
      program.setAttributeArray(-1, corners, 2)
      program.setAttributeArray('nothing', corners, 2)
      self.assertEqual(len(kept), 4)

  def test_the_functions_of_opengl_keep_their_arrays(self) -> None:
    """Stand-ins answer for OpenGL: every function telling it where to read
    from keeps memory of Python, by the attribute or by its own name."""
    from cutienator import QtGui, QtOpenGL
    every = (
      ('glVertexAttribPointer', (4, 2, 0x1406, 0, 0), 4),
      ('glVertexAttribIPointer', (4, 2, 0x1404, 0), 4),
      ('glVertexAttribLPointer', (4, 2, 0x140a, 0), 4),
      ('glVertexPointer', (2, 0x1406, 0), 'glVertexPointer'),
      ('glTexCoordPointer', (2, 0x1406, 0), 'glTexCoordPointer'),
      ('glNormalPointer', (0x1406, 0), 'glNormalPointer'),
      ('glInterleavedArrays', (0x2a20, 0), 'glInterleavedArrays'),
      ('glIndexPointer', (0x1406, 0), 'glIndexPointer'),
      ('glEdgeFlagPointer', (0,), 'glEdgeFlagPointer'),
      ('glColorPointer', (3, 0x1406, 0), 'glColorPointer'),
      ('glSecondaryColorPointer', (3, 0x1406, 0), 'glSecondaryColorPointer'),
      ('glFogCoordPointer', (0x1406, 0), 'glFogCoordPointer'),
    )
    for part, name, jobs in (
        (QtGui, 'QOpenGLFunctions', every[:1]),
        (QtGui, 'QOpenGLExtraFunctions', every[:2]),
        (QtOpenGL, 'QOpenGLFunctions_4_4_Core', every[:3]),
        (QtOpenGL, 'QOpenGLFunctions_4_5_Core', every[:3]),
        (QtOpenGL, 'QOpenGLFunctions_4_4_Compatibility', every),
        (QtOpenGL, 'QOpenGLFunctions_4_5_Compatibility', every)):
      cls = getattr(part, name)
      functions, side = cls.__new__(cls), _Side()
      functions.__ugly_side__ = side
      for job, args, what in jobs:
        with self.subTest(name=name, job=job):
          kept, data = [], bytearray(64)
          with mock.patch.object(
              QtGui.QOpenGLContext, '_keepArray',
              lambda *given: kept.append(given)), mock.patch.object(
                  cls, '_callAs',
                  lambda _, base, *given: side.call(*given)):
            getattr(functions, job)(*args, data)
          self.assertEqual([one[0] for one in kept], [what])
          address = ctypes.addressof(kept[0][1])
          self.assertEqual(side.asked[-1][1][-1], address)

  def test_the_extra_functions_after_the_functions(self) -> None:
    """Qt gives one object for both, which a context that has no OpenGL has
    too: the extra functions are there though the object was handed over as
    a QOpenGLFunctions before."""
    from cutienator.QtGui import QOpenGLContext, QOpenGLExtraFunctions
    context = QOpenGLContext()
    functions = context.functions()
    self.assertNotIsInstance(functions, QOpenGLExtraFunctions)
    extra = context.extraFunctions()
    self.assertIsInstance(extra, QOpenGLExtraFunctions)
    self.assertIs(context.extraFunctions(), extra)
    self.assertIs(context.functions(), extra)
    with mock.patch.object(
        type(context.uglySide), 'call', return_value=None):
      self.assertIsNone(context.extraFunctions())
