"""
TestLedgerEldritchRhiStructs tests what was written by hand on
2026-12-15 so that a program hands a texture another library made to
Qt's rendering layer, reads what a texture and a buffer are to the
graphics API under it, and says in which format a texture is read and
written: the three structs Qt writes inside QRhiTexture and QRhiBuffer,
'NativeTexture', 'ViewFormat' and 'NativeBuffer', each a class inside
the cute class with Qt's data members as attributes, and the seven
functions that give or take them. They run against the real target
files, on a QRhi of the Null backend, which draws nothing and needs no
graphics card.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import json
import os
import re
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  The stem of a class file, and the stems of the ritual files whose
#  rituals it names.
_FILES = (
  ('_q_rhi_texture', (
      'q_rhi_texture', 'q_rhi_texture__native_texture',
      'q_rhi_texture__view_format')),
  ('_q_rhi_buffer', ('q_rhi_buffer', 'q_rhi_buffer__native_buffer')),
)

#  The seven rituals of the functions that give or take a struct, each
#  with the stem of its ritual file.
_FUNCTIONS = (
  ('q_rhi_texture', 'ritual_cute_rhi_texture_native_texture'),
  ('q_rhi_texture', 'ritual_cute_rhi_texture_create_from'),
  ('q_rhi_texture', 'ritual_cute_rhi_texture_read_view_format'),
  ('q_rhi_texture', 'ritual_cute_rhi_texture_set_read_view_format'),
  ('q_rhi_texture', 'ritual_cute_rhi_texture_write_view_format'),
  ('q_rhi_texture', 'ritual_cute_rhi_texture_set_write_view_format'),
  ('q_rhi_buffer', 'ritual_cute_rhi_buffer_native_buffer'),
)

#  The class each struct is written in, and its name.
_STRUCTS = (
  ('QRhiTexture', 'NativeTexture'),
  ('QRhiTexture', 'ViewFormat'),
  ('QRhiBuffer', 'NativeBuffer'),
)


def _app() -> Any:
  """Gives the QApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtWidgets import QApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QApplication(sys.argv[:1])
  return found


class TestLedgerEldritchRhiStructs(BaseTest):
  """The structs inside a texture and a buffer, given and taken."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = _app()

  @staticmethod
  def _createRhi() -> Any:
    """A QRhi of the Null backend, which Python owns."""
    from cutienator.QtGui import QRhi
    return QRhi.create(QRhi.Implementation.Null, None)

  @staticmethod
  def _createTexture(rhi: Any) -> Any:
    """A texture of 16 by 8 pixels, not yet created."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    return rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(16, 8))

  @staticmethod
  def _structs() -> list:
    """The three classes inside a class."""
    import cutienator.QtGui as QtGui
    return [getattr(getattr(QtGui, outer), name) for outer, name in _STRUCTS]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_three_structs_are_classes_inside_their_class(self) -> None:
    """A program makes a NativeTexture, a ViewFormat and a NativeBuffer,
    though it cannot make the texture or the buffer they are written in;
    each goes by Qt's name for it, and a signature that waits for one by
    that name gets it."""
    import cutienator.QtGui as QtGui
    from cutienator.cute import CuteMixin, EldritchError
    for outerName, name in _STRUCTS:
      outer = getattr(QtGui, outerName)
      with self.assertRaises(EldritchError, msg=outerName):
        outer()
      cls = getattr(outer, name)
      self.assertTrue(issubclass(cls, CuteMixin), name)
      self.assertFalse(issubclass(cls, outer), name)
      self.assertEqual(cls.__qt_class__, '%s::%s' % (outerName, name))
      self.assertEqual(cls.__qualname__, '%s.%s' % (outerName, name))
      self.assertIsInstance(cls(), cls, name)
      self.assertIsNot(cls(), cls(), name)
      self.assertIs(outer.WAIT['%s.%s' % (outerName, name)], cls, name)

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the two class files name is in a sigil file of its
    class, and every sigil there is named by the class file; the seven
    rituals of the functions are written in their ritual files."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    folder = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    count = 0
    for classStem, ritualStems in _FILES:
      path = os.path.join(package, 'QtGui', '%s.py' % classStem)
      with open(path) as file:
        named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
      sigils = set()
      for ritualStem in ritualStems:
        with open(os.path.join(folder, '%s.json' % ritualStem)) as file:
          own = set(json.load(file)['sigils'])
        self.assertTrue(own, ritualStem)
        self.assertFalse(own & sigils, ritualStem)
        sigils |= own
      self.assertEqual(named, sigils, classStem)
      count += len(named)
    #  23 and twice 7 for the texture, 11 and 7 for the buffer.
    self.assertGreaterEqual(count, 55)
    for ritualStem, ritual in _FUNCTIONS:
      with open(os.path.join(folder, '%s.cpp' % ritualStem)) as file:
        self.assertIn('%s(' % ritual, file.read(), ritual)
      with open(os.path.join(folder, '%s.json' % ritualStem)) as file:
        self.assertIn(ritual, json.load(file)['sigils'], ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The data members   # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_native_texture_holds_two_numbers(self) -> None:
    """One just made holds 0 and 0; 'object' takes every whole number
    from 0 to 2 ** 64 - 1 and 'layout' a number below 0 as well; what is
    no whole number is refused before C++, and a number the member
    cannot hold is refused too, the member staying as it was."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtGui import QRhiTexture
    native = QRhiTexture.NativeTexture()
    self.assertEqual((native.object, native.layout), (0, 0))
    native.object = 5
    native.layout = 7
    self.assertEqual((native.object, native.layout), (5, 7))
    native.object = 2 ** 64 - 1
    native.layout = -5
    self.assertEqual((native.object, native.layout), (2 ** 64 - 1, -5))
    for wrong in ('a', None, 1.5, [1], QRhiTexture.Format.RGBA8):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        native.object = wrong
      with self.assertRaises(TypeException, msg=repr(wrong)):
        native.layout = wrong
    for wrong in (-1, 2 ** 64):
      with self.assertRaises(OverflowError, msg=repr(wrong)):
        native.object = wrong
    for wrong in (2 ** 32, -2 ** 31 - 1):
      with self.assertRaises(OverflowError, msg=repr(wrong)):
        native.layout = wrong
    self.assertEqual((native.object, native.layout), (2 ** 64 - 1, -5))
    with self.assertRaises(AttributeError):
      native.nothing

  def test_a_view_format_holds_a_format_and_a_flag(self) -> None:
    """One just made holds 'Format.UnknownFormat' and False; 'format'
    takes a member of 'QRhiTexture.Format' and gives that member back,
    'srgb' a bool; a number, a name and None are refused before C++."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtGui import QRhiTexture
    Format = QRhiTexture.Format
    view = QRhiTexture.ViewFormat()
    self.assertIs(view.format, Format.UnknownFormat)
    self.assertIs(view.srgb, False)
    view.format = Format.RGBA8
    view.srgb = True
    self.assertIs(view.format, Format.RGBA8)
    self.assertIs(view.srgb, True)
    view.format = Format.ASTC_12x12
    self.assertIs(view.format, Format.ASTC_12x12)
    for wrong in (1, 'RGBA8', None, 1.5, QRhiTexture.Flag.sRGB):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        view.format = wrong
    for wrong in (1, 0, 'True', None, Format.RGBA8):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        view.srgb = wrong
    self.assertIs(view.format, Format.ASTC_12x12)
    self.assertIs(view.srgb, True)

  def test_a_native_buffer_holds_three_addresses(self) -> None:
    """One just made holds no address and the count 0; 'objects' gives a
    tuple of three and takes a tuple or a list of three, each an address
    or None, 0 reading as None; another count, what is no address and a
    number out of range are refused, and nothing is written then."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtGui import QRhiBuffer
    native = QRhiBuffer.NativeBuffer()
    self.assertEqual(native.objects, (None, None, None))
    self.assertEqual(native.slotCount, 0)
    native.objects = (1, None, 3)
    native.slotCount = 2
    self.assertEqual(native.objects, (1, None, 3))
    self.assertIsInstance(native.objects, tuple)
    self.assertEqual(native.slotCount, 2)
    native.objects = [4096, 2 ** 64 - 1, 0]
    self.assertEqual(native.objects, (4096, 2 ** 64 - 1, None))
    for wrong in ((1, 2), (1, 2, 3, 4), [], ()):
      with self.assertRaises(ValueError, msg=repr(wrong)):
        native.objects = wrong
    for wrong in (5, None, 'abc', {1, 2, 3}, (1, 'a', 3), [1, 2, 2.5]):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        native.objects = wrong
    for wrong in ((7, 8, -1), (7, 2 ** 64, 8)):
      with self.assertRaises(OverflowError, msg=repr(wrong)):
        native.objects = wrong
    self.assertEqual(native.objects, (4096, 2 ** 64 - 1, None))
    for wrong in ('1', None, 1.5):
      with self.assertRaises(TypeException, msg=repr(wrong)):
        native.slotCount = wrong
    self.assertEqual(native.slotCount, 2)

  def test_copies_are_their_own(self) -> None:
    """Each of the three is copied by its class, by 'copy.copy' and by
    'copy.deepcopy' into an object of its own; two are equal where they
    are one object; anything else handed to the class is refused."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiTexture
    values = (
      ('object', 5, 9), ('srgb', True, False),
      ('objects', (1, 2, 3), (4, 5, 6)),
    )
    for cls, (name, first, second) in zip(self._structs(), values):
      one = cls()
      setattr(one, name, first)
      copies = (cls(one), copy.copy(one), copy.deepcopy(one))
      setattr(one, name, second)
      for other in copies:
        self.assertIs(type(other), cls)
        self.assertEqual(getattr(other, name), first, cls.__name__)
        self.assertNotEqual(other, one)
      self.assertEqual(getattr(one, name), second)
      self.assertEqual(one, one)
      self.assertEqual(hash(one), hash(one))
      for wrong in (5, None, 'a', QRhiTexture.Format.RGBA8):
        with self.assertRaises(DispatchException, msg=cls.__name__):
          cls(wrong)
    for cls, other in zip(self._structs(), reversed(self._structs())):
      if cls is not other:
        with self.assertRaises(DispatchException, msg=cls.__name__):
          cls(other())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A texture  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_texture_gives_and_takes_its_view_formats(self) -> None:
    """A texture just made reads and writes in its own format; what
    'setReadViewFormat' and 'setWriteViewFormat' are handed is kept as a
    copy, apart for the two, and through 'create()'; 'readViewFormat'
    and 'writeViewFormat' give a copy each time."""
    from cutienator.QtGui import QRhi, QRhiTexture
    Format = QRhiTexture.Format
    rhi = self._createRhi()
    self.assertTrue(rhi.isFeatureSupported(QRhi.Feature.TextureViewFormat))
    texture = self._createTexture(rhi)
    for given in (texture.readViewFormat(), texture.writeViewFormat()):
      self.assertIsInstance(given, QRhiTexture.ViewFormat)
      self.assertIs(given.format, Format.UnknownFormat)
      self.assertIs(given.srgb, False)
    read = QRhiTexture.ViewFormat()
    read.format = Format.RGBA8
    read.srgb = True
    self.assertIsNone(texture.setReadViewFormat(read))
    self.assertIs(texture.writeViewFormat().format, Format.UnknownFormat)
    write = QRhiTexture.ViewFormat()
    write.format = Format.BGRA8
    self.assertIsNone(texture.setWriteViewFormat(write))
    read.srgb = False
    write.format = Format.R8
    self.assertTrue(texture.create())
    given = texture.readViewFormat()
    self.assertIsNot(given, read)
    self.assertIsNot(given, texture.readViewFormat())
    self.assertIs(given.format, Format.RGBA8)
    self.assertIs(given.srgb, True)
    given.format = Format.R16
    self.assertIs(texture.readViewFormat().format, Format.RGBA8)
    self.assertIs(texture.writeViewFormat().format, Format.BGRA8)
    self.assertIs(texture.writeViewFormat().srgb, False)
    texture.setWriteViewFormat(texture.readViewFormat())
    self.assertIs(texture.writeViewFormat().format, Format.RGBA8)
    self.assertIs(texture.writeViewFormat().srgb, True)

  def test_a_view_format_alone_is_taken(self) -> None:
    """The two setters refuse None, a format alone, another struct and
    nothing at all, and the texture keeps what it had."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiTexture
    rhi = self._createRhi()
    texture = self._createTexture(rhi)
    view = QRhiTexture.ViewFormat()
    view.format = QRhiTexture.Format.RGBA8
    texture.setReadViewFormat(view)
    texture.setWriteViewFormat(view)
    wrongs = (
      (None,), (QRhiTexture.Format.BGRA8,), (QRhiTexture.NativeTexture(),),
      (1,), (), (view, view),
    )
    for setter in (texture.setReadViewFormat, texture.setWriteViewFormat):
      for wrong in wrongs:
        with self.assertRaises(DispatchException, msg=repr(wrong)):
          setter(*wrong)
    self.assertIs(texture.readViewFormat().format, QRhiTexture.Format.RGBA8)
    self.assertIs(texture.writeViewFormat().format, QRhiTexture.Format.RGBA8)

  def test_a_texture_is_made_from_a_native_texture(self) -> None:
    """'createFrom' hands Qt a NativeTexture, and the backend takes it:
    True on the Null backend, where Qt's QRhiTexture itself would answer
    False. One of a class of Python built on NativeTexture is taken as
    well; anything else is refused before C++."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QRhiTexture

    class Mine(QRhiTexture.NativeTexture):
      """A NativeTexture of a class of Python."""

    rhi = self._createRhi()
    texture = self._createTexture(rhi)
    source = QRhiTexture.NativeTexture()
    source.object = 77
    source.layout = 3
    self.assertIs(texture.createFrom(source), True)
    self.assertEqual((source.object, source.layout), (77, 3))
    self.assertIs(texture.createFrom(source), True)
    mine = Mine()
    mine.object = 78
    self.assertIsInstance(mine, QRhiTexture.NativeTexture)
    self.assertIs(self._createTexture(rhi).createFrom(mine), True)
    wrongs = (
      (None,), (77,), (QRhiTexture.ViewFormat(),), (), (source, source),
    )
    for wrong in wrongs:
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        texture.createFrom(*wrong)

  def test_a_texture_gives_its_native_texture(self) -> None:
    """'nativeTexture' gives a new NativeTexture each time; on the Null
    backend, which has nothing on a graphics card, it holds 0 and 0,
    before and after 'create()' and after 'createFrom'."""
    from cutienator.QtGui import QRhiTexture
    rhi = self._createRhi()
    texture = self._createTexture(rhi)
    first = texture.nativeTexture()
    self.assertIs(type(first), QRhiTexture.NativeTexture)
    self.assertEqual((first.object, first.layout), (0, 0))
    self.assertTrue(texture.create())
    second = texture.nativeTexture()
    self.assertIsNot(second, first)
    self.assertEqual((second.object, second.layout), (0, 0))
    second.object = 5
    self.assertEqual(texture.nativeTexture().object, 0)
    source = QRhiTexture.NativeTexture()
    source.object = 77
    self.assertTrue(texture.createFrom(source))
    self.assertEqual(texture.nativeTexture().object, 0)
    with self.assertRaises(TypeError):
      texture.nativeTexture(1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A buffer   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_buffer_gives_its_native_buffer(self) -> None:
    """'nativeBuffer' gives a new NativeBuffer each time; on the Null
    backend, where nothing of a graphics API stands behind a buffer, it
    holds no address and the count 0, for each type of buffer."""
    from cutienator.QtGui import QRhiBuffer
    rhi = self._createRhi()
    for kind in QRhiBuffer.Type:
      buffer = rhi.newBuffer(kind, QRhiBuffer.UsageFlag.VertexBuffer, 64)
      self.assertTrue(buffer.create(), kind)
      first = buffer.nativeBuffer()
      self.assertIs(type(first), QRhiBuffer.NativeBuffer, kind)
      self.assertEqual(first.objects, (None, None, None), kind)
      self.assertEqual(first.slotCount, 0, kind)
      first.slotCount = 2
      second = buffer.nativeBuffer()
      self.assertIsNot(second, first)
      self.assertEqual(second.slotCount, 0, kind)
      with self.assertRaises(TypeError):
        buffer.nativeBuffer(1)
