"""
TestLedgerEldritchReadback tests what was written by hand on 2026-12-15 so
that a program can read a texture or a buffer back from Qt's rendering
layer: the value classes QRhiReadbackDescription and QRhiReadbackResult of
QtGui, and 'readBackTexture' and 'readBackBuffer' of
QRhiResourceUpdateBatch. They run against the real target files, inside
frames of Qt Quick on the Null backend, which draws nothing and needs no
graphics card, and which holds the pixels of a texture of the format RGBA8
and the bytes of a buffer. So they are the first tests here that see where
uploaded and copied pixels land.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import json
import os
import re
import sys
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List

#  The class, the stem of its class file and of its ritual file, and how
#  many rituals it has.
_CLASSES = (
  ('QRhiReadbackDescription', '_q_rhi_readback_description',
   'q_rhi_readback_description', 12),
  ('QRhiReadbackResult', '_q_rhi_readback_result',
   'q_rhi_readback_result', 9),
)

#  The rituals added to the ritual file of QRhiResourceUpdateBatch.
_ADDED = (
  'ritual_cute_rhi_batch_read_back_buffer',
  'ritual_cute_rhi_batch_read_back_texture',
)

#  What 'create' fills a texture of the Null backend with.
_YELLOW = b'\xff\xff\x00\xff'


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchReadback(BaseTest):
  """A program reads textures and buffers back."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, Qt Quick told to draw through a QRhi of the Null
    backend, and a scene whose renderer runs what a test hands it."""
    from cutienator.QtQuick import QQuickRenderTarget, QQuickWindow
    from cutienator.QtQuick import QSGRendererInterface
    cls.app = _app()
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)
    cls.todo = []
    cls.scene = cls._createScene(cls.todo)
    cls._drawFrame()
    target = cls.scene['renderer'].renderTarget()
    cls.scene['window'].setRenderTarget(
        QQuickRenderTarget.fromRhiRenderTarget(target))
    cls._drawFrame()

  @staticmethod
  def _createScene(todo: List[Callable]) -> Dict[str, Any]:
    """A render control with its window and an item in it, whose renderer
    is of a class of Python and runs each function in 'todo' once, with
    the QRhi and the command buffer of the frame."""
    from cutienator.QtQuick import QQuickRenderControl, QQuickRhiItem
    from cutienator.QtQuick import QQuickRhiItemRenderer, QQuickWindow
    kept = dict()

    class Renderer(QQuickRhiItemRenderer):
      """Runs what a test handed over, inside the frame."""

      def initialize(self, cb: Any) -> None:
        """Nothing to make."""

      def synchronize(self, item: Any) -> None:
        """Nothing to take from the item."""

      def render(self, cb: Any) -> None:
        """Runs what is there to do."""
        while todo:
          todo.pop(0)(self.rhi(), cb)

    class Item(QQuickRhiItem):
      """An item whose renderer is a Renderer."""

      def createRenderer(self) -> Any:
        """A new renderer, kept, as Qt owns it from here on."""
        kept['renderer'] = Renderer()
        return kept['renderer']

    kept['control'] = QQuickRenderControl()
    kept['window'] = QQuickWindow(kept['control'])
    kept['window'].resize(64, 48)
    kept['item'] = Item()
    kept['item'].setParentItem(kept['window'].contentItem())
    kept['item'].setWidth(64)
    kept['item'].setHeight(48)
    if not kept['control'].initialize():
      raise RuntimeError('Qt Quick has no QRhi here')
    return kept

  @classmethod
  def _drawFrame(cls) -> None:
    """Has the render control draw one frame."""
    control = cls.scene['control']
    control.polishItems()
    control.beginFrame()
    control.sync()
    control.render()
    control.endFrame()

  def _runInFrame(self, what: Callable) -> None:
    """Runs a function inside a frame, with the QRhi and the command buffer
    of the frame; what it raises is raised here."""
    ran = []

    def noted(rhi: Any, cb: Any) -> None:
      """Runs it and notes that it ran to its end."""
      what(rhi, cb)
      ran.append(True)

    self.todo.append(noted)
    self.scene['item'].update()
    self._drawFrame()
    self.assertEqual(ran, [True])

  @staticmethod
  def _createTexture(rhi: Any, width: int, height: int, *flags) -> Any:
    """A texture of the format RGBA8 that can be read back."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    joined = QRhiTexture.Flag.UsedAsTransferSource
    for flag in flags:
      joined = joined | flag
    texture = rhi.newTexture(
        QRhiTexture.Format.RGBA8, QSize(width, height), 1, joined)
    if not texture.create():
      raise RuntimeError('no texture')
    return texture

  @staticmethod
  def _readNow(rhi: Any, cb: Any, desc: Any, batch: Any = None) -> bytes:
    """Has a batch read what a description names and runs it: the Null
    backend has written as that returns."""
    from cutienator.QtGui import QRhiReadbackResult
    result = QRhiReadbackResult()
    batch = rhi.nextResourceUpdateBatch() if batch is None else batch
    batch.readBackTexture(desc, result)
    cb.resourceUpdate(batch)
    return bytes(result.data.data())

  @staticmethod
  def _waiting() -> Dict[int, Any]:
    """The results cutienator holds for Qt, each by its number."""
    from cutienator.QtGui import QRhiReadbackResult
    return QRhiReadbackResult._cuteReadbacks()[0]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_two_classes_a_program_makes(self) -> None:
    """The two classes are in the package of QtGui, and a program makes one
    of each by calling the class: none is eldritch."""
    from cutienator import QtGui
    from cutienator.cute import MetaCute
    for name, _, __, ___ in _CLASSES:
      self.assertIn(name, QtGui.__all__)
      cls = getattr(QtGui, name)
      self.assertIsInstance(cls, MetaCute)
      self.assertFalse(MetaCute.isEldritch(cls), name)
      self.assertEqual(cls.__qt_class__, name)
      self.assertTrue(cls.__delete_ritual__.endswith('_drop'))
      self.assertIsInstance(cls(), cls)

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the two class files name is in the sigil file of its
    class, and every sigil there is named by the class file; the two
    rituals added to the batch are written, named and have their sigils,
    and the batch leaves no function of Qt's out any more."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    rituals = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    for name, classStem, ritualStem, count in _CLASSES:
      with open(os.path.join(package, 'QtGui', '%s.py' % classStem)) as file:
        named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
      with open(os.path.join(rituals, '%s.json' % ritualStem)) as file:
        sigils = set(json.load(file)['sigils'])
      self.assertEqual(named, sigils, name)
      self.assertEqual(len(named), count, name)
    stem = 'q_rhi_resource_update_batch'
    with open(os.path.join(package, 'QtGui', '_%s.py' % stem)) as file:
      text = file.read()
    with open(os.path.join(rituals, '%s.json' % stem)) as file:
      sigils = json.load(file)['sigils']
    with open(os.path.join(rituals, '%s.cpp' % stem)) as file:
      cpp = file.read()
    for ritual in _ADDED:
      self.assertIn("'%s'" % ritual, text)
      self.assertIn(ritual, sigils)
      self.assertIn('%s(' % ritual, cpp)
    self.assertNotIn('What is left out', text)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The description  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_description_says_what_is_read(self) -> None:
    """A description made of nothing names no texture and the whole of the
    first level; each function that sets a member is answered by the one
    that reads it."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QRect, QSize
    from cutienator.QtGui import QRhi, QRhiReadbackDescription, QRhiTexture
    desc = QRhiReadbackDescription()
    self.assertIsNone(desc.texture())
    self.assertEqual((desc.layer(), desc.level()), (0, 0))
    self.assertFalse(desc.rect().isValid())
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    texture = rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(8, 8))
    desc.setTexture(texture)
    self.assertIs(desc.texture(), texture)
    self.assertIs(QRhiReadbackDescription(texture).texture(), texture)
    desc.setLayer(3)
    desc.setLevel(2)
    desc.setRect(QRect(1, 2, 3, 4))
    self.assertEqual((desc.layer(), desc.level()), (3, 2))
    rect = desc.rect()
    self.assertEqual(
        (rect.x(), rect.y(), rect.width(), rect.height()), (1, 2, 3, 4))
    #  What 'rect' gives is a copy: changing it changes nothing.
    rect.setWidth(99)
    self.assertEqual(desc.rect().width(), 3)
    for other in (copy.copy(desc), copy.deepcopy(desc),
                  QRhiReadbackDescription(desc)):
      self.assertIsNot(other, desc)
      self.assertIs(other.texture(), texture)
      self.assertEqual((other.layer(), other.level()), (3, 2))
      other.setLevel(7)
      self.assertEqual(desc.level(), 2)
      self.assertFalse(other == desc)
    desc.setTexture(None)
    self.assertIsNone(desc.texture())
    for name, wrong in (('setTexture', rhi), ('setLayer', 'a'),
                        ('setLevel', None), ('setRect', (1, 2, 3, 4)),
                        ('setRect', QSize(1, 1))):
      with self.assertRaises(DispatchException, msg=name):
        getattr(desc, name)(wrong)
    for wrong in (rhi, 3, QSize(1, 1)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        QRhiReadbackDescription(wrong)
    with self.assertRaises(OverflowError):
      desc.setLevel(2 ** 40)
    texture.deleteLater()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The result # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_result_before_anything_was_read(self) -> None:
    """A result just made holds no function, no format, no size and no
    bytes."""
    from cutienator.QtCore import QByteArray, QSize
    from cutienator.QtGui import QRhiReadbackResult, QRhiTexture
    result = QRhiReadbackResult()
    self.assertIsNone(result.completed)
    self.assertIs(result.format, QRhiTexture.Format.UnknownFormat)
    self.assertIsInstance(result.pixelSize, QSize)
    self.assertFalse(result.pixelSize.isValid())
    self.assertIsInstance(result.data, QByteArray)
    self.assertEqual(bytes(result.data.data()), b'')

  def test_every_member_of_a_result_is_read_and_set(self) -> None:
    """Each attribute takes what its member holds and refuses anything
    else before C++; 'data' and 'pixelSize' stand for the member itself."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtCore import QByteArray, QSize
    from cutienator.QtGui import QRhiReadbackResult, QRhiTexture
    result = QRhiReadbackResult()

    def told() -> None:
      """Set, and never called here."""

    result.completed = told
    result.format = QRhiTexture.Format.BGRA8
    result.pixelSize = QSize(5, 6)
    result.data = QByteArray(b'abc')
    for name, wrong in (
        ('completed', 3), ('completed', 'print'), ('format', 1),
        ('format', None), ('pixelSize', (5, 6)), ('pixelSize', None),
        ('data', 'abc'), ('data', None)):
      with self.assertRaises(TypeException, msg=name):
        setattr(result, name, wrong)
    self.assertIs(result.completed, told)
    self.assertIs(result.format, QRhiTexture.Format.BGRA8)
    self.assertEqual(result.pixelSize.width(), 5)
    self.assertEqual(bytes(result.data.data()), b'abc')
    result.data.append(QByteArray(b'de'))
    result.pixelSize.setWidth(7)
    self.assertEqual(bytes(result.data.data()), b'abcde')
    self.assertEqual(result.pixelSize.width(), 7)
    #  What stands for a member keeps the result it is of.
    data = QRhiReadbackResult(result).data
    gc.collect()
    self.assertEqual(bytes(data.data()), b'abcde')
    result.completed = None
    self.assertIsNone(result.completed)

  def test_copies_are_their_own(self) -> None:
    """A copy of a result holds what that one holds, its function too, and
    does not follow it; Qt has no '==' for them."""
    from cutienator.QtCore import QByteArray, QSize
    from cutienator.QtGui import QRhiReadbackResult, QRhiTexture
    result = QRhiReadbackResult()
    result.completed = gc.collect
    result.format = QRhiTexture.Format.R8
    result.pixelSize = QSize(2, 1)
    result.data = QByteArray(b'xy')
    for other in (copy.copy(result), copy.deepcopy(result),
                  QRhiReadbackResult(result)):
      self.assertIsInstance(other, QRhiReadbackResult)
      self.assertIsNot(other, result)
      self.assertEqual(other.completed, gc.collect)
      self.assertIs(other.format, QRhiTexture.Format.R8)
      self.assertEqual(other.pixelSize.width(), 2)
      other.data = QByteArray(b'changed')
      self.assertEqual(bytes(result.data.data()), b'xy')
      self.assertFalse(other == result)
      self.assertTrue(other != result)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A texture read back  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_texture_is_read_back(self) -> None:
    """Qt writes the pixels of a texture with their format and size into
    the result as the batch is run, and not before, and calls the function
    the program set, once and with nothing."""
    from cutienator.QtGui import QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult, QRhiTexture
    seen = []

    def what(rhi: Any, cb: Any) -> None:
      """Reads a texture just made, which the Null backend fills with
      yellow."""
      texture = self._createTexture(rhi, 4, 3)
      result = QRhiReadbackResult()

      def told(*args) -> None:
        """Notes what is there as Qt calls."""
        seen.append((args, result.format, result.pixelSize.width(),
                     result.pixelSize.height(), bytes(result.data.data())))

      result.completed = told
      batch = rhi.nextResourceUpdateBatch()
      batch.readBackTexture(QRhiReadbackDescription(texture), result)
      self.assertEqual(seen, [])
      self.assertEqual(bytes(result.data.data()), b'')
      cb.resourceUpdate(batch)
      self.assertEqual(len(seen), 1)
      self.assertEqual(bytes(result.data.data()), seen[0][-1])
      texture.deleteLater()

    self._runInFrame(what)
    self.assertEqual(
        seen, [((), QRhiTexture.Format.RGBA8, 4, 3, _YELLOW * 12)])

  def test_what_is_read_makes_an_image(self) -> None:
    """The bytes of an RGBA8 texture are the pixels of a QImage of
    Format_RGBA8888: an image uploaded comes back as it was."""
    from cutienator.QtGui import QColor, QImage, QRhiReadbackDescription
    image = QImage(4, 3, QImage.Format.Format_RGBA8888)
    image.fill(QColor(10, 20, 30, 255))
    image.setPixelColor(2, 1, QColor(200, 100, 50, 255))
    found = []

    def what(rhi: Any, cb: Any) -> None:
      """Uploads the image and reads it back in one batch."""
      texture = self._createTexture(rhi, 4, 3)
      batch = rhi.nextResourceUpdateBatch()
      batch.uploadTexture(texture, image)
      found.append(self._readNow(
          rhi, cb, QRhiReadbackDescription(texture), batch))
      texture.deleteLater()

    self._runInFrame(what)
    self.assertEqual(len(found[0]), 4 * 3 * 4)
    self.assertEqual(found[0][:4], bytes((10, 20, 30, 255)))
    at = (1 * 4 + 2) * 4
    self.assertEqual(found[0][at:at + 4], bytes((200, 100, 50, 255)))

  def test_where_uploaded_and_copied_pixels_land(self) -> None:
    """An upload of a part goes to where its description says and leaves
    the rest; a copy takes the pixels it names and puts them where it says
    in another texture."""
    from cutienator.QtCore import QPoint, QSize
    from cutienator.QtGui import QColor, QImage, QRhiReadbackDescription
    from cutienator.QtGui import QRhiTextureCopyDescription
    from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
    from cutienator.QtGui import QRhiTextureUploadDescription
    from cutienator.QtGui import QRhiTextureUploadEntry
    Pixels = QRhiTextureSubresourceUploadDescription
    red, green = b'\xff\x00\x00\xff', b'\x00\xff\x00\xff'
    found = []

    def what(rhi: Any, cb: Any) -> None:
      """Uploads 8 by 8 pixels, 2 by 2 red ones over the lower right
      corner and a green image over the upper left one, and copies the
      lower right 4 by 4 of them."""
      source = self._createTexture(rhi, 8, 8)
      target = self._createTexture(rhi, 8, 8)
      part = Pixels(red * 4)
      part.setSourceSize(QSize(2, 2))
      part.setDestinationTopLeft(QPoint(6, 6))
      image = QImage(2, 2, QImage.Format.Format_RGBA8888)
      image.fill(QColor(0, 255, 0))
      batch = rhi.nextResourceUpdateBatch()
      batch.uploadTexture(source, QRhiTextureUploadDescription([
          QRhiTextureUploadEntry(0, 0, Pixels(bytes(range(256)))),
          QRhiTextureUploadEntry(0, 0, part),
          QRhiTextureUploadEntry(0, 0, Pixels(image))]))
      desc = QRhiTextureCopyDescription()
      desc.setPixelSize(QSize(4, 4))
      desc.setSourceTopLeft(QPoint(4, 4))
      desc.setDestinationTopLeft(QPoint(1, 2))
      batch.copyTexture(target, source, desc)
      cb.resourceUpdate(batch)
      for texture in (source, target):
        data = self._readNow(rhi, cb, QRhiReadbackDescription(texture))
        found.append([
            [data[(y * 8 + x) * 4:(y * 8 + x) * 4 + 4] for x in range(8)]
            for y in range(8)])
        texture.deleteLater()

    self._runInFrame(what)
    source, target = found
    for y in range(8):
      for x in range(8):
        at = (y * 8 + x) * 4
        if x > 5 and y > 5:
          expected = red
        elif x < 2 and y < 2:
          expected = green
        else:
          expected = bytes(range(at, at + 4))
        self.assertEqual(source[y][x], expected, (x, y))
        inside = 1 <= x < 5 and 2 <= y < 6
        expected = source[y + 2][x + 3] if inside else _YELLOW
        self.assertEqual(target[y][x], expected, (x, y))

  def test_another_level_is_read(self) -> None:
    """'setLevel' reads another level: the one 'generateMips' made of a
    texture of one colour is half as wide and of that colour."""
    from cutienator.QtGui import QColor, QImage, QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult, QRhiTexture
    image = QImage(8, 4, QImage.Format.Format_RGBA8888)
    image.fill(QColor(1, 2, 3, 255))
    found = []

    def what(rhi: Any, cb: Any) -> None:
      """Uploads level 0, makes the others, and reads level 1."""
      Flag = QRhiTexture.Flag
      texture = self._createTexture(
          rhi, 8, 4, Flag.MipMapped, Flag.UsedWithGenerateMips)
      desc = QRhiReadbackDescription(texture)
      desc.setLevel(1)
      before, after = QRhiReadbackResult(), QRhiReadbackResult()
      batch = rhi.nextResourceUpdateBatch()
      batch.uploadTexture(texture, image)
      batch.readBackTexture(desc, before)
      batch.generateMips(texture)
      batch.readBackTexture(desc, after)
      cb.resourceUpdate(batch)
      for result in (before, after):
        found.append((result.pixelSize.width(), result.pixelSize.height(),
                      bytes(result.data.data())))
      texture.deleteLater()

    self._runInFrame(what)
    self.assertEqual(found[0], (4, 2, _YELLOW * 8))
    self.assertEqual(found[1], (4, 2, bytes((1, 2, 3, 255)) * 8))

  def test_what_would_end_the_program_is_refused(self) -> None:
    """A description without a texture reads what a window shows, and the
    command buffer of a frame without one refuses its batch; see
    'test_ledger_eldritch_swap_chain.py'. A part of a level of an RGBA8
    texture of the Null backend, which writes past the end of 'data'
    there, is refused at once; the whole of the level given as a rect is
    taken, and so is a part of a texture of another format. What is
    refused at once is held by nobody."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QRect, QSize
    from cutienator.QtGui import QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult, QRhiTexture

    def what(rhi: Any, cb: Any) -> None:
      """Hands a batch what it refuses, then what it takes."""
      texture = self._createTexture(rhi, 4, 3)
      result = QRhiReadbackResult()
      batch = rhi.nextResourceUpdateBatch()
      batch.readBackTexture(QRhiReadbackDescription(), result)
      with self.assertRaises(ValueError) as raised:
        cb.resourceUpdate(batch)
      self.assertIn('QRhiSwapChain', str(raised.exception))
      batch.release()
      batch = rhi.nextResourceUpdateBatch()
      desc = QRhiReadbackDescription(texture)
      for rect in (QRect(0, 0, 2, 2), QRect(1, 0, 4, 3), QRect(0, 0, 4, 2),
                   QRect(0, 0, 5, 3)):
        desc.setRect(rect)
        with self.assertRaises(ValueError) as raised:
          batch.readBackTexture(desc, result)
        self.assertIn('Null backend', str(raised.exception))
      for wrong in ((), (desc,), (desc, None), (None, result),
                    (result, desc), (desc, print)):
        with self.assertRaises(DispatchException, msg=repr(wrong)):
          batch.readBackTexture(*wrong)
      self.assertEqual(len(self._waiting()), 0)
      #  A texture is a description of all of it, as in C++ (P198).
      self.assertEqual(
          self._readNow(rhi, cb, texture, batch), _YELLOW * 12)
      batch = rhi.nextResourceUpdateBatch()
      desc.setRect(QRect(0, 0, 4, 3))
      self.assertEqual(
          self._readNow(rhi, cb, desc, batch), _YELLOW * 12)
      texture.deleteLater()
      other = rhi.newTexture(
          QRhiTexture.Format.R8, QSize(4, 3), 1,
          QRhiTexture.Flag.UsedAsTransferSource)
      self.assertTrue(other.create())
      desc = QRhiReadbackDescription(other)
      desc.setRect(QRect(0, 0, 2, 2))
      self.assertEqual(self._readNow(rhi, cb, desc), bytes(4))
      other.deleteLater()

    self._runInFrame(what)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A buffer read back # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_buffer_is_read_back(self) -> None:
    """'readBackBuffer' gives the bytes asked for, as they were uploaded,
    and sets neither format nor size; bytes the buffer does not have are
    refused."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiBuffer, QRhiReadbackResult, QRhiTexture

    def what(rhi: Any, cb: Any) -> None:
      """Uploads 16 bytes and reads 8 of them, then all."""
      buf = rhi.newBuffer(
          QRhiBuffer.Type.Dynamic, QRhiBuffer.UsageFlag.UniformBuffer, 16)
      self.assertTrue(buf.create())
      some, every = QRhiReadbackResult(), QRhiReadbackResult()
      told = []
      some.completed = lambda: told.append('some')
      batch = rhi.nextResourceUpdateBatch()
      batch.updateDynamicBuffer(buf, 0, bytes(range(16)))
      batch.readBackBuffer(buf, 4, 8, some)
      batch.readBackBuffer(buf, 0, 16, every)
      for offset, size in ((0, 17), (16, 1), (-1, 4), (0, 0), (0, -3),
                           (2 ** 40, 1)):
        with self.assertRaises(ValueError, msg=(offset, size)) as raised:
          batch.readBackBuffer(buf, offset, size, some)
        self.assertIn('which are 16', str(raised.exception))
      for wrong in ((buf, 0, 4), (buf, 0, 4, None), (None, 0, 4, some),
                    (buf, 'a', 4, some), (buf, some)):
        with self.assertRaises(DispatchException, msg=repr(wrong)):
          batch.readBackBuffer(*wrong)
      self.assertEqual(len(self._waiting()), 2)
      cb.resourceUpdate(batch)
      self.assertEqual(told, ['some'])
      self.assertEqual(bytes(some.data.data()), bytes(range(4, 12)))
      self.assertEqual(bytes(every.data.data()), bytes(range(16)))
      self.assertIs(some.format, QRhiTexture.Format.UnknownFormat)
      self.assertFalse(some.pixelSize.isValid())
      buf.deleteLater()

    self._runInFrame(what)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  How long a result is held  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_result_let_go_of_is_held_until_qt_has_written(self) -> None:
    """Qt writes at the address of the result later. So a result the
    program let go of is held from the asking until Qt has written, and
    its function is called; then it goes."""
    from cutienator.QtGui import QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult
    told = []

    def what(rhi: Any, cb: Any) -> None:
      """Asks, lets go, and runs the batch."""
      texture = self._createTexture(rhi, 2, 2)
      result = QRhiReadbackResult()
      result.completed = lambda: told.append('told')
      seen = weakref.ref(result)
      batch = rhi.nextResourceUpdateBatch()
      batch.readBackTexture(QRhiReadbackDescription(texture), result)
      del result
      gc.collect()
      self.assertIsNotNone(seen())
      self.assertEqual(len(self._waiting()), 1)
      self.assertEqual(told, [])
      cb.resourceUpdate(batch)
      gc.collect()
      self.assertEqual(told, ['told'])
      self.assertIsNone(seen())
      self.assertEqual(len(self._waiting()), 0)
      texture.deleteLater()

    self._runInFrame(what)

  def test_a_batch_released_lets_its_results_go(self) -> None:
    """A batch given back unused never reads: its results are let go of,
    their functions not called, and the batch Qt hands out again after
    that holds nothing of before."""
    from cutienator.QtGui import QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult
    told = []

    def what(rhi: Any, cb: Any) -> None:
      """Asks twice and releases; then asks and runs."""
      texture = self._createTexture(rhi, 2, 2)
      desc = QRhiReadbackDescription(texture)
      batch = rhi.nextResourceUpdateBatch()
      seen = []
      for _ in range(2):
        result = QRhiReadbackResult()
        result.completed = lambda: told.append('told')
        seen.append(weakref.ref(result))
        batch.readBackTexture(desc, result)
      del result
      gc.collect()
      self.assertEqual(len(self._waiting()), 2)
      batch.release()
      gc.collect()
      self.assertEqual([one() for one in seen], [None, None])
      self.assertEqual(len(self._waiting()), 0)
      again = rhi.nextResourceUpdateBatch()
      self.assertEqual(self._readNow(rhi, cb, desc, again), _YELLOW * 4)
      self.assertEqual(told, [])
      #  Run, and handed out once more: what it read before is none of
      #  its new use.
      self.assertEqual(
          rhi.nextResourceUpdateBatch().__asked_readbacks__, ())
      texture.deleteLater()

    self._runInFrame(what)

  def test_a_batch_merged_takes_the_results_over(self) -> None:
    """A batch another was merged into reads for it: the result stays held
    as the other batch is released, and Qt writes once the first is run."""
    from cutienator.QtGui import QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult
    told = []

    def what(rhi: Any, cb: Any) -> None:
      """Asks in one batch, merges it into another, releases the one and
      runs the other."""
      texture = self._createTexture(rhi, 2, 2)
      first = rhi.nextResourceUpdateBatch()
      second = rhi.nextResourceUpdateBatch()
      result = QRhiReadbackResult()
      result.completed = lambda: told.append('told')
      seen = weakref.ref(result)
      first.readBackTexture(QRhiReadbackDescription(texture), result)
      del result
      second.merge(first)
      first.release()
      gc.collect()
      self.assertIsNotNone(seen())
      self.assertEqual(told, [])
      cb.resourceUpdate(second)
      gc.collect()
      self.assertEqual(told, ['told'])
      self.assertIsNone(seen())
      self.assertEqual(len(self._waiting()), 0)
      texture.deleteLater()

    self._runInFrame(what)

  def test_one_result_is_used_again(self) -> None:
    """A result may be used for one read-back after another, and for two
    at once: Qt writes each into it and calls its function each time, and
    cutienator holds it until the last."""
    from cutienator.QtGui import QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult
    held = []

    def what(rhi: Any, cb: Any) -> None:
      """Reads two textures into one result, twice."""
      small = self._createTexture(rhi, 1, 1)
      large = self._createTexture(rhi, 2, 2)
      result = QRhiReadbackResult()
      result.completed = lambda: held.append(
          (result.pixelSize.width(), len(self._waiting())))
      for _ in range(2):
        batch = rhi.nextResourceUpdateBatch()
        batch.readBackTexture(QRhiReadbackDescription(small), result)
        batch.readBackTexture(QRhiReadbackDescription(large), result)
        self.assertEqual(len(self._waiting()), 2)
        cb.resourceUpdate(batch)
      small.deleteLater()
      large.deleteLater()

    self._runInFrame(what)
    self.assertEqual(held, [(1, 1), (2, 0), (1, 1), (2, 0)])

  def test_a_pass_runs_what_it_is_handed(self) -> None:
    """A batch handed to 'endPass', as Qt's documentation has it for
    reading back what was drawn, is run as by 'resourceUpdate'; the
    function may be set until Qt calls it."""
    from cutienator.QtGui import QColor, QRhiDepthStencilClearValue
    from cutienator.QtGui import QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult
    told = []

    def what(rhi: Any, cb: Any) -> None:
      """Asks in the batch that ends the pass."""
      texture = self._createTexture(rhi, 2, 2)
      result = QRhiReadbackResult()
      batch = rhi.nextResourceUpdateBatch()
      batch.readBackTexture(QRhiReadbackDescription(texture), result)
      cb.beginPass(self.scene['renderer'].renderTarget(), QColor(0, 0, 0),
                   QRhiDepthStencilClearValue(1.0, 0))
      result.completed = lambda: told.append(len(result.data.data()))
      cb.endPass(batch)
      self.assertEqual(told, [16])
      texture.deleteLater()

    self._runInFrame(what)

  def test_what_the_function_raises_is_raised(self) -> None:
    """What 'completed' raises inside Qt is raised as Python comes back
    from Qt, and no result stays held, that of a function not called while
    the exception was on its way either."""
    from cutienator.QtGui import QRhiReadbackDescription
    from cutienator.QtGui import QRhiReadbackResult
    told = []

    def wrong() -> None:
      """Raises."""
      raise KeyError('mine')

    def what(rhi: Any, cb: Any) -> None:
      """Reads twice, the first function raising."""
      texture = self._createTexture(rhi, 2, 2)
      desc = QRhiReadbackDescription(texture)
      first, second = QRhiReadbackResult(), QRhiReadbackResult()
      first.completed = wrong
      second.completed = lambda: told.append('told')
      batch = rhi.nextResourceUpdateBatch()
      batch.readBackTexture(desc, first)
      batch.readBackTexture(desc, second)
      with self.assertRaises(KeyError) as raised:
        cb.resourceUpdate(batch)
      self.assertEqual(raised.exception.args, ('mine',))
      self.assertEqual(told, [])
      self.assertEqual(len(self._waiting()), 0)
      self.assertEqual(bytes(second.data.data()), _YELLOW * 4)
      texture.deleteLater()

    self._runInFrame(what)
