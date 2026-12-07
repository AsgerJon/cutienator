"""
TestLedgerByHandQtGui1 tests the items of the ledger of QtGui written by
hand on 2026-12-07 (group qtgui-1): the stops of QGradient, as tuples;
the native resource binding map of QShader, as a dict of tuples, and its
list of QShader.SeparateToCombinedImageSamplerMapping; the font features
and variable axes of QTextCharFormat, as cute maps of QFont.Tag; and the
devices of QInputDevice, as a cute QList[QInputDevice]. They run against
the real target files. Where a check stands on a ritual the target files
here do not have yet (one written by hand on 2026-12-07), it is skipped,
saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


class _ByHandTest(BaseTest):
  """What the two classes of tests below share: the skip of a check that
  stands on a ritual the target files here do not have yet."""

  def _needs(self, *names: str) -> None:
    """Skips the test where the target file of QtGui here does not offer
    one of the rituals named."""
    from cutienator.occult import Rituals
    missing = Rituals.getMissing('QtGui')
    for name in names:
      if name in missing:
        self.skipTest('needs the target files of the next four horsemen '
                      'run: %s' % name)

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])


class TestLedgerByHandQtGui1(_ByHandTest):
  """The items of QtGui of group qtgui-1 that need no application."""

  #  QGradient.stops and QGradient.setStops

  def test_gradient_default_stops(self) -> None:
    """A gradient given no stops has Qt's two, black at 0 and white at
    1, as a list of tuples."""
    self._needs('ritual_cute_gradient_stops')
    from cutienator.QtGui import QColor, QLinearGradient
    stops = QLinearGradient().stops()
    self.assertIsInstance(stops, list)
    self.assertEqual(len(stops), 2)
    (first, black), (last, white) = stops
    self.assertEqual((first, last), (0.0, 1.0))
    self.assertIsInstance(first, float)
    self.assertIsInstance(black, QColor)
    self.assertEqual(black.name(), '#000000')
    self.assertEqual(white.name(), '#ffffff')

  def test_gradient_set_stops(self) -> None:
    """The stops set come back in order, a QColor made of what C++ makes
    one of, an int taken as a position."""
    self._needs(
        'ritual_cute_gradient_stops', 'ritual_cute_gradient_set_stops')
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QColor, QLinearGradient
    gradient = QLinearGradient()
    gradient.setStops((
        (0.0, QColor('#ff0000')), [0.25, Qt.GlobalColor.green],
        (1, '#0000ff'),
    ))
    stops = gradient.stops()
    self.assertEqual([one for one, _ in stops], [0.0, 0.25, 1.0])
    self.assertEqual(
        [color.name() for _, color in stops],
        ['#ff0000', '#00ff00', '#0000ff'])
    #  A generator is an iterable too.
    gradient.setStops((index / 4, QColor('#123456')) for index in range(5))
    self.assertEqual(
        [one for one, _ in gradient.stops()],
        [0.0, 0.25, 0.5, 0.75, 1.0])
    #  Refused, the gradient keeps its stops.
    with self.assertRaises(TypeError):
      gradient.setStops([(0.5, QColor()), (0.6, None)])
    self.assertEqual(len(gradient.stops()), 5)

  def test_gradient_stops_edges(self) -> None:
    """No stops give Qt's two again; a stop outside 0 to 1 is left out
    by Qt; the colors given back are copies."""
    self._needs(
        'ritual_cute_gradient_stops', 'ritual_cute_gradient_set_stops')
    from cutienator.QtGui import QColor, QRadialGradient
    gradient = QRadialGradient()
    gradient.setStops([(0.5, QColor('#ff0000'))])
    self.assertEqual(len(gradient.stops()), 1)
    gradient.setStops([])
    self.assertEqual([one for one, _ in gradient.stops()], [0.0, 1.0])
    gradient.setStops([(0.2, QColor('#ff0000')), (1.5, QColor('#0000ff'))])
    stops = gradient.stops()
    self.assertEqual([one for one, _ in stops], [0.2])
    stops[0][1].setRed(0)
    self.assertEqual(gradient.stops()[0][1].name(), '#ff0000')

  def test_gradient_set_stops_refused(self) -> None:
    """What C++ takes for no stops is refused before C++."""
    from cutienator.QtGui import QColor, QLinearGradient
    gradient = QLinearGradient()
    for bad in (5, None, [0.5], ['ab'], [(0.5,)], [(0.5, QColor(), 1)],
                [(True, QColor())], [('0.5', QColor())],
                [(0.5, object())], [(0.5, None)]):
      with self.assertRaises(TypeError):
        gradient.setStops(bad)

  #  QShader.nativeResourceBindingMap and QShader.setResourceBindingMap

  def _shaderKey(self) -> Any:
    """A key of a SPIR-V shader of version 100."""
    from cutienator.QtGui import QShader, QShaderKey, QShaderVersion
    return QShaderKey(QShader.Source.SpirvShader, QShaderVersion(100))

  def test_shader_binding_map(self) -> None:
    """The map set comes back as a dict of tuples, edge numbers of Qt's
    'int' included; removed, it is empty."""
    self._needs(
        'ritual_cute_shader_native_resource_binding_map',
        'ritual_cute_shader_set_resource_binding_map')
    from cutienator.QtGui import QShader
    shader, key = QShader(), self._shaderKey()
    self.assertEqual(shader.nativeResourceBindingMap(key), {})
    shader.setResourceBindingMap(key, {3: (4, 5), 0: [1, -1]})
    found = shader.nativeResourceBindingMap(key)
    self.assertEqual(found, {0: (1, -1), 3: (4, 5)})
    self.assertEqual([*found], [0, 3])
    shader.setResourceBindingMap(
        key, {-2 ** 31: (2 ** 31 - 1, 0), 2 ** 31 - 1: (-2 ** 31, -1)})
    self.assertEqual(
        shader.nativeResourceBindingMap(key),
        {-2 ** 31: (2 ** 31 - 1, 0), 2 ** 31 - 1: (-2 ** 31, -1)})
    #  Another key has no map.
    from cutienator.QtGui import QShaderKey, QShaderVersion
    other = QShaderKey(QShader.Source.GlslShader, QShaderVersion(330))
    self.assertEqual(shader.nativeResourceBindingMap(other), {})
    shader.removeResourceBindingMap(key)
    self.assertEqual(shader.nativeResourceBindingMap(key), {})

  def test_shader_binding_map_refused(self) -> None:
    """What Qt's 'int' does not hold, and what is no map of pairs, is
    refused before C++."""
    from cutienator.QtGui import QShader
    shader, key = QShader(), self._shaderKey()
    with self.assertRaises(TypeException):
      shader.setResourceBindingMap(key, [(0, (1, 2))])
    with self.assertRaises(TypeException):
      shader.setResourceBindingMap('key', {0: (1, 2)})
    for bad in ({0: (1,)}, {0: 'ab'}, {0: 7}, {True: (1, 2)},
                {0: (1.0, 2)}, {'0': (1, 2)}):
      with self.assertRaises(TypeError):
        shader.setResourceBindingMap(key, bad)
    for bad in ({0: (2 ** 31, 0)}, {-2 ** 31 - 1: (0, 0)}):
      with self.assertRaises(OverflowError):
        shader.setResourceBindingMap(key, bad)

  #  QShader.separateToCombinedImageSamplerMappingList and its setter

  def _mapping(self, name: bytes, texture: int, sampler: int) -> Any:
    """One QShader.SeparateToCombinedImageSamplerMapping."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShader
    mapping = QShader.SeparateToCombinedImageSamplerMapping()
    mapping.combinedSamplerName = QByteArray(name)
    mapping.textureBinding = texture
    mapping.samplerBinding = sampler
    return mapping

  def test_shader_sampler_mapping_list(self) -> None:
    """The list set, of Python or cute, comes back as the cute list,
    each element a copy."""
    self._needs(
        'ritual_cute_list_make_SeparateToCombinedImageSamplerMapping',
        'ritual_cute_list_size_SeparateToCombinedImageSamplerMapping')
    from cutienator.QtCore import QList
    from cutienator.QtGui import QShader
    kind = QList[QShader.SeparateToCombinedImageSamplerMapping]
    shader, key = QShader(), self._shaderKey()
    empty = shader.separateToCombinedImageSamplerMappingList(key)
    self.assertIsInstance(empty, kind)
    self.assertEqual(len(empty), 0)
    shader.setSeparateToCombinedImageSamplerMappingList(
        key, [self._mapping(b'tex_samp', 1, 2),
              self._mapping(b'other', 3, -1)])
    found = shader.separateToCombinedImageSamplerMappingList(key)
    self.assertIsInstance(found, kind)
    self.assertEqual(len(found), 2)
    self.assertEqual(bytes(found[0].combinedSamplerName), b'tex_samp')
    self.assertEqual(
        [(one.textureBinding, one.samplerBinding) for one in found],
        [(1, 2), (3, -1)])
    shader.setSeparateToCombinedImageSamplerMappingList(
        key, kind([self._mapping(b'x', 7, 8)]))
    found = shader.separateToCombinedImageSamplerMappingList(key)
    self.assertEqual([one.textureBinding for one in found], [7])
    shader.removeSeparateToCombinedImageSamplerMappingList(key)
    self.assertEqual(
        len(shader.separateToCombinedImageSamplerMappingList(key)), 0)

  def test_shader_sampler_mapping_list_refused(self) -> None:
    """What is no list of mappings, and a key that is no QShaderKey, are
    refused before C++."""
    from cutienator.QtGui import QShader
    shader, key = QShader(), self._shaderKey()
    for bad in (5, [1], [None], 'ab'):
      with self.assertRaises(TypeException):
        shader.setSeparateToCombinedImageSamplerMappingList(key, bad)
    with self.assertRaises(TypeException):
      shader.setSeparateToCombinedImageSamplerMappingList(5, [])

  #  QTextCharFormat.fontFeatures and fontVariableAxes, and their setters

  def test_text_char_format_font_features(self) -> None:
    """The features set, as pairs or as the cute map, come back as the
    cute map, the largest 'quint32' included."""
    self._needs(
        'ritual_cute_map_make_QMap_QFont__Tag_quint32',
        'ritual_cute_map_size_QMap_QFont__Tag_quint32')
    from cutienator.QtCore import QMap
    from cutienator.QtGui import QFont, QTextCharFormat
    kind = QMap[QFont.Tag, 'quint32']
    liga = QFont.Tag.fromString('liga')
    kern = QFont.Tag.fromString('kern')
    format_ = QTextCharFormat()
    found = format_.fontFeatures()
    self.assertIsInstance(found, kind)
    self.assertEqual(len(found), 0)
    format_.setFontFeatures([(liga, 0), (kern, 2 ** 32 - 1)])
    found = format_.fontFeatures()
    self.assertEqual(len(found), 2)
    self.assertEqual(found[liga], 0)
    self.assertEqual(found[kern], 2 ** 32 - 1)
    self.assertEqual(
        sorted(bytes(tag.toString()) for tag in found.keys()),
        [b'kern', b'liga'])
    format_.setFontFeatures(kind([(liga, 1)]))
    found = format_.fontFeatures()
    self.assertEqual((len(found), found[liga]), (1, 1))
    self.assertNotIn(kern, found)
    format_.setFontFeatures(())
    self.assertEqual(len(format_.fontFeatures()), 0)

  def test_text_char_format_font_variable_axes(self) -> None:
    """The axes set come back as the cute map of floats; an int is taken
    as a float."""
    self._needs(
        'ritual_cute_map_make_QMap_QFont__Tag_float',
        'ritual_cute_map_size_QMap_QFont__Tag_float')
    from cutienator.QtCore import QMap
    from cutienator.QtGui import QFont, QTextCharFormat
    kind = QMap[QFont.Tag, 'float']
    wght = QFont.Tag.fromString('wght')
    wdth = QFont.Tag.fromString('wdth')
    format_ = QTextCharFormat()
    self.assertEqual(len(format_.fontVariableAxes()), 0)
    format_.setFontVariableAxes([(wght, 650.5), (wdth, 75)])
    found = format_.fontVariableAxes()
    self.assertIsInstance(found, kind)
    self.assertEqual(found[wght], 650.5)
    self.assertEqual(found[wdth], 75.0)
    self.assertIsInstance(found[wdth], float)

  def test_text_char_format_tag_maps_refused(self) -> None:
    """What is no map of QFont.Tag, and a number Qt's type does not
    hold, are refused before C++."""
    from cutienator.QtGui import QFont, QTextCharFormat
    liga = QFont.Tag.fromString('liga')
    format_ = QTextCharFormat()
    for bad in (5, None, 'liga'):
      with self.assertRaises(TypeException):
        format_.setFontFeatures(bad)
      with self.assertRaises(TypeException):
        format_.setFontVariableAxes(bad)
    for bad in ([liga], [(liga, 1, 2)], [('liga', 1)], [(liga, True)],
                [(liga, 1.5)], [(liga, '1')]):
      with self.assertRaises(TypeError):
        format_.setFontFeatures(bad)
    for bad in ([(liga, -1)], [(liga, 2 ** 32)]):
      with self.assertRaises(OverflowError):
        format_.setFontFeatures(bad)
    for bad in ([(liga, False)], [(liga, '1.0')], [(5, 1.0)]):
      with self.assertRaises(TypeError):
        format_.setFontVariableAxes(bad)
    for bad in ([(liga, 1e300)], [(liga, -3.5e38)], [(liga, 10 ** 400)]):
      with self.assertRaises(OverflowError):
        format_.setFontVariableAxes(bad)


class TestLedgerByHandQtGui1Devices(_ByHandTest):
  """QInputDevice.devices, which needs a QGuiApplication."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which the input devices want."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtGui import QGuiApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QGuiApplication(sys.argv[:1])
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')

  def test_input_devices(self) -> None:
    """The devices come as the cute QList[QInputDevice], the primary
    pointing device among them."""
    self._needs(
        'ritual_cute_list_size_const_QInputDevice_ptr',
        'ritual_cute_list_at_const_QInputDevice_ptr')
    from cutienator.QtCore import QList
    from cutienator.QtGui import QInputDevice, QPointingDevice
    pointer = QPointingDevice.primaryPointingDevice()
    self.assertIsNotNone(pointer)
    devices = QInputDevice.devices()
    self.assertIsInstance(devices, QList[QInputDevice])
    self.assertGreaterEqual(len(devices), 1)
    for device in devices:
      self.assertIsInstance(device, QInputDevice)
    self.assertIn(
        (pointer.name(), pointer.systemId()),
        [(device.name(), device.systemId()) for device in devices])

  def test_input_device_list(self) -> None:
    """A QList[QInputDevice] made in Python holds the devices given, and
    nothing else."""
    self._needs(
        'ritual_cute_list_make_const_QInputDevice_ptr',
        'ritual_cute_list_add_const_QInputDevice_ptr',
        'ritual_cute_list_size_const_QInputDevice_ptr',
        'ritual_cute_list_at_const_QInputDevice_ptr')
    from cutienator.QtCore import QList
    from cutienator.QtGui import QInputDevice, QPointingDevice
    pointer = QPointingDevice.primaryPointingDevice()
    made = QList[QInputDevice]([pointer, pointer])
    self.assertEqual(len(made), 2)
    self.assertIs(made[0], pointer)
    self.assertEqual(len(QList[QInputDevice]()), 0)
    with self.assertRaises(TypeError):
      QList[QInputDevice]([5])
