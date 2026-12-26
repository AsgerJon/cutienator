"""
TestLedgerEldritchShaderNative tests what was written by hand on
2026-12-14 so that a program can read and write what Qt's tool 'qsb'
notes about one form of a baked shader for the backends of Direct3D,
Metal and OpenGL: the nine functions of QShader for it, the two structs
Qt writes inside QShader (each a class inside the cute class), Qt's
'swap', and 'QMap[int, int]' of QtCore, which one of the structs holds.
They run against the real target files, on two shaders 'qsb' baked.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import copy
import gc
import json
import os
import re
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple

#  The stems of the three sigil files the class file of QShader names
#  rituals of: its own and those of the two structs.
_STEMS = (
  'q_shader', 'q_shader__separate_to_combined_image_sampler_mapping',
  'q_shader__native_shader_info',
)

#  A fragment shader as "qsb --qt6" baked it (SPIR-V, three forms for
#  OpenGL, one for Direct3D, one for Metal), of this source:
#    #version 440
#    layout(location = 0) in vec3 v_color;
#    layout(location = 0) out vec4 fragColor;
#    layout(binding = 1) uniform sampler2D tex;
#    layout(binding = 2) uniform texture2D plain;
#    layout(binding = 3) uniform sampler how;
#    void main() {
#      fragColor = vec4(v_color, 1.0) * texture(tex, gl_FragCoord.xy)
#          + texture(sampler2D(plain, how), gl_FragCoord.xy);
#    }
_FRAGMENT = base64.b64decode("""
AAAPC3ic1VdfTxtHEB/7bP4clJCQJiU0ySY0zTkgx9BLVOFAH6CtIqWCxohWsqzT
1V7sk8531t3aOIqQ2od+hX6yPlT9JH2pWs3uLF4fdqCPXcn4ZuY3/347uz4AYB4A
CgCQA4AlGIAHTYghhBgSALAAAP6hBRMWut2CU0jAhzbsG66Fq1yzYWZAAIchADjk
gtorF4Js6EEIPgQQAcBLcs9Pz9SBGM4AwCWodd1MN3RntGbouzVSWX9Y+fVZhC/A
HGyQ9ibkZYAFmJHf376pvSmnolV2X1TQvkQ1qCRzMgl+un6APcl9WgSAVQBYBkva
ZjEOFKTtAeVBeTEj3wGARxRby48NO8ZcoOZQZoTPG7KJ/4zsliFr+wrkpd8jsKQd
n++AJYnCOHehIOtGGXtgUIA5ioX6KsnzpEO8TXiL8AsX267wKC+SbgMKErskq/n5
q1WYhxXyz86TltfAgtuydhX/Y9LfpvgoI2dA9k/IV9eL8irpsN57lC9P+IcX3Cj8
Q+IC1z3IS+4Qt066x4RDGbnF9RKKMp4ePuTiL8hDEQB2iaOPiIfvoSjz3yAdGLpl
0uUM3U3SYfwjmJV93SL/ZbIvUR7k5C7xgTJi16j/Q5iVvX9KujWD5x+gKLH3yR8x
v5LuAeW7TzFXaL4YycjHE+LiBIqyhs8J88So42mmDod0TyfUUaIYiPmFdM+oFrTt
gSVnEHV/Qw6+VNNSoPOYozNPI5RbXB/wJA3iiG1VKnYv4c1ASp2g3emx0zD2RfWS
OohE1bb7UXAaJ13SpX63F/Jk+4AJPqxONXquW7XtgZ+8C6I2G/DmF2zgNeMwTlAd
By2GhTol+73NGGPt0Psm8dsHvvDrlQbbZc6AN12HXDbZVrlSYs8wpegnfPvAEXy4
qb324zhplYfvSiW2YUA8170Mqdrntp3hCa90vX4f8bRdGfU+pev/Z7+/Gf3+Oer3
xX/vN+4L7NVlpzKn7DaIrm7/An5V51f2fb2u8eLYNn4BvzvWrL2So+/uYTy2wxLe
DlLBE0dUSlW7ptqtCV9w5gk+9IgAE5ki8nK8XugH0VjErWzETnw2FggBdip8ETTV
iXTHGqtmbAbnpsFkPhVJvylY7ej12xNvP4nT1Hsd9fpCb8MYnu2w469/3D88fHtQ
qY7s40WwHVY78Y7iNBBBHFXt88lZDvsik8aoV8U49pM2FxUVQo4IArzpc6LCjE3K
KY1KWfHqmHs0eWzktmh4Jz6bMjuXe1EDfIlJlgq/zb0AnzOHW/G1ayLK4/uZBZfP
2C62xZ5n1Aqq92k85MVua8KIQqWY0IhyjqWgQKambHJujBjiEi76SZQJcG4etAL9
wtPK768HUTPstzh71eXCD71UtMLgpz17pE+Dbus5/il39my7n+L9Gfldnvb8JmfS
azRjmKaCqaeNVr0u2XAqpUZjbDqVZxBNHv16vZ/yxAnjZjTyxKhdHhlZ1ZOjY7Eg
YvW63oxGY/PiNm6pe0BdK/W6vqww9gSQuitGsC0J03eN4MNatxdikaSiOBqA98jI
ppwnHd16vUfnttHQszpqDT+77P252uo4Mwn69AVRecJVXVbJHV3qh85e+sGzZ4xZ
rKYLx6soy6SLPHOZyzdN880Z7Tnj/yb9nJnNa/tpnPE6Jb8tz3XJTUPMN4kpEPPH
dwokW6hc/wL62C2F
""")

#  A tessellation control shader as 'qsb --glsl "410" --msl 12
#  --tess-mode triangles' baked it (SPIR-V, one form for OpenGL, one for
#  Metal), of this source:
#    #version 440
#    layout(vertices = 3) out;
#    void main() {
#      gl_TessLevelOuter[0] = 1.0;
#      gl_TessLevelOuter[1] = 1.0;
#      gl_TessLevelOuter[2] = 1.0;
#      gl_TessLevelInner[0] = 1.0;
#      gl_out[gl_InvocationID].gl_Position
#          = gl_in[gl_InvocationID].gl_Position;
#    }
_CONTROL = base64.b64decode("""
AAALZHicrVbhT9tWED8nTmCGQSktpR2jr03TJhRMAqzqlIWp0jQaiapI45tlRSZ+
CU9znpH9HHWaJvVjP+7z/tJ9mTTd8zkYE1p1aySw736/+929u+dnA8BXAGDA5//K
BbtEV5Ou8wCwVOBm2ALlNMi3mLNLOb5/KW9+KJdqc0hZgHlokXcFSpq8AFUdfHT8
y7EdK98++E5TlkgKsWWwpgnHnpBZIesA8AgAagDQBIBbYGrOAyrkCEzNy/6OoKyv
y4Rh/AItArH1KVaGb2lBr6Gi77OckPMZuYZkvhL5svw1sudJt57Trc/Qrc/QrRd0
V6Gk7UdQ1jber0EZqgDAAOAumDBH9/h7TjbWgP3ZAFNvnir5GJhgkTb6O2Rn+VBv
kfQM0kP765x+dbpp3v+IessUW83xVwrxq1R7Vt9dsrG+NYpFH+rdI701qg/tdfLd
A1PPvErry/S+oXyot0E4+jZpVlnMRi5mkzQx5iGA5m1SDYywh1QDo/1XJvwx5Vsk
HO0a+TZpjrNyPqXeYs5nAJqX+kxoUPwz0mzQXjcIf073D8i2qR60X0BF9zN7eNH/
N5SgAgCvoKJndIvmjLM8hLK2l3L4bcJXCL9dwO8Qvkr4nQJ+n+aU6d8nvEt74An1
KLO3yH4FVb22bVrvFmkgD9e2QxjycM27NIsnuVy7xPsHDHiZHpUmnR8GgPHX5Rll
zNUmPIpFKNlBu2UF3m9hohoTHikx4DHrsv0mCxPVsaxJKHyGIo2m9bvFGGOjoH/K
4/iYT3jwNlE8clou67K23ercgLc/ge/diPeknKUfJsoZBf2enIQDT4lQ9n5y7VHQ
PwljgSbrIkvIj5I61h+WlWtRdrxnx/ifNSEHQeJz9sOYKy/ox8oPxNmhdemPxdjf
xX/2+aFlJbGQIya9MY8vvAFnOqpjWbGKkoHSTWxh6dTHYRB66oBdrahIF/IT7F95
JHnApmNqNRIh1T4Sj4LwzAvy62eOo84j7vn9CxLpC9kfRcJ33W3m84nAsrM6t1h8
MXmbKOY4Z8lwyKPG3ssmEgehjJUnFcNUmtWTvoj4QJ14kTeOcwHfN3PKb06PTyPh
yVHAccI8CHRdP3sDFUbxay8YarHp9HM6L/I6WWsodY6213TdbJ9eX066c1iXPU0X
5sxskv2O7cxun/2O1dm+m27Da7XoHUfiPemMhWzcpLLL9revtw2fkx3WbrIZLXVa
LuXFnmOuK3Ptfqzgq3EnkRgLJSZch/33KlPV/Licq+quzf3RjEGnj/O5Fwwbbbv1
P3TaX0hn73N1hIyFP0PpusyXPqsqersVvkeLv5sw9KWfB+lnB75W0IevfHxFrv0L
/AwS+g==
""")


class TestLedgerEldritchShaderNative(BaseTest):
  """What 'qsb' notes about one form of a shader for the backends."""

  @staticmethod
  def _shader(data: bytes) -> Any:
    """The QShader of baked bytes."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShader
    return QShader.fromSerialized(QByteArray(data))

  @staticmethod
  def _key(source: str, version: int, es: bool = False) -> Any:
    """The key of one form: the language by its name in Qt, and its
    version."""
    from cutienator.QtGui import QShader, QShaderKey, QShaderVersion
    held = QShaderVersion(version)
    if es:
      held.setFlags(QShaderVersion.Flag.GlslEs)
    return QShaderKey(getattr(QShader.Source, source), held)

  @staticmethod
  def _mapping(name: bytes, texture: int, sampler: int) -> Any:
    """One QShader.SeparateToCombinedImageSamplerMapping."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShader
    mapping = QShader.SeparateToCombinedImageSamplerMapping()
    mapping.combinedSamplerName = QByteArray(name)
    mapping.textureBinding = texture
    mapping.samplerBinding = sampler
    return mapping

  @staticmethod
  def _plain(mappings: Any) -> List[Tuple]:
    """Gives a list of mappings as tuples of Python."""
    return [(
        bytes(one.combinedSamplerName), one.textureBinding,
        one.samplerBinding) for one in mappings]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_two_structs_are_classes_inside_qshader(self) -> None:
    """Each of the two structs Qt writes inside QShader is a value class
    inside the cute QShader a program makes, going by Qt's name, with
    Qt's data members; the first has its list."""
    from cutienator.cute import CuteMixin
    from cutienator.QtCore import QList
    from cutienator.QtGui import QShader
    members = {
        'SeparateToCombinedImageSamplerMapping': (
            'combinedSamplerName', 'textureBinding', 'samplerBinding'),
        'NativeShaderInfo': ('flags', 'extraBufferBindings'),
    }
    for name, names in members.items():
      inner = getattr(QShader, name)
      self.assertTrue(issubclass(inner, CuteMixin), name)
      self.assertEqual(inner.__qt_class__, 'QShader::%s' % name)
      self.assertIsInstance(inner(), inner, name)
      for member in names:
        self.assertIn(member, inner.__dict__, name)
    kind = QList[QShader.SeparateToCombinedImageSamplerMapping]
    self.assertTrue(issubclass(kind, QList))
    self.assertEqual(
        kind.__name__,
        'QList[QShader.SeparateToCombinedImageSamplerMapping]')
    self.assertEqual(len(kind()), 0)

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the class file of QShader names is in one of the
    three sigil files of the class and its two structs, and every sigil
    there is named by the class file. The ten rituals of 'QMap<int,
    int>' are in QtCore's sigil file of the maps of numbers and text."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    path = os.path.join(package, 'QtGui', '_q_shader.py')
    with open(path) as file:
      named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
    sigils = set()
    for stem in _STEMS:
      path = os.path.join(
          package, 'occult', 'rituals', 'QtGuiRituals', '%s.json' % stem)
      with open(path) as file:
        #  Its QMetaType is asked for by QMetaType.
        own = {one for one in json.load(file)['sigils']
               if not one.startswith('ritual_meta_type_')}
      self.assertTrue(own, stem)
      self.assertFalse(own & sigils, stem)
      sigils |= own
    #  Those of a list for Qt's meta-type system are found by the name
    #  of the one making it; see 'CuteContainer.getMetaRitual'.
    sigils = {each for each in sigils if '_list_meta_' not in each}
    self.assertEqual(named, sigils)
    self.assertGreaterEqual(len(named), 47)
    path = os.path.join(
        package, 'occult', 'rituals', 'QtCoreRituals',
        'q_map_of_numbers_and_text.json')
    with open(path) as file:
      plain = [
          name for name in json.load(file)['sigils']
          if name.endswith('_QMap_int_int')]
    self.assertEqual(len(plain), 10)

  def test_a_map_of_numbers_to_numbers(self) -> None:
    """'QMap[int, int]' is Qt's 'QMap<int, int>': made of a dict, read
    as a dict in the order of its keys, changed by 'insert'; what is no
    whole number of C++'s 'int' is refused; Qt's meta-type system knows
    it."""
    from cutienator.QtCore import QMap, QMetaAssociation, QMetaType
    kind = QMap[int, int]
    self.assertEqual(len(kind()), 0)
    held = kind({3: 4, 1: 2})
    self.assertEqual(len(held), 2)
    self.assertEqual((held[1], held[3]), (2, 4))
    self.assertIn(3, held)
    self.assertNotIn(5, held)
    self.assertEqual(held.keys(), [1, 3])
    self.assertEqual(held.values(), [2, 4])
    held.insert(2, 9)
    held.insert(1, -7)
    self.assertEqual(held.items(), [(1, -7), (2, 9), (3, 4)])
    self.assertEqual([*held], [1, 2, 3])
    self.assertEqual(held.value(8), 0)
    with self.assertRaises(KeyError):
      _ = held[8]
    for bad in ({1: 'a'}, {'a': 1}, {1: 1.5}, {1: None}):
      with self.assertRaises(TypeError):
        kind(bad)
    for bad in ({1: 2 ** 40}, {-2 ** 40: 1}):
      with self.assertRaises(OverflowError):
        kind(bad)
    self.assertEqual(QMetaType.fromType(kind).name(), 'QMap<int,int>')
    self.assertIsInstance(
        QMetaAssociation.fromContainer(kind), QMetaAssociation)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Where the bindings of the source went   # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_where_the_bindings_of_a_fragment_shader_went(self) -> None:
    """The fragment shader reads a sampler at binding 1, a texture at 2
    and a sampler of its own at 3. For Direct3D and for Metal 'qsb'
    noted where each went: the sampler at 1 is texture 0 and sampler 0
    there, the texture at 2 is texture 1, the sampler at 3 is sampler 1
    (-1 says there is no second number). For SPIR-V and for OpenGL there
    is no map."""
    shader = self._shader(_FRAGMENT)
    went = {1: (0, 0), 2: (1, -1), 3: (1, -1)}
    for source, version in (('HlslShader', 50), ('MslShader', 12)):
      got = shader.nativeResourceBindingMap(self._key(source, version))
      self.assertIs(type(got), dict, source)
      self.assertEqual(got, went, source)
      self.assertEqual([*got], [1, 2, 3], source)
      for pair in got.values():
        self.assertIs(type(pair), tuple, source)
    for key in (
        self._key('SpirvShader', 100), self._key('GlslShader', 120),
        self._key('GlslShader', 100, True), self._key('HlslShader', 60)):
      self.assertEqual(shader.nativeResourceBindingMap(key), {})

  def test_a_binding_map_is_set_and_removed(self) -> None:
    """'setResourceBindingMap' puts a dict of pairs at one key, in the
    place of what was there, in this QShader alone;
    'removeResourceBindingMap' takes it away, and does nothing where
    there is none. A QShader that is not valid takes one too."""
    from cutienator.QtGui import QShader
    shader = self._shader(_FRAGMENT)
    before = QShader(shader)
    key = self._key('GlslShader', 120)
    self.assertIsNone(shader.setResourceBindingMap(
        key, {5: (6, 7), 1: [2, -1]}))
    self.assertEqual(
        shader.nativeResourceBindingMap(key), {1: (2, -1), 5: (6, 7)})
    self.assertEqual(before.nativeResourceBindingMap(key), {})
    self.assertNotEqual(shader, before)
    other = self._key('HlslShader', 50)
    self.assertEqual(len(shader.nativeResourceBindingMap(other)), 3)
    shader.setResourceBindingMap(key, {9: (-1, -1)})
    self.assertEqual(shader.nativeResourceBindingMap(key), {9: (-1, -1)})
    shader.setResourceBindingMap(key, {})
    self.assertEqual(shader.nativeResourceBindingMap(key), {})
    shader.setResourceBindingMap(key, {5: (6, 7)})
    self.assertIsNone(shader.removeResourceBindingMap(key))
    self.assertEqual(shader.nativeResourceBindingMap(key), {})
    shader.removeResourceBindingMap(key)
    shader.removeResourceBindingMap(other)
    self.assertEqual(shader.nativeResourceBindingMap(other), {})
    empty = QShader()
    self.assertEqual(empty.nativeResourceBindingMap(key), {})
    empty.removeResourceBindingMap(key)
    empty.setResourceBindingMap(key, {1: (2, 3)})
    self.assertEqual(empty.nativeResourceBindingMap(key), {1: (2, 3)})

  def test_a_binding_map_of_another_shape_is_refused(self) -> None:
    """What is no dict of whole numbers to pairs of whole numbers is
    refused in Python, a number C++'s 'int' cannot hold too, and the
    QShader stays as it was."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QMap
    shader = self._shader(_FRAGMENT)
    key = self._key('GlslShader', 120)
    shader.setResourceBindingMap(key, {5: (6, 7)})
    for bad in (
        {1: 2}, {1: (2,)}, {1: (2, 3, 4)}, {1: 'ab'}, {1: None},
        {'a': (1, 2)}, {1: ('a', 2)}, {1: (2, 1.5)}, {1.5: (1, 2)},
        {True: (1, 2)}, {1: (False, 2)}):
      with self.assertRaises(TypeError):
        shader.setResourceBindingMap(key, bad)
    for bad in ({1: (2, 2 ** 40)}, {2 ** 40: (1, 2)}):
      with self.assertRaises(OverflowError):
        shader.setResourceBindingMap(key, bad)
    for bad in ([(1, 2, 3)], None, 5, 'ab', QMap[int, int]({1: 2})):
      with self.assertRaises(DispatchException):
        shader.setResourceBindingMap(key, bad)
    for call in (
        lambda: shader.setResourceBindingMap({1: (2, 3)}),
        lambda: shader.setResourceBindingMap(5, {1: (2, 3)}),
        lambda: shader.nativeResourceBindingMap(),
        lambda: shader.nativeResourceBindingMap(5),
        lambda: shader.nativeResourceBindingMap(None),
        lambda: shader.removeResourceBindingMap(),
        lambda: shader.removeResourceBindingMap('GlslShader')):
      with self.assertRaises(DispatchException):
        call()
    self.assertEqual(shader.nativeResourceBindingMap(key), {5: (6, 7)})

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The samplers OpenGL puts together   # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_samplers_opengl_puts_together(self) -> None:
    """OpenGL's language has no texture apart from its sampler: in each
    of the three forms for OpenGL 'qsb' made one sampler of the texture
    at binding 2 and the sampler at binding 3, and noted its name. The
    other forms have no such list."""
    from cutienator.QtCore import QList
    from cutienator.QtGui import QShader
    kind = QList[QShader.SeparateToCombinedImageSamplerMapping]
    shader = self._shader(_FRAGMENT)
    for key in (
        self._key('GlslShader', 100, True), self._key('GlslShader', 120),
        self._key('GlslShader', 150)):
      got = shader.separateToCombinedImageSamplerMappingList(key)
      self.assertIsInstance(got, kind)
      self.assertEqual(self._plain(got), [(b'_44', 2, 3)])
      self.assertIsInstance(
          got[0], QShader.SeparateToCombinedImageSamplerMapping)
    for key in (
        self._key('SpirvShader', 100), self._key('HlslShader', 50),
        self._key('MslShader', 12), self._key('GlslShader', 100)):
      got = shader.separateToCombinedImageSamplerMappingList(key)
      self.assertIsInstance(got, kind)
      self.assertEqual(len(got), 0)
    self.assertEqual(len(
        QShader().separateToCombinedImageSamplerMappingList(key)), 0)

  def test_a_mapping_list_is_set_and_removed(self) -> None:
    """'setSeparateToCombinedImageSamplerMappingList' takes a list of
    Qt, or a list or tuple of Python, of mappings; what the QShader
    gives is a copy; the function that removes one takes it away. What
    is no list of mappings is refused in Python."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QList
    from cutienator.QtGui import QShader
    kind = QList[QShader.SeparateToCombinedImageSamplerMapping]
    shader = self._shader(_FRAGMENT)
    before = QShader(shader)
    key = self._key('HlslShader', 50)
    first, second = self._mapping(b'_7', 4, 5), self._mapping(b'_9', 6, 8)
    read = shader.separateToCombinedImageSamplerMappingList
    write = shader.setSeparateToCombinedImageSamplerMappingList
    self.assertIsNone(write(key, [first, second]))
    self.assertEqual(self._plain(read(key)), [(b'_7', 4, 5), (b'_9', 6, 8)])
    self.assertEqual(
        len(before.separateToCombinedImageSamplerMappingList(key)), 0)
    first.textureBinding = 40
    got = read(key)
    got[0].samplerBinding = 50
    self.assertEqual(self._plain(read(key)), [(b'_7', 4, 5), (b'_9', 6, 8)])
    write(key, kind([second]))
    self.assertEqual(self._plain(read(key)), [(b'_9', 6, 8)])
    write(key, (first,))
    self.assertEqual(self._plain(read(key)), [(b'_7', 40, 5)])
    write(key, [])
    self.assertEqual(len(read(key)), 0)
    write(key, [first])
    remove = shader.removeSeparateToCombinedImageSamplerMappingList
    self.assertIsNone(remove(key))
    self.assertEqual(len(read(key)), 0)
    remove(key)
    for bad in ([first, 5], [None], 5, None, 'ab', {1: 2}, QList[int]([1])):
      with self.assertRaises(DispatchException):
        write(key, bad)
    for call in (
        lambda: write([first]), lambda: read(), lambda: read(None),
        lambda: remove(), lambda: remove(5)):
      with self.assertRaises(DispatchException):
        call()
    self.assertEqual(len(read(key)), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What a translation added  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_metal_adds_to_a_tessellation_shader(self) -> None:
    """Metal has no tessellation control shader: 'qsb' made the form for
    Metal a shader that writes into four buffers the source does not
    have, and noted at which binding each is. The other forms had
    nothing added."""
    from cutienator.QtCore import QMap
    from cutienator.QtGui import QShader
    shader = self._shader(_CONTROL)
    self.assertIs(
        shader.stage(), QShader.Stage.TessellationControlStage)
    info = shader.nativeShaderInfo(self._key('MslShader', 12))
    self.assertIsInstance(info, QShader.NativeShaderInfo)
    self.assertEqual(info.flags, 0)
    self.assertIsInstance(info.extraBufferBindings, QMap[int, int])
    self.assertEqual(
        info.extraBufferBindings.items(),
        [(1, 28), (2, 26), (4, 29), (5, 22)])
    for key in (
        self._key('SpirvShader', 100), self._key('GlslShader', 410),
        self._key('MslShader', 20)):
      info = shader.nativeShaderInfo(key)
      self.assertEqual(info.flags, 0)
      self.assertEqual(len(info.extraBufferBindings), 0)
    info = QShader().nativeShaderInfo(key)
    self.assertEqual((info.flags, len(info.extraBufferBindings)), (0, 0))

  def test_a_native_shader_info_is_set_and_removed(self) -> None:
    """What 'nativeShaderInfo' gives is a copy; 'setNativeShaderInfo'
    puts one at a key, in this QShader alone; 'removeNativeShaderInfo'
    takes it away. What is no NativeShaderInfo is refused in Python."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QShader
    shader = self._shader(_CONTROL)
    before = QShader(shader)
    key = self._key('MslShader', 12)
    info = shader.nativeShaderInfo(key)
    info.flags = 5
    info.extraBufferBindings.insert(6, 60)
    again = shader.nativeShaderInfo(key)
    self.assertEqual((again.flags, len(again.extraBufferBindings)), (0, 4))
    self.assertIsNone(shader.setNativeShaderInfo(key, info))
    again = shader.nativeShaderInfo(key)
    self.assertEqual(again.flags, 5)
    self.assertEqual(
        again.extraBufferBindings.items(),
        [(1, 28), (2, 26), (4, 29), (5, 22), (6, 60)])
    self.assertEqual(before.nativeShaderInfo(key).flags, 0)
    self.assertIsNone(shader.removeNativeShaderInfo(key))
    again = shader.nativeShaderInfo(key)
    self.assertEqual((again.flags, len(again.extraBufferBindings)), (0, 0))
    shader.removeNativeShaderInfo(key)
    for bad in (5, None, {1: 2}, self._mapping(b'_7', 4, 5), 'ab'):
      with self.assertRaises(DispatchException):
        shader.setNativeShaderInfo(key, bad)
    for call in (
        lambda: shader.setNativeShaderInfo(info),
        lambda: shader.nativeShaderInfo(),
        lambda: shader.nativeShaderInfo(None),
        lambda: shader.removeNativeShaderInfo(),
        lambda: shader.removeNativeShaderInfo(info)):
      with self.assertRaises(DispatchException):
        call()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The two structs   # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_every_data_member_is_read_and_written(self) -> None:
    """Each data member of the two structs is an attribute: one just
    made holds nothing and zeros, and what is written is read back."""
    from cutienator.QtCore import QByteArray, QMap
    from cutienator.QtGui import QShader
    mapping = QShader.SeparateToCombinedImageSamplerMapping()
    self.assertEqual(self._plain([mapping]), [(b'', 0, 0)])
    mapping.combinedSamplerName = QByteArray(b'_44')
    mapping.textureBinding = 2
    mapping.samplerBinding = -3
    self.assertEqual(self._plain([mapping]), [(b'_44', 2, -3)])
    self.assertIsInstance(mapping.combinedSamplerName, QByteArray)
    info = QShader.NativeShaderInfo()
    self.assertEqual(info.flags, 0)
    self.assertIsInstance(info.extraBufferBindings, QMap[int, int])
    self.assertEqual(info.extraBufferBindings.items(), [])
    info.flags = 3
    info.extraBufferBindings = {4: 29, 1: 28}
    self.assertEqual(info.flags, 3)
    self.assertEqual(info.extraBufferBindings.items(), [(1, 28), (4, 29)])
    info.extraBufferBindings = QMap[int, int]({9: 90})
    self.assertEqual(info.extraBufferBindings.items(), [(9, 90)])
    info.extraBufferBindings = {}
    self.assertEqual(len(info.extraBufferBindings), 0)

  def test_a_member_that_is_a_class_of_qt_is_read_in_place(self) -> None:
    """The name of a mapping and the map of a NativeShaderInfo stand for
    the member itself: a change made through one changes the struct, and
    it keeps the struct alive while it is held."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShader
    mapping = self._mapping(b'_7', 4, 5)
    name = mapping.combinedSamplerName
    name.append(QByteArray(b'x'))
    self.assertEqual(bytes(mapping.combinedSamplerName), b'_7x')
    mapping.combinedSamplerName = QByteArray(b'new')
    self.assertEqual(bytes(name), b'new')
    info = QShader.NativeShaderInfo()
    extra = info.extraBufferBindings
    extra.insert(7, 70)
    self.assertEqual(info.extraBufferBindings.items(), [(7, 70)])
    info.extraBufferBindings = {1: 2}
    self.assertEqual(extra.items(), [(1, 2)])
    name = (
        QShader.SeparateToCombinedImageSamplerMapping().combinedSamplerName)
    extra = QShader.NativeShaderInfo().extraBufferBindings
    gc.collect()
    name.append(QByteArray(b'k'))
    extra.insert(1, 2)
    self.assertEqual(bytes(name), b'k')
    self.assertEqual(extra.items(), [(1, 2)])

  def test_structs_are_copied(self) -> None:
    """A struct made of another, and one 'copy' gives, holds what the
    first holds and is its own from then on. Qt writes no '==' for the
    two structs: one is equal to itself alone."""
    from cutienator.QtGui import QShader
    mapping = self._mapping(b'_7', 4, 5)
    info = QShader.NativeShaderInfo()
    info.flags = 3
    info.extraBufferBindings = {9: 90}
    copies = (
        QShader.SeparateToCombinedImageSamplerMapping(mapping),
        copy.copy(mapping), copy.deepcopy(mapping))
    infos = (
        QShader.NativeShaderInfo(info), copy.copy(info),
        copy.deepcopy(info))
    mapping.textureBinding = 40
    info.flags = 8
    info.extraBufferBindings.insert(1, 2)
    for one in copies:
      self.assertIsInstance(
          one, QShader.SeparateToCombinedImageSamplerMapping)
      self.assertEqual(self._plain([one]), [(b'_7', 4, 5)])
      self.assertNotEqual(one, mapping)
    for one in infos:
      self.assertIsInstance(one, QShader.NativeShaderInfo)
      self.assertEqual(one.flags, 3)
      self.assertEqual(one.extraBufferBindings.items(), [(9, 90)])
      self.assertNotEqual(one, info)
    self.assertEqual(mapping, mapping)
    self.assertEqual(info, info)
    self.assertIsInstance(hash(mapping), int)
    self.assertIsInstance(hash(info), int)

  def test_a_value_of_another_type_is_refused(self) -> None:
    """Anything but what a data member holds is refused with
    'TypeException' and never reaches C++; a number C++'s 'int' cannot
    hold with 'OverflowError'; no attribute is removed; a struct is made
    of nothing or of another of its class alone."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.desc import ProtectedError
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShader
    mapping = self._mapping(b'_7', 4, 5)
    info = QShader.NativeShaderInfo()
    info.flags = 3
    info.extraBufferBindings = {9: 90}
    for bad in ('x', 5, None):
      with self.assertRaises(TypeException):
        mapping.combinedSamplerName = bad
    for bad in ('4', 1.5, None, QByteArray(b'4')):
      with self.assertRaises(TypeException):
        mapping.textureBinding = bad
      with self.assertRaises(TypeException):
        mapping.samplerBinding = bad
      with self.assertRaises(TypeException):
        info.flags = bad
    for bad in ([1, 2], [(1, 2)], 'x', 5, None):
      with self.assertRaises(TypeException):
        info.extraBufferBindings = bad
    for bad in ({1: 'a'}, {'a': 1}):
      with self.assertRaises(TypeError):
        info.extraBufferBindings = bad
    with self.assertRaises(OverflowError):
      mapping.textureBinding = 2 ** 40
    with self.assertRaises(OverflowError):
      info.extraBufferBindings = {1: 2 ** 40}
    self.assertEqual(self._plain([mapping]), [(b'_7', 4, 5)])
    self.assertEqual(info.flags, 3)
    self.assertEqual(info.extraBufferBindings.items(), [(9, 90)])
    with self.assertRaises(ProtectedError):
      del mapping.textureBinding
    with self.assertRaises(ProtectedError):
      del info.flags
    for bad in (5, None, 'x', info):
      with self.assertRaises(DispatchException):
        QShader.SeparateToCombinedImageSamplerMapping(bad)
    for bad in (5, None, {1: 2}, mapping):
      with self.assertRaises(DispatchException):
        QShader.NativeShaderInfo(bad)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The whole shader  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_was_noted_is_in_the_bytes_of_a_shader(self) -> None:
    """What the three functions that set put into a QShader is in the
    bytes 'serialized' gives: a shader made of those bytes holds the
    same, and is equal."""
    from cutienator.QtGui import QShader
    shader = self._shader(_FRAGMENT)
    key = self._key('GlslShader', 120)
    info = QShader.NativeShaderInfo()
    info.flags = 8
    info.extraBufferBindings = {9: 90}
    shader.setResourceBindingMap(key, {5: (6, 7)})
    shader.setNativeShaderInfo(key, info)
    shader.setSeparateToCombinedImageSamplerMappingList(
        key, [self._mapping(b'_7', 4, 5)])
    again = QShader.fromSerialized(shader.serialized())
    self.assertTrue(again.isValid())
    self.assertEqual(again.nativeResourceBindingMap(key), {5: (6, 7)})
    self.assertEqual(again.nativeShaderInfo(key).flags, 8)
    self.assertEqual(
        again.nativeShaderInfo(key).extraBufferBindings.items(),
        [(9, 90)])
    self.assertEqual(self._plain(
        again.separateToCombinedImageSamplerMappingList(key)),
        [(b'_7', 4, 5)])
    self.assertEqual(again, shader)
    self.assertNotEqual(again, self._shader(_FRAGMENT))

  def test_two_shaders_swap_what_they_hold(self) -> None:
    """'swap' is Qt's: each of the two holds what the other held. What
    is no QShader is refused in Python."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QShader
    fragment, empty = self._shader(_FRAGMENT), QShader()
    self.assertIsNone(fragment.swap(empty))
    self.assertFalse(fragment.isValid())
    self.assertTrue(empty.isValid())
    self.assertIs(empty.stage(), QShader.Stage.FragmentStage)
    control = self._shader(_CONTROL)
    empty.swap(control)
    self.assertIs(control.stage(), QShader.Stage.FragmentStage)
    self.assertIs(empty.stage(), QShader.Stage.TessellationControlStage)
    for bad in (5, None, self._key('GlslShader', 120)):
      with self.assertRaises(DispatchException):
        control.swap(bad)
    with self.assertRaises(DispatchException):
      control.swap()
