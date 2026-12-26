"""
TestTexturesFilled fills textures of each shape by QOpenGLTexture: whole, a
layer, a face or a part of them, with pictures and with pressed ones, laid
out as a QOpenGLPixelTransferOptions says. By hand, as each has to be read
back: all of the texture is, so what lands beside its place shows as well.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import gc
import unittest
from typing import Any, List, Tuple

from cutienator.QtGui import QColor, QImage
from cutienator.QtOpenGL import QOpenGLPixelTransferOptions, QOpenGLTexture

from tests.open_gl import OpenGLTest

Kind = QOpenGLTexture
Shape, Face = Kind.Target, Kind.CubeMapFace
RGBA, BYTES = Kind.PixelFormat.RGBA, Kind.PixelType.UInt8
PRESSED = Kind.TextureFormat.R_ATI1N_UNorm


def ink(count: int, first: int = 1) -> bytes:
  """Gives bytes, none of which is zero and none that of its neighbours."""
  return bytes(1 + (first + at) % 251 for at in range(count))


class TestTexturesFilled(OpenGLTest):
  """Each way to fill a texture, read back by OpenGL 4.5."""

  def setUp(self) -> None:
    """A context with the functions that ask a texture by its name."""
    super().setUp()
    names = {each.name: each for each in self.versions}
    self.one = names.get('QOpenGLFunctions_4_5_Compatibility', None)
    if self.one is None:
      raise unittest.SkipTest('there is no OpenGL 4.5 here')
    self.assertTrue(self.one.context.makeCurrent(self.one.surface))
    while self.one.glGetError():
      pass

  def tearDown(self) -> None:
    """No call has left an error behind."""
    self.one.context.makeCurrent(self.one.surface)
    gc.collect()
    self.assertEqual(self.one.glGetError(), 0)
    super().tearDown()

  def make(self, shape: Shape, size: Tuple[int, ...], levels: int = 1,
           layers: int = 0, form: Any = Kind.TextureFormat.RGBA8_UNorm
           ) -> QOpenGLTexture:
    """Gives a texture with room, all of it zero."""
    one = Kind(shape)
    one.setFormat(form)
    one.setSize(*size)
    one.setMipLevels(levels)
    if layers:
      one.setLayers(layers)
    #  Else each filling of the first level fills the smaller ones too.
    one.setAutoMipMapGenerationEnabled(False)
    one.allocateStorage()
    self.assertTrue(one.isStorageAllocated())
    if form is not PRESSED:
      for level in range(levels):
        self.one.glClearTexImage(
            one.textureId(), level, 0x1908, 0x1401, None)
    return one

  def whole(self, one: QOpenGLTexture, size: Tuple[int, int, int],
            level: int = 0) -> bytes:
    """Gives all dots of a level, each layer and face behind the other."""
    room = bytearray(size[0] * size[1] * size[2] * 4)
    self.one.glPixelStorei(0x0D05, 1)
    self.one.glGetTextureImage(
        one.textureId(), level, 0x1908, 0x1401, len(room), room)
    return bytes(room)

  @staticmethod
  def placed(size: Tuple[int, int, int], start: Tuple[int, int, int],
             part: Tuple[int, int, int], data: bytes) -> bytes:
    """Gives what a level holds that was zero, once a part was filled."""
    room, given = bytearray(size[0] * size[1] * size[2] * 4), 0
    for z in range(start[2], start[2] + part[2]):
      for y in range(start[1], start[1] + part[1]):
        at = ((z * size[1] + y) * size[0] + start[0]) * 4
        room[at:at + part[0] * 4] = data[given:given + part[0] * 4]
        given += part[0] * 4
    return bytes(room)

  def test_whole_levels(self) -> None:
    """Fills a whole level: of a flat one, of a layer, and of faces."""
    flat = self.make(Shape.Target2D, (3, 2))
    flat.setData(RGBA, BYTES, ink(24))
    self.assertEqual(self.whole(flat, (3, 2, 1)), ink(24))
    #  A layer of several, at each level.
    rows = self.make(Shape.Target2DArray, (4, 4), 2, 3)
    rows.setData(0, 1, RGBA, BYTES, ink(64))
    rows.setData(1, 2, RGBA, BYTES, ink(16, 7))
    self.assertEqual(self.whole(rows, (4, 4, 3)), self.placed(
        (4, 4, 3), (0, 0, 1), (4, 4, 1), ink(64)))
    self.assertEqual(self.whole(rows, (2, 2, 3), 1), self.placed(
        (2, 2, 3), (0, 0, 2), (2, 2, 1), ink(16, 7)))
    #  A face of a cube, and one of a layer of cubes.
    cube = self.make(Shape.TargetCubeMap, (4, 4), 2)
    cube.setData(0, 0, Face.CubeMapNegativeY, RGBA, BYTES, ink(64))
    cube.setData(1, 0, Face.CubeMapPositiveZ, RGBA, BYTES, ink(16, 5))
    self.assertEqual(self.whole(cube, (4, 4, 6)), self.placed(
        (4, 4, 6), (0, 0, 3), (4, 4, 1), ink(64)))
    self.assertEqual(self.whole(cube, (2, 2, 6), 1), self.placed(
        (2, 2, 6), (0, 0, 4), (2, 2, 1), ink(16, 5)))
    cubes = self.make(Shape.TargetCubeMapArray, (4, 4), 2, 2)
    cubes.setData(0, 1, Face.CubeMapNegativeX, RGBA, BYTES, ink(64))
    self.assertEqual(self.whole(cubes, (4, 4, 12)), self.placed(
        (4, 4, 12), (0, 0, 7), (4, 4, 1), ink(64)))
    #  Several faces from one on: a layer is a face there, to OpenGL.
    cubes.setData(1, 0, 3, Face.CubeMapPositiveY, RGBA, BYTES, ink(48))
    self.assertEqual(self.whole(cubes, (2, 2, 12), 1), self.placed(
        (2, 2, 12), (0, 0, 2), (2, 2, 3), ink(48)))
    for given in ((0, 1, RGBA, BYTES), (0, 1, Face.CubeMapNegativeX, RGBA,
                                        BYTES), (RGBA, BYTES)):
      with self.assertRaises(ValueError):
        cubes.setData(*given, ink(63))

  def test_parts(self) -> None:
    """Fills a part of a level, by where it begins and how large it is."""
    #  No two numbers of a call are the same. Where there are layers Qt asks
    #  for a depth and where it begins all the same, and uses neither.
    deep = self.make(Shape.Target3D, (16, 16, 16), 2)
    deep.setData(0, 2, 3, 4, 5, 1, RGBA, BYTES, ink(80))
    self.assertEqual(self.whole(deep, (16, 16, 16)), self.placed(
        (16, 16, 16), (0, 2, 3), (4, 5, 1), ink(80)))
    deep.setData(4, 0, 2, 3, 6, 5, 1, RGBA, BYTES, ink(360, 9))
    self.assertEqual(self.whole(deep, (8, 8, 8), 1), self.placed(
        (8, 8, 8), (4, 0, 2), (3, 6, 5), ink(360, 9)))
    rows = self.make(Shape.Target2DArray, (64, 64), 3, 8)
    rows.setData(3, 4, 0, 5, 6, 1, 2, 7, RGBA, BYTES, ink(120))
    self.assertEqual(self.whole(rows, (16, 16, 8), 2), self.placed(
        (16, 16, 8), (3, 4, 7), (5, 6, 1), ink(120)))
    self.assertEqual(self.whole(rows, (64, 64, 8)), bytes(64 * 64 * 8 * 4))
    cubes = self.make(Shape.TargetCubeMapArray, (64, 64), 3, 8)
    cubes.setData(3, 4, 0, 5, 6, 1, 2, 7, Face.CubeMapNegativeZ, RGBA, BYTES,
                  ink(120))
    self.assertEqual(self.whole(cubes, (16, 16, 48), 2), self.placed(
        (16, 16, 48), (3, 4, 47), (5, 6, 1), ink(120)))
    self.one.glClearTexImage(cubes.textureId(), 2, 0x1908, 0x1401, None)
    cubes.setData(3, 4, 0, 8, 6, 1, 2, 7, Face.CubeMapNegativeX, 5, RGBA,
                  BYTES, ink(960))
    self.assertEqual(self.whole(cubes, (16, 16, 48), 2), self.placed(
        (16, 16, 48), (3, 4, 43), (8, 6, 5), ink(960)))
    with self.assertRaises(ValueError):
      cubes.setData(3, 4, 0, 8, 6, 1, 2, 7, Face.CubeMapNegativeX, 5, RGBA,
                    BYTES, ink(959))

  def pressed(self, one: QOpenGLTexture, blocks: int, level: int = 0
              ) -> List[bytes]:
    """Gives the blocks of a level, eight bytes for four by four dots."""
    room = bytearray(blocks * 8)
    self.one.glGetCompressedTextureImage(
        one.textureId(), level, len(room), room)
    return [bytes(room[at:at + 8]) for at in range(0, len(room), 8)]

  def test_pressed(self) -> None:
    """Fills textures with pictures that are pressed already."""
    flat = self.make(Shape.Target2D, (8, 4), form=PRESSED)
    flat.setCompressedData(16, ink(16))
    self.assertEqual(self.pressed(flat, 2), [ink(8), ink(8, 9)])
    flat = self.make(Shape.Target2D, (8, 8), 2, form=PRESSED)
    flat.setCompressedData(0, 32, bytes(32))
    flat.setCompressedData(1, 8, ink(8, 3))
    self.assertEqual(self.pressed(flat, 1, 1), [ink(8, 3)])
    self.assertEqual(self.pressed(flat, 4), [bytes(8)] * 4)
    rows = self.make(Shape.Target2DArray, (4, 4), 1, 3, PRESSED)
    for layer in (2, 0, 1):
      rows.setCompressedData(0, layer, 8, ink(8, 20 * layer))
    self.assertEqual(
        self.pressed(rows, 3), [ink(8, 0), ink(8, 20), ink(8, 40)])
    cube = self.make(Shape.TargetCubeMap, (4, 4), form=PRESSED)
    faces = (Face.CubeMapNegativeZ, Face.CubeMapPositiveX,
             Face.CubeMapPositiveZ, Face.CubeMapNegativeX,
             Face.CubeMapNegativeY, Face.CubeMapPositiveY)
    for face in faces:
      cube.setCompressedData(0, 0, face, 8, ink(8, face.value % 251))
    self.assertEqual(self.pressed(cube, 6), [
        ink(8, (0x8515 + at) % 251) for at in range(6)])
    cubes = self.make(Shape.TargetCubeMapArray, (4, 4), 1, 2, PRESSED)
    cubes.setCompressedData(
        0, 0, 12, Face.CubeMapPositiveX, 96, bytes(96))
    cubes.setCompressedData(0, 1, Face.CubeMapNegativeX, 8, ink(8))
    cubes.setCompressedData(
        0, 1, 2, Face.CubeMapNegativeY, 16, ink(16, 50))
    self.assertEqual(self.pressed(cubes, 12), [
        *[bytes(8)] * 7, ink(8), bytes(8), ink(8, 50), ink(8, 58), bytes(8)])
    with self.assertRaises(ValueError):
      cubes.setCompressedData(0, 1, Face.CubeMapNegativeX, 8, ink(7))

  def test_laid_out(self) -> None:
    """Takes a picture out of a larger one, as the options say."""
    options = QOpenGLPixelTransferOptions()
    options.setAlignment(1)
    options.setSkipImages(1)
    options.setSkipRows(2)
    options.setSkipPixels(3)
    options.setImageHeight(5)
    options.setRowLength(6)
    options.setLeastSignificantByteFirst(True)

    def held(one: QOpenGLPixelTransferOptions) -> Tuple[Any, ...]:
      """Gives all it says."""
      return (one.alignment(), one.skipImages(), one.skipRows(),
              one.skipPixels(), one.imageHeight(), one.rowLength(),
              one.isLeastSignificantBitFirst(), one.isSwapBytesEnabled())

    self.assertEqual(held(options), (1, 1, 2, 3, 5, 6, True, False))
    options.setLeastSignificantByteFirst(False)
    self.assertFalse(options.isLeastSignificantBitFirst())
    deep = self.make(Shape.Target3D, (4, 4, 4))
    data = ink(6 * 5 * 4 * 4)
    deep.setData(1, 1, 1, 2, 3, 2, RGBA, BYTES, data, options)
    wanted = b''.join(
        data[((image * 5 + row) * 6 + 3) * 4:][:8]
        for image in (1, 2) for row in (2, 3, 4))
    self.assertEqual(self.whole(deep, (4, 4, 4)), self.placed(
        (4, 4, 4), (1, 1, 1), (2, 3, 2), wanted))
    #  OpenGL is left as it was: rows that begin at each fourth byte, and
    #  nothing skipped.
    self.assertEqual(
        [self.one.wholes(name)[0] for name in (
            0x0CF5, 0x806D, 0x0CF3, 0x0CF4, 0x806E, 0x0CF2, 0x0CF1, 0x0CF0)],
        [4, 0, 0, 0, 0, 0, 0, 0])
    #  A copy keeps what it has, and two change what they say.
    other = QOpenGLPixelTransferOptions(options)
    self.assertNotEqual(other.uglySide.getAddress(),
                        options.uglySide.getAddress())
    self.assertEqual(held(other), (1, 1, 2, 3, 5, 6, False, False))
    options.setSkipRows(7)
    options.setSwapBytesEnabled(True)
    self.assertEqual(held(other), (1, 1, 2, 3, 5, 6, False, False))
    options.swap(other)
    self.assertEqual(held(options), (1, 1, 2, 3, 5, 6, False, False))
    self.assertEqual(held(other), (1, 1, 7, 3, 5, 6, False, True))

  def test_bytes_the_other_way_round(self) -> None:
    """Has OpenGL turn the two bytes of each number round."""
    flat = self.make(
        Shape.Target2D, (2, 1), form=Kind.TextureFormat.RGBA16_UNorm)
    data = array.array('H', (0x0102, 0x0304, 0x0506, 0x0708,
                             0x1112, 0x1314, 0x1516, 0x1718))
    turned = array.array('H', data)
    turned.byteswap()
    options = QOpenGLPixelTransferOptions()
    for isTurned, wanted in ((True, turned), (False, data)):
      options.setSwapBytesEnabled(isTurned)
      self.assertEqual(options.isSwapBytesEnabled(), isTurned)
      flat.setData(RGBA, Kind.PixelType.UInt16, data, options)
      room = array.array('H', [0] * 8)
      self.one.glGetTextureImage(
          flat.textureId(), 0, 0x1908, 0x1403, 16, room)
      self.assertEqual(room, wanted)

  def test_smaller_ones(self) -> None:
    """Has the smaller levels made, by asking for them and of an image."""
    grey = bytes((200, 100, 50, 255))
    one = self.make(Shape.Target2D, (4, 4), 3)
    self.assertTrue(
        Kind(Shape.Target2D).isAutoMipMapGenerationEnabled())
    self.assertFalse(one.isAutoMipMapGenerationEnabled())
    one.setData(RGBA, BYTES, grey * 16)
    self.assertEqual(self.whole(one, (2, 2, 1), 1), bytes(16))
    one.setAutoMipMapGenerationEnabled(True)
    self.assertTrue(one.isAutoMipMapGenerationEnabled())
    one.setData(RGBA, BYTES, grey * 16)
    self.assertEqual(self.whole(one, (2, 2, 1), 1), grey * 4)
    self.assertEqual(self.whole(one, (1, 1, 1), 2), grey)
    image = QImage(4, 2, QImage.Format.Format_RGB32)
    image.fill(QColor(10, 20, 30))
    image.setPixelColor(1, 0, QColor(40, 50, 60))
    first = bytes((10, 20, 30, 255))
    wanted = first + bytes((40, 50, 60, 255)) + first * 6
    for how, levels in ((Kind.MipMapGeneration.DontGenerateMipMaps, 1),
                        (Kind.MipMapGeneration.GenerateMipMaps, 3)):
      with self.subTest(levels=levels):
        made = Kind(Shape.Target2D)
        made.setData(image, how)
        self.assertEqual((made.width(), made.height(), made.mipLevels()),
                         (4, 2, levels))
        self.assertEqual(self.whole(made, (4, 2, 1)), wanted)
    self.assertEqual(self.whole(made, (2, 1, 1), 1)[4:], first)

  def ask(self, one: QOpenGLTexture, name: int, kind: str = 'i',
          count: int = 1) -> List[Any]:
    """Asks OpenGL for a setting of a texture."""
    return self.one.ask(kind, count, 'glGetTextureParameter%sv' % kind,
                        one.textureId(), name)

  def level(self, one: QOpenGLTexture, name: int) -> int:
    """Asks OpenGL for what the first level is like."""
    return self.one.ask('i', 1, 'glGetTextureLevelParameteriv',
                        one.textureId(), 0, name)[0]

  def test_layers_and_samples(self) -> None:
    """Sets how many layers there are, and how many samples of a dot."""
    rows = self.make(Shape.Target2DArray, (4, 4), 1, 5)
    self.assertEqual((rows.layers(), rows.faces()), (5, 1))
    self.assertEqual(self.level(rows, 0x8071), 5)
    cubes = self.make(Shape.TargetCubeMapArray, (4, 4), 1, 2)
    self.assertEqual((cubes.layers(), cubes.faces()), (2, 6))
    self.assertEqual(cubes.format(), Kind.TextureFormat.RGBA8_UNorm)
    for isFixed in (False, True):
      one = Kind(Shape.Target2DMultisample)
      one.setFormat(Kind.TextureFormat.RGB10A2)
      self.assertEqual(one.format(), Kind.TextureFormat.RGB10A2)
      one.setSize(4, 4)
      one.setSamples(4)
      one.setFixedSamplePositions(isFixed)
      self.assertEqual((one.samples(), one.isFixedSamplePositions()),
                       (4, isFixed))
      one.allocateStorage()
      self.assertEqual(
          [self.level(one, name) for name in (0x9106, 0x9107, 0x1003)],
          [4, int(isFixed), 0x906F])

  def test_bound(self) -> None:
    """Binds a texture, and lets it go."""
    one = self.make(Shape.Target2D, (2, 2))
    self.assertFalse(one.isBound())
    one.bind()
    self.assertTrue(one.isBound())
    kinds = Kind.BindingTarget
    self.assertEqual(
        Kind.boundTextureId(kinds.BindingTarget2D), one.textureId())
    self.assertEqual(Kind.boundTextureId(kinds.BindingTarget3D), 0)
    self.assertEqual(self.one.wholes(0x8069), [one.textureId()])
    one.release()
    self.assertFalse(one.isBound())
    self.assertEqual(Kind.boundTextureId(kinds.BindingTarget2D), 0)

  def test_settings(self) -> None:
    """Sets what a shader sees of a texture, and asks OpenGL for it."""
    one = self.make(Shape.Target2D, (8, 8), 4)
    #  Qt hands these on, and keeps the two it had: see 'mipBaseLevel'.
    one.setMipLevelRange(1, 2)
    self.assertEqual(self.ask(one, 0x813C) + self.ask(one, 0x813D), [1, 2])
    value, part = Kind.SwizzleValue, Kind.SwizzleComponent
    mask = (value.BlueValue, value.ZeroValue, value.AlphaValue,
            value.OneValue)
    one.setSwizzleMask(*mask)
    parts = (part.SwizzleRed, part.SwizzleGreen, part.SwizzleBlue,
             part.SwizzleAlpha)
    self.assertEqual(tuple(one.swizzleMask(each) for each in parts), mask)
    self.assertEqual(
        [self.ask(one, 0x8E42 + at)[0] for at in range(4)],
        [0x1905, 0, 0x1906, 1])
    if Kind.hasFeature(Kind.Feature.AnisotropicFiltering):
      one.setMaximumAnisotropy(4.0)
      self.assertEqual(one.maximumAnisotropy(), 4.0)
      self.assertEqual(self.ask(one, 0x84FE, 'f'), [4.0])
    one.setBorderColor(QColor(51, 102, 153, 204))
    self.assertEqual(one.borderColor(), QColor.fromRgbF(.2, .4, .6, .8))
    self.assertNear(self.ask(one, 0x1004, 'f', 4), [.2, .4, .6, .8], 'edge')
    #  Whole numbers are parts of the largest there is, to OpenGL alone.
    for given in ((1, 0, 0, 0), (0, 1, 0, 1), (0, 0, 1, 0)):
      one.setBorderColor(*given)
      self.assertEqual(
          one.borderColor(), QColor(*(255 * each for each in given)))
      self.assertNear(self.ask(one, 0x1004, 'f', 4), [0, 0, 0, 0], 'edge')
    one.setBorderColor(0, 2147483647, 0, 1)
    self.assertNear(self.ask(one, 0x1004, 'f', 4), [0, 1, 0, 0], 'edge')
    both = Kind(Shape.Target2D)
    both.setFormat(Kind.TextureFormat.D24S8)
    both.setSize(2, 2)
    both.allocateStorage()
    for mode, number in ((Kind.DepthStencilMode.StencilMode, 0x1901),
                         (Kind.DepthStencilMode.DepthMode, 0x1902)):
      both.setDepthStencilMode(mode)
      self.assertEqual(both.depthStencilMode(), mode)
      self.assertEqual(self.ask(both, 0x90EA), [number])
