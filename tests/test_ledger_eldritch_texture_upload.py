"""
TestLedgerEldritchTextureUpload tests what was written by hand on
2026-12-15 so that a program can upload pixels into a part of a texture
and copy a part of one texture into another: the value classes
QRhiTextureSubresourceUploadDescription, QRhiTextureUploadEntry,
QRhiTextureUploadDescription and QRhiTextureCopyDescription of QtGui,
'uploadTexture' and 'copyTexture' of QRhiResourceUpdateBatch taking
them, and 'serializeLayoutDescription' of QRhiShaderResourceBinding.
They run against the real target files, on a QRhi of Qt's Null backend.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import copy
import gc
import json
import os
import re
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  The class, the stem of its class file and of its ritual file.
_CLASSES = (
  ('QRhiTextureSubresourceUploadDescription',
   '_q_rhi_texture_subresource_upload_description',
   'q_rhi_texture_subresource_upload_description'),
  ('QRhiTextureUploadEntry', '_q_rhi_texture_upload_entry',
   'q_rhi_texture_upload_entry'),
  ('QRhiTextureUploadDescription', '_q_rhi_texture_upload_description',
   'q_rhi_texture_upload_description'),
  ('QRhiTextureCopyDescription', '_q_rhi_texture_copy_description',
   'q_rhi_texture_copy_description'),
)

#  The rituals added to ritual files that were there, each with the stem
#  of its class file and of its ritual file.
_ADDED = (
  ('ritual_cute_rhi_batch_upload_texture_description',
   '_q_rhi_resource_update_batch', 'q_rhi_resource_update_batch'),
  ('ritual_cute_rhi_batch_copy_texture_description',
   '_q_rhi_resource_update_batch', 'q_rhi_resource_update_batch'),
  ('ritual_cute_rhi_binding_serialize_layout_description',
   '_q_rhi_shader_resource_binding', 'q_rhi_shader_resource_binding'),
)


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchTextureUpload(BaseTest):
  """A program uploads into a texture and copies between textures."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw through a QRhi of the
    Null backend, before its first window."""
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    cls.app = _app()
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_four_classes_a_program_makes(self) -> None:
    """The four classes are in the package of QtGui, and a program
    makes one of each by calling the class: none is eldritch."""
    from cutienator import QtGui
    from cutienator.cute import MetaCute
    for name, _, __ in _CLASSES:
      self.assertIn(name, QtGui.__all__)
      cls = getattr(QtGui, name)
      self.assertIsInstance(cls, MetaCute)
      self.assertFalse(MetaCute.isEldritch(cls), name)
      self.assertEqual(cls.__qt_class__, name)
      self.assertTrue(cls.__delete_ritual__.endswith('_drop'))
      self.assertIsInstance(cls(), cls)

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the four class files name is in the sigil file of
    its class, and every sigil there is named by the class file; the
    three rituals added to older ritual files are named and have their
    sigils too."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    rituals = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    count = 0
    for name, classStem, ritualStem in _CLASSES:
      with open(os.path.join(package, 'QtGui', '%s.py' % classStem)) as file:
        named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
      with open(os.path.join(rituals, '%s.json' % ritualStem)) as file:
        sigils = set(json.load(file)['sigils'])
      self.assertTrue(named, name)
      self.assertEqual(named, sigils, name)
      count += len(named)
    self.assertEqual(count, 52)
    for ritual, classStem, ritualStem in _ADDED:
      with open(os.path.join(package, 'QtGui', '%s.py' % classStem)) as file:
        self.assertIn("'%s'" % ritual, file.read())
      with open(os.path.join(rituals, '%s.json' % ritualStem)) as file:
        self.assertIn(ritual, json.load(file)['sigils'])
      with open(os.path.join(rituals, '%s.cpp' % ritualStem)) as file:
        self.assertIn('%s(' % ritual, file.read())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The pixels for one level   # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_pixels_of_an_image(self) -> None:
    """A description of a QImage holds that image and no bytes; an
    empty one holds neither."""
    from cutienator.QtGui import QColor, QImage
    from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
    Pixels = QRhiTextureSubresourceUploadDescription
    empty = Pixels()
    self.assertTrue(empty.image().isNull())
    self.assertEqual(bytes(empty.data().data()), b'')
    self.assertEqual(empty.dataStride(), 0)
    self.assertEqual(empty.destinationTopLeft().x(), 0)
    self.assertEqual(empty.destinationTopLeft().y(), 0)
    self.assertTrue(empty.sourceSize().isEmpty())
    self.assertEqual(empty.sourceTopLeft().x(), 0)
    self.assertEqual(empty.sourceTopLeft().y(), 0)
    image = QImage(4, 3, QImage.Format.Format_RGBA8888)
    image.fill(QColor(10, 20, 30, 255))
    pixels = Pixels(image)
    self.assertIsInstance(pixels.image(), QImage)
    self.assertEqual(pixels.image().width(), 4)
    self.assertEqual(pixels.image().height(), 3)
    self.assertEqual(pixels.image().pixelColor(1, 1).green(), 20)
    self.assertEqual(bytes(pixels.data().data()), b'')
    #  What 'image' gives is a copy of Python's own.
    self.assertIsNot(pixels.image(), pixels.image())

  def test_the_pixels_of_bytes(self) -> None:
    """A description of bytes holds those bytes: a QByteArray, or
    memory of Python, of which Qt takes a copy at once."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
    Pixels = QRhiTextureSubresourceUploadDescription
    pixels = Pixels(QByteArray(b'xyz'))
    self.assertIsInstance(pixels.data(), QByteArray)
    self.assertEqual(bytes(pixels.data().data()), b'xyz')
    self.assertTrue(pixels.image().isNull())
    for memory in (b'abcdefgh', bytearray(b'abcdefgh'),
                   memoryview(b'abcdefgh'),
                   array.array('B', b'abcdefgh')):
      made = Pixels(memory)
      self.assertEqual(bytes(made.data().data()), b'abcdefgh', memory)
    #  A part of the memory, and a size after it.
    self.assertEqual(
        bytes(Pixels(memoryview(b'abcdefgh')[2:]).data().data()),
        b'cdefgh')
    self.assertEqual(bytes(Pixels(b'abcdefgh', 4).data().data()), b'abcd')
    self.assertEqual(bytes(Pixels(b'abcdefgh', 8).data().data()),
                     b'abcdefgh')
    self.assertEqual(bytes(Pixels(b'abcdefgh', 0).data().data()), b'')
    self.assertEqual(bytes(Pixels(b'').data().data()), b'')
    #  Qt copied: what Python writes afterwards changes nothing.
    held = bytearray(b'abcdefgh')
    made = Pixels(held)
    held[0:1] = b'Z'
    del held
    gc.collect()
    self.assertEqual(bytes(made.data().data()), b'abcdefgh')

  def test_what_is_no_memory_is_refused(self) -> None:
    """What has no buffer protocol is refused before C++, and so is a
    size the bytes do not have."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
    Pixels = QRhiTextureSubresourceUploadDescription
    for wrong in (None, 5, 'text', [1, 2], (1, 2), 2.5, QSize(1, 1)):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        Pixels(wrong)
    for size in (5, -1):
      with self.assertRaises(ValueError, msg=size) as raised:
        Pixels(b'abcd', size)
      self.assertIn('which is 4', str(raised.exception))
    for wrong in ((b'ab', 'x'), (1, 2, 3)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        Pixels(*wrong)

  def test_every_member_of_the_pixels_is_read_and_set(self) -> None:
    """Each function that sets a member is answered by the one that
    reads it; a value of another type is refused."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QByteArray, QPoint, QSize
    from cutienator.QtGui import QImage
    from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
    pixels = QRhiTextureSubresourceUploadDescription()
    pixels.setImage(QImage(2, 5, QImage.Format.Format_RGBA8888))
    pixels.setData(QByteArray(b'12345678'))
    pixels.setDataStride(8)
    pixels.setDestinationTopLeft(QPoint(3, 4))
    pixels.setSourceSize(QSize(5, 6))
    pixels.setSourceTopLeft(QPoint(7, 8))
    self.assertEqual(pixels.image().height(), 5)
    self.assertEqual(bytes(pixels.data().data()), b'12345678')
    self.assertEqual(pixels.dataStride(), 8)
    self.assertEqual(pixels.destinationTopLeft().x(), 3)
    self.assertEqual(pixels.destinationTopLeft().y(), 4)
    self.assertEqual(pixels.sourceSize().width(), 5)
    self.assertEqual(pixels.sourceSize().height(), 6)
    self.assertEqual(pixels.sourceTopLeft().x(), 7)
    self.assertEqual(pixels.sourceTopLeft().y(), 8)
    #  What a function gives is a copy: changing it changes nothing.
    pixels.sourceSize().setWidth(99)
    self.assertEqual(pixels.sourceSize().width(), 5)
    for name, wrong in (('setImage', None), ('setData', b'abc'),
                        ('setDataStride', 'a'),
                        ('setDestinationTopLeft', QSize(1, 1)),
                        ('setSourceSize', QPoint(1, 1)),
                        ('setSourceTopLeft', (1, 2))):
      with self.assertRaises(DispatchException, msg=name):
        getattr(pixels, name)(wrong)
    for wrong in (-1, 2 ** 32):
      with self.assertRaises(OverflowError, msg=wrong):
        pixels.setDataStride(wrong)
    self.assertEqual(pixels.dataStride(), 8)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  An entry and a description of entries   # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_entry_names_a_layer_and_a_level(self) -> None:
    """An entry holds a layer, a level and a copy of the pixels it was
    handed."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
    from cutienator.QtGui import QRhiTextureUploadEntry
    Pixels = QRhiTextureSubresourceUploadDescription
    empty = QRhiTextureUploadEntry()
    self.assertEqual((empty.layer(), empty.level()), (0, 0))
    self.assertEqual(bytes(empty.description().data().data()), b'')
    pixels = Pixels(b'abcd')
    pixels.setDataStride(8)
    entry = QRhiTextureUploadEntry(2, 3, pixels)
    self.assertEqual((entry.layer(), entry.level()), (2, 3))
    self.assertIsInstance(entry.description(), Pixels)
    self.assertEqual(bytes(entry.description().data().data()), b'abcd')
    #  The entry has a copy of the pixels, and gives a copy of that.
    pixels.setDataStride(16)
    self.assertEqual(entry.description().dataStride(), 8)
    given = entry.description()
    given.setDataStride(99)
    self.assertEqual(entry.description().dataStride(), 8)
    entry.setDescription(given)
    entry.setLayer(5)
    entry.setLevel(6)
    self.assertEqual(entry.description().dataStride(), 99)
    self.assertEqual((entry.layer(), entry.level()), (5, 6))
    for wrong in ((1, 2), (1, 2, None), ('a', 2, pixels), (1, 2, entry)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        QRhiTextureUploadEntry(*wrong)
    for name, wrong in (('setLayer', 'a'), ('setLevel', None),
                        ('setDescription', entry)):
      with self.assertRaises(DispatchException, msg=name):
        getattr(entry, name)(wrong)
    with self.assertRaises(OverflowError):
      entry.setLayer(2 ** 40)

  def test_a_description_of_entries(self) -> None:
    """A description is made of one entry or of a list of Python, takes
    a new list, counts its entries and gives a copy of each."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
    from cutienator.QtGui import QRhiTextureUploadDescription
    from cutienator.QtGui import QRhiTextureUploadEntry
    Entry = QRhiTextureUploadEntry
    pixels = QRhiTextureSubresourceUploadDescription(b'abcd')
    self.assertEqual(QRhiTextureUploadDescription().entryCount(), 0)
    self.assertEqual(QRhiTextureUploadDescription([]).entryCount(), 0)
    one = QRhiTextureUploadDescription(Entry(5, 6, pixels))
    self.assertEqual(one.entryCount(), 1)
    self.assertIsInstance(one.entryAt(0), Entry)
    self.assertEqual(one.entryAt(0).layer(), 5)
    self.assertEqual(
        bytes(one.entryAt(0).description().data().data()), b'abcd')
    several = QRhiTextureUploadDescription(
        [Entry(0, 0, pixels), Entry(1, 1, pixels)])
    self.assertEqual(several.entryCount(), 2)
    several.setEntries(
        [Entry(0, 0, pixels), Entry(1, 1, pixels), Entry(5, 2, pixels)])
    self.assertEqual(several.entryCount(), 3)
    self.assertEqual(
        [several.entryAt(index).layer() for index in range(3)], [0, 1, 5])
    #  'entryAt' gives a copy: changing it changes nothing here.
    given = several.entryAt(2)
    given.setLayer(77)
    self.assertEqual(several.entryAt(2).layer(), 5)
    for index in (-1, 3):
      with self.assertRaises(IndexError, msg=index) as raised:
        several.entryAt(index)
      self.assertIn('has 3', str(raised.exception))
    several.setEntries([])
    self.assertEqual(several.entryCount(), 0)

    class Mine(Entry):
      """An entry of a class of Python."""

    self.assertEqual(
        QRhiTextureUploadDescription([Mine(4, 4, pixels)]).entryAt(
            0).layer(), 4)
    #  A list holding something else is refused before C++, and the
    #  description keeps what it had.
    several.setEntries([Entry(9, 0, pixels)])
    for wrong in ([Entry(), 3], [pixels], [None]):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        several.setEntries(wrong)
      with self.assertRaises(TypeException, msg=repr(wrong)):
        QRhiTextureUploadDescription(wrong)
    self.assertEqual(several.entryCount(), 1)
    self.assertEqual(several.entryAt(0).layer(), 9)
    for wrong in (None, (Entry(),), 3, pixels):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        several.setEntries(wrong)
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        QRhiTextureUploadDescription(wrong)
    with self.assertRaises(DispatchException):
      several.entryAt('0')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A copy between textures  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_copy_description(self) -> None:
    """A copy description stands for the whole of the first level at
    first, and each function that sets a member is answered by the one
    that reads it."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QPoint, QSize
    from cutienator.QtGui import QRhiTextureCopyDescription
    desc = QRhiTextureCopyDescription()
    self.assertTrue(desc.pixelSize().isEmpty())
    self.assertEqual(
        (desc.sourceLayer(), desc.sourceLevel(), desc.destinationLayer(),
         desc.destinationLevel()), (0, 0, 0, 0))
    self.assertEqual(desc.sourceTopLeft().x(), 0)
    self.assertEqual(desc.destinationTopLeft().y(), 0)
    desc.setPixelSize(QSize(2, 3))
    desc.setSourceLayer(1)
    desc.setSourceLevel(2)
    desc.setSourceTopLeft(QPoint(3, 4))
    desc.setDestinationLayer(5)
    desc.setDestinationLevel(6)
    desc.setDestinationTopLeft(QPoint(7, 8))
    self.assertEqual(desc.pixelSize().width(), 2)
    self.assertEqual(desc.pixelSize().height(), 3)
    self.assertEqual(
        (desc.sourceLayer(), desc.sourceLevel(), desc.destinationLayer(),
         desc.destinationLevel()), (1, 2, 5, 6))
    self.assertEqual(desc.sourceTopLeft().x(), 3)
    self.assertEqual(desc.sourceTopLeft().y(), 4)
    self.assertEqual(desc.destinationTopLeft().x(), 7)
    self.assertEqual(desc.destinationTopLeft().y(), 8)
    with self.assertRaises(DispatchException):
      QRhiTextureCopyDescription(1)
    for name, wrong in (('setPixelSize', (1, 2)), ('setSourceLayer', 'a'),
                        ('setSourceLevel', None),
                        ('setSourceTopLeft', QSize(1, 1)),
                        ('setDestinationLayer', 1.5),
                        ('setDestinationLevel', 'b'),
                        ('setDestinationTopLeft', 4)):
      with self.assertRaises(DispatchException, msg=name):
        getattr(desc, name)(wrong)
    with self.assertRaises(OverflowError):
      desc.setSourceLayer(2 ** 40)
    self.assertEqual(desc.sourceLayer(), 1)

  def test_copies_are_their_own(self) -> None:
    """A copy of each of the four is a C++ object of its own, and two
    objects are equal only when they are the same: Qt has no '==' for
    them."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTextureCopyDescription
    from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
    from cutienator.QtGui import QRhiTextureUploadDescription
    from cutienator.QtGui import QRhiTextureUploadEntry
    pixels = QRhiTextureSubresourceUploadDescription(b'abcd')
    pixels.setDataStride(8)
    entry = QRhiTextureUploadEntry(1, 2, pixels)
    upload = QRhiTextureUploadDescription([entry, entry])
    desc = QRhiTextureCopyDescription()
    desc.setPixelSize(QSize(2, 3))
    read = (
      lambda one: (one.dataStride(), bytes(one.data().data())),
      lambda one: (one.layer(), one.level()),
      lambda one: one.entryCount(),
      lambda one: one.pixelSize().width(),
    )
    for first, how in zip((pixels, entry, upload, desc), read):
      cls = type(first)
      for second in (copy.copy(first), copy.deepcopy(first), cls(first)):
        self.assertIsInstance(second, cls)
        self.assertIsNot(second, first)
        self.assertEqual(how(second), how(first), cls.__name__)
        self.assertFalse(second == first)
        self.assertTrue(second != first)
      self.assertTrue(first == first)
      self.assertEqual(hash(first), hash(first))
    #  A copy does not follow the one it was made of.
    second = copy.copy(pixels)
    second.setDataStride(1)
    self.assertEqual(pixels.dataStride(), 8)
    second = copy.copy(entry)
    second.setLayer(9)
    self.assertEqual(entry.layer(), 1)
    second = copy.copy(upload)
    second.setEntries([])
    self.assertEqual(upload.entryCount(), 2)
    second = copy.copy(desc)
    second.setPixelSize(QSize(9, 9))
    self.assertEqual(desc.pixelSize().width(), 2)
    del second, pixels, entry, upload, desc
    gc.collect()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Inside a frame   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _createScene(seen: List[Any]) -> Any:
    """A render control with its window and, in the window, an item of
    64 by 48 whose renderer is of a class of Python. In each frame it
    uploads pixels into a texture of its own, a whole level and a part
    of it, and copies a part of that texture into the one the item is
    drawn into. It notes what happened into 'seen'. Gives the control,
    the window and what is kept by name: the item, its renderer and the
    texture."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QPoint, QSize
    from cutienator.QtGui import QColor, QImage, QRhiTexture
    from cutienator.QtGui import QRhiTextureCopyDescription
    from cutienator.QtGui import QRhiTextureSubresourceUploadDescription
    from cutienator.QtGui import QRhiTextureUploadDescription
    from cutienator.QtGui import QRhiTextureUploadEntry
    from cutienator.QtQuick import QQuickRenderControl, QQuickRhiItem
    from cutienator.QtQuick import QQuickRhiItemRenderer, QQuickWindow
    Pixels = QRhiTextureSubresourceUploadDescription
    kept = dict()

    class Renderer(QQuickRhiItemRenderer):
      """Uploads and copies in each frame Qt has it draw."""

      def initialize(self, cb: Any) -> None:
        """Makes the texture the pixels go to."""
        source = self.rhi().newTexture(
            QRhiTexture.Format.RGBA8, QSize(8, 8), 1,
            QRhiTexture.Flag.UsedAsTransferSource)
        kept['source'] = source
        seen.append(('initialize', source.create()))

      def synchronize(self, item: Any) -> None:
        """Nothing to take from the item."""

      def render(self, cb: Any) -> None:
        """Uploads 8 by 8 pixels of bytes, 2 by 2 of them anew, a
        QImage over a corner, and copies 4 by 4 of them."""
        source = kept['source']
        batch = self.rhi().nextResourceUpdateBatch()
        whole = Pixels(bytes(range(256)))
        batch.uploadTexture(
            source,
            QRhiTextureUploadDescription(QRhiTextureUploadEntry(
                0, 0, whole)))
        part = Pixels(b'\xff\x00\x00\xff' * 4)
        part.setSourceSize(QSize(2, 2))
        part.setDestinationTopLeft(QPoint(6, 6))
        image = QImage(2, 2, QImage.Format.Format_RGBA8888)
        image.fill(QColor(0, 255, 0))
        batch.uploadTexture(source, QRhiTextureUploadDescription([
            QRhiTextureUploadEntry(0, 0, part),
            QRhiTextureUploadEntry(0, 0, Pixels(image))]))
        desc = QRhiTextureCopyDescription()
        desc.setPixelSize(QSize(4, 4))
        desc.setSourceTopLeft(QPoint(4, 4))
        desc.setDestinationTopLeft(QPoint(10, 5))
        batch.copyTexture(self.colorTexture(), source, desc)
        refused = []
        for name, wrong in (
            ('uploadTexture', (source, desc)),
            ('uploadTexture', (source, None)),
            ('uploadTexture', (None, QRhiTextureUploadDescription())),
            ('copyTexture', (source, source, None)),
            ('copyTexture', (source, source, whole)),
            ('copyTexture', (source, desc))):
          try:
            getattr(batch, name)(*wrong)
          except DispatchException:
            refused.append(name)
        cb.resourceUpdate(batch)
        seen.append(('render', refused))

    class Item(QQuickRhiItem):
      """An item whose renderer is a Renderer."""

      def createRenderer(self) -> Any:
        """A new renderer, kept, as Qt owns it from here on."""
        kept['renderer'] = Renderer()
        return kept['renderer']

    control = QQuickRenderControl()
    window = QQuickWindow(control)
    window.resize(64, 48)
    item = Item()
    item.setParentItem(window.contentItem())
    item.setWidth(64)
    item.setHeight(48)
    kept['item'] = item
    return control, window, kept

  @staticmethod
  def _drawFrame(control: Any) -> None:
    """Has the render control draw one frame."""
    control.polishItems()
    control.beginFrame()
    control.sync()
    control.render()
    control.endFrame()

  def test_a_frame_uploads_and_copies(self) -> None:
    """Inside a frame of Qt Quick a renderer of a class of Python hands
    a batch uploads by descriptions and a copy by a description, and Qt
    takes the batch; what is no description is refused."""
    from cutienator.QtQuick import QQuickRenderTarget
    seen = []
    control, window, kept = self._createScene(seen)
    self.assertTrue(control.initialize())
    self._drawFrame(control)
    self.assertEqual(seen, [('initialize', True)])
    window.setRenderTarget(QQuickRenderTarget.fromRhiRenderTarget(
        kept['renderer'].renderTarget()))
    del seen[:]
    self._drawFrame(control)
    self.assertEqual(seen, [('render', [
        'uploadTexture', 'uploadTexture', 'uploadTexture', 'copyTexture',
        'copyTexture', 'copyTexture'])])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The numbers of a layout  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_numbers_of_a_layout(self) -> None:
    """'serializeLayoutDescription' gives four numbers for each binding
    of a list: the binding point, the stages, the type and the size of
    the array; the numbers an object made with these bindings gives."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QList, QSize
    from cutienator.QtGui import QRhi, QRhiBuffer, QRhiSampler
    from cutienator.QtGui import QRhiShaderResourceBinding, QRhiTexture
    Binding = QRhiShaderResourceBinding
    stage = Binding.StageFlag
    self.assertEqual(Binding.LAYOUT_DESC_ENTRIES_PER_BINDING, 4)
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    uniform = rhi.newBuffer(
        QRhiBuffer.Type.Dynamic, QRhiBuffer.UsageFlag.UniformBuffer, 64)
    texture = rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(8, 8))
    nearest = QRhiSampler.Filter.Nearest
    repeat = QRhiSampler.AddressMode.Repeat
    sampler = rhi.newSampler(nearest, nearest, nearest, repeat, repeat)
    both = stage.VertexStage | stage.FragmentStage
    made = [
      Binding.uniformBuffer(0, both, uniform),
      Binding.sampledTexture(1, stage.FragmentStage, texture, sampler),
      Binding.sampledTextures(
          4, stage.FragmentStage, [(texture, sampler)] * 3),
    ]
    numbers = Binding.serializeLayoutDescription(made)
    self.assertIsInstance(numbers, QList['quint32'])
    self.assertEqual(
        [*numbers], [0, 17, 0, 1, 1, 16, 1, 1, 4, 16, 1, 3])
    self.assertEqual(
        len(numbers), len(made) * Binding.LAYOUT_DESC_ENTRIES_PER_BINDING)
    #  The numbers of an object made with these bindings.
    bindings = rhi.newShaderResourceBindings()
    bindings.setBindings(made)
    self.assertTrue(bindings.create())
    self.assertEqual([*bindings.serializedLayoutDescription()], [*numbers])
    #  Another buffer at the same place is the same layout; another
    #  order is not.
    other = rhi.newBuffer(
        QRhiBuffer.Type.Dynamic, QRhiBuffer.UsageFlag.UniformBuffer, 16)
    twin = [Binding.uniformBuffer(0, both, other), made[1], made[2]]
    self.assertTrue(twin[0].isLayoutCompatible(made[0]))
    self.assertEqual(
        [*Binding.serializeLayoutDescription(twin)], [*numbers])
    self.assertNotEqual(
        [*Binding.serializeLayoutDescription(made[::-1])], [*numbers])
    self.assertEqual([*Binding.serializeLayoutDescription([])], [])
    self.assertEqual(
        [*Binding.serializeLayoutDescription([Binding()])], [0, 0, 0, 1])
    #  The list is read, and stays Python's own.
    self.assertTrue(made[0] == Binding.uniformBuffer(0, both, uniform))
    for wrong in ([Binding(), 1], [None], [uniform]):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        Binding.serializeLayoutDescription(wrong)
    for wrong in ((None,), ((Binding(),),), (), (made, made)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        Binding.serializeLayoutDescription(*wrong)
