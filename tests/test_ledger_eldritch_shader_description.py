"""
TestLedgerEldritchShaderDescription tests what was written by hand on
2026-12-14 so that a program can read what a baked shader reads and
writes: the value class QShaderDescription of QtGui with its eight
enumerating classes, the six structs Qt writes inside it (each a class
inside the cute class, with the list of them), and 'description' and
'setDescription' of QShader. They run against the real target files, on
six shaders Qt's tool 'qsb' baked.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import copy
import json
import os
import re
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple

#  The six structs: the name, the stem of the ritual file, and the data
#  members as (name, what a struct just made holds, a value to write).
#  The values are named by text where they are of a cute class, which
#  '_value' makes.
_STRUCTS = (
  ('BlockVariable', 'q_shader_description__block_variable', (
      ('name', 'bytes:', 'bytes:mvp'),
      ('type', 'VariableType.Unknown', 'VariableType.Mat4'),
      ('offset', 0, 64),
      ('size', 0, 16),
      ('arrayDims', 'ints:', 'ints:2,3'),
      ('arrayStride', 0, 8),
      ('matrixStride', 0, 16),
      ('matrixIsRowMajor', False, True),
      ('structMembers', 'blocks:0', 'blocks:2'),
  )),
  ('InOutVariable', 'q_shader_description__in_out_variable', (
      ('name', 'bytes:', 'bytes:position'),
      ('type', 'VariableType.Unknown', 'VariableType.Vec4'),
      ('location', -1, 3),
      ('binding', -1, 4),
      ('descriptorSet', -1, 2),
      ('imageFormat', 'ImageFormat.ImageFormatUnknown',
       'ImageFormat.ImageFormatRgba8'),
      ('imageFlags', 'flags:ImageFlags:0', 'flags:ImageFlags:3'),
      ('arrayDims', 'ints:', 'ints:4'),
      ('perPatch', False, True),
      ('structMembers', 'blocks:0', 'blocks:1'),
  )),
  ('UniformBlock', 'q_shader_description__uniform_block', (
      ('blockName', 'bytes:', 'bytes:buf'),
      ('structName', 'bytes:', 'bytes:ubuf'),
      ('size', 0, 144),
      ('binding', -1, 0),
      ('descriptorSet', -1, 1),
      ('members', 'blocks:0', 'blocks:3'),
  )),
  ('PushConstantBlock', 'q_shader_description__push_constant_block', (
      ('name', 'bytes:', 'bytes:pc'),
      ('size', 0, 20),
      ('members', 'blocks:0', 'blocks:2'),
  )),
  ('StorageBlock', 'q_shader_description__storage_block', (
      ('blockName', 'bytes:', 'bytes:StuffSsbo'),
      ('instanceName', 'bytes:', 'bytes:sbuf'),
      ('knownSize', 0, 16),
      ('binding', -1, 5),
      ('descriptorSet', -1, 0),
      ('members', 'blocks:0', 'blocks:1'),
      ('runtimeArrayStride', 0, 16),
      ('qualifierFlags', 'flags:QualifierFlags:0',
       'flags:QualifierFlags:17'),
  )),
  ('BuiltinVariable', 'q_shader_description__builtin_variable', (
      ('type', 'BuiltinType.PositionBuiltin',
       'BuiltinType.ViewIndexBuiltin'),
      ('varType', 'VariableType.Unknown', 'VariableType.Int'),
      ('arrayDims', 'ints:', 'ints:4'),
  )),
)

#  A vertex shader as Qt's tool 'qsb' baked it, of this source:
#    #version 440
#    layout(location = 0) in vec4 position;
#    layout(location = 1) in vec3 color;
#    layout(location = 0) out vec3 v_color;
#    struct Light { vec3 at; float power; };
#    layout(std140, binding = 0) uniform buf {
#      mat4 mvp;
#      float opacity;
#      vec2 offsets[3];
#      Light light;
#    } ubuf;
#    void main() {
#      v_color = color * ubuf.opacity * ubuf.light.power;
#      gl_Position = ubuf.mvp * position
#          + vec4(ubuf.offsets[gl_VertexIndex % 3], 0.0, 0.0);
#    }
_VERTEX = base64.b64decode("""
AAAIKXicnVTbTlNRFJyeS4EWWrEFqkJpQVCpFlRAFDHlCR54wPgBBrloE7DEFoxv
+Gxi9N/8GF+MZtaZXba10cSVNOesWbfZs3YPgCEkFgDIYB8tHKOFdwBCAKmfMvSx
KzhFC2000UETLbwFEDHwt6IUgBzO8fKPWf8sS+MVznAEYBBn3fcvXhanp3GCc5wC
yApt/MZZlkMLp9jDvtH/oBENd4ReY/oRjtDGITpoS7BdAEsqtSP4lsExmniNN+gA
2ARw4RNwxj4R9izJ9RjuRyFjcr/HoSmWUlpftv9jbLhgJ7304Q1w/sFlSfwtDGYH
GMpiEBtCRxFYchZpe27tvNiptzsH9eUVaoWcjslYHpnukJO9Jm+Q3Uiubg5ATQJv
ITK8rBn0s/JtBiJcteUnCm8jRkG5s3o6LCWM6m0hRFFL2EZk73Yy5Tt/wOtb7NO3
6PVteFggbNfDQmEX4j0OoOqdi/5M1w8tN+EXd2e6q+2wRO/k6bBAWKi+tR79lhTn
0gsILL+K0PL5Po7Q9KwAmEBkGtBnvIIIg3onvi5/yItnxMfFMx5H9htRP+6+hMgu
3oh8xvOKk8sYItOfXGg1+aOaN6n954WVEdmuHecy0qZ9Tj5zC+I5phlF8aQ/7s2d
0NyU5tIvyWf9NeWmvfiUeDmeVeWT54xyiZW1K6fFjHre9O7Juvw5rydnzEsL5t8S
h5z8Bc0bUT39Ws8Z6qph/mJ3L0n+ovdhY/yhcvOqJ9dVb/66uHHeKmJ91BIj/h2B
/ac2dI+GdRc2EZt+16V5STnsf0P4Z8RWM6k64ptIW11ZdVM9tdOKudqK6ok/Q2j3
tKL51O62+syrB3W8I3xDd/WuNPyK2Px7yiHOHGp3X7p9Qmz+A2HkR87UcVmzqD/j
rKWuK4o9R2xneCSM5rA1YdzLLgaMx2PlMsad8PdRHJ+IJ3N4Vu7pqe4Sz0ot6DPv
B1JYSz7zkfsWO/sFaHNo3w==
""")

#  A fragment shader as 'qsb' baked it, of this source:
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
AAAFQ3icjZNLaxNhGIWfzDeTSxPT9GJrWrU3L9VCcVGLINWFCzcFFUGXJVi1hdZI
LepSF/5Hf4obUc6bM3UISv1gSM55z3s78w3QAnKgBnT5yB6vGHLEkBMgAfzy4S9H
adO84YQBb3lUSc3PSx0vU+eU13wG1p0i9twj0QTvOWLAIe+Abadn/+50wJBPwJal
6X87TZabVTid/T9U+p6ytYZCbZpsmJ0iC3Gbevw+3n2+u/nhdH9z6+4dxbueYdSk
GU30HA8OtVO8pw7QB3qkiDVUhzxiV91HuDOG54AV1y7xaiWumm0vJ7xsfVbBVf01
x1MFl/EZsshbIUVc/+dI1CHqzJPH3MLaYZmcpmuJv2/cMif9hPXJ+vbZax/phTvm
NshD241pvjzs02LG+eP3qcSLJGZj9lH9i+ZnXV9YnuH4JeeW8wr3zWneBffLrF86
82akX7IXOgtk4Z10a+ZWrROWtzrbFFGvvHzy4gcZBbBjjy7Yh2cU0X/SHBWuZ65W
4abMqf5TGrHXtPN7jnfdR57M248dv8tF7/+ERux+2Zye0ueXFKG94nxpvpnTXVU/
xVRTPul+ySNh+XHdXrygiBluWCO+nOPm2Bzr5vSMz3HLNaT5au62Z1HsASnuoLif
1Lg3ui15+T2W5zerIksl
""")

#  A compute shader as 'qsb' baked it, of this source:
#    #version 440
#    layout(local_size_x = 256, local_size_y = 16, local_size_z = 1) in;
#    struct Stuff { vec2 a; vec2 b; };
#    layout(std140, binding = 0) buffer StuffSsbo {
#      vec4 whatever;
#      Stuff stuff[];
#    } sbuf;
#    layout(binding = 1, rgba8) uniform readonly image2D inputImage;
#    void main() {
#      sbuf.whatever = imageLoad(
#          inputImage, ivec2(gl_GlobalInvocationID.xy));
#    }
_COMPUTE = base64.b64decode("""
AAAFMXicdZNLbxNRDIW/mXszmXToK236APoi7EAVC6iQKpC6CkiVWOQXJGoKXbQg
kpYNP4MfywYFHcczmdJgKco9vsf2sX0HaAENHloCtOkz4ZZLLukzZshXILeTvLBW
i0gN/+ALAyaMuGPEdyD6fZ1b2RLjqgSc1WgScM+UP2XgJ1m+KGPK0Cn5/yh1JSqz
yRU3fOOWCR+5ZsBnRsDJdDqd1qTE2jkpEz3Q+U/yp1bgvk92MXeFXyHtNnVVkPPc
veukRi7I7L933j8/Hk8ujl+/eaX7FUKVcJXMtiiF14OrG/m3TWBmvnUnloI/0LDN
y7r+X/oS92l0PSJLQObN9ggUUuz8YkGOopZjFhNZBo6cU+JnFQ60gR2/azs3qeE5
N1pfhQ9WuOt4F9ggtdUfEUyjzlsE039oM4k0vZ/oOHcs7j7RZlA+nT2C9d/yO9VR
vHyHRB55nPynjpfd1yGy4nXVywvHq97LLi2bT7bgEaWuTzVsdz7LU8eaCV5j02vM
dh7p+IMLHr/l+TseL7ztPvF3nJ86fmJva4YVv+/npvdQ1UvmWPuSvhJrX8r/kszq
akeKEU93JzSqHu0LAH6T2ht+R7RcG96nsHJov9L9iaZpfuw+/crv4Kfr19vQ/ZCG
6d7zfPKf0bCeDnxX2sd7gmHx/pDwdraRWH5Lpf0FcRYy5A==
""")

#  A tessellation control shader as 'qsb' baked it, of this source:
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
AAAFSHiclVTLTgJBEKzdHVYEFPGBqAgo4lv0oMbEqOGEB25+gYkXD3rRD/DoJ3sx
MdVW44RwcROyU1Xd1T3TwwKYBZDg/082gVO9g95FAPMTsa6VVTMRV4lwGvXz9Gcf
PrO0O0OpjCLOxNaQmnkZuSUNRw+j/tv7U//8wkLmVZpaFaVxwZfH51dvpAFgC0AX
wAGABQSLWVfjQwSL898Qmb2r0phf1iaoNcZahk1t6B4FW3tNRFwSHYhzqTiv3xUu
yrcX+fam+Pam+PYmfJeQGt5CZpjrOjLkADoAVhAwozWfI2H2wPNpItjlycV1EFCS
N/lrYa9Hv4r8EvkRz0X++fjSfNzRr6rcPIqvTeQvqXfvb0WY/dWVS45+q/Krqz/i
hrhVBJt5rv2534bq0a8pnVxLs/KcZpTTkidz2oDFtdRDR1pbPXR0/zLp26pXkU7c
FdfSHKfV3NXZsuYeYHG/XMC+8vfkua+7nkg/0npduK9+iC9RsPP0Py/5L6QoABig
YDNa0Jw5y1tkhjlH1xelc3bUiWN9WTpnSZ041tc0J/cnpn6jO7CjM3J8KDxAbns7
1n7J04Nx3NuJNMZxz6eaBf28FjnGfSPB1e+nKfj3w58fH8AnIA==
""")

#  A tessellation evaluation shader as 'qsb' baked it, of this source:
#    #version 440
#    layout(triangles, fractional_odd_spacing, ccw) in;
#    void main() {
#      gl_Position = gl_TessCoord.x * gl_in[0].gl_Position
#          + gl_TessCoord.y * gl_in[1].gl_Position
#          + gl_TessCoord.z * gl_in[2].gl_Position;
#    }
_EVALUATION = base64.b64decode("""
AAAE+HicnVS7TgMxEJw7+/LgIAmE5AjPhDcEAkiAkBBIqaBIR0OLlIYCGvgBfoDv
pUFCY2bBiqiwFJ13Zndm17EMoAogxf9WoloXaXh9Z4RbXsxZPP6V8vcu3SiTylHB
idBZpEEkRykU3YzuRoOX1/Hg9OyYfE0W5OqohCZo8vTw+GxNzAFYAtCAC1w72rto
n1EfDrmGuUUW9lz2NYx+9jWMNbk0b+CDb64eqFtEusUfusUfusWEbhNpiHtwP4fe
hkMJQBdAAY8yEGLO1IJHRRxXX3FVHsvwmFI+sVXNYhrkuvCYlj+5S8X2B9OjJo9E
Hozr8mRPDek56c0qtyE9xnNRPXtsqp758+JK6rGY6NFqFtQH5+oEb8M8FqXRkeei
7kUifln7cjTD+kRPOzpz4/cVs/5I87H+HNnPXYTwD6Thjg2RhXlamplzXsGHWdrC
hyiFflbUY10/5lF/Vdw7shCvCWtH+l3pVyP9nvCh9Dekzzlj/U1xpr8ljPVvwrbl
S848d+XJczLPPeHm2Zcnzy72PBBnnofCWG+eA/mSoyfPnA8B7yK1ruFCzLxPJLj4
fmq8vQe2vgAGWiVK
""")

#  A fragment shader with push constants as 'qsb' baked it, of this
#  source:
#    #version 440
#    layout(location = 0) out vec4 fragColor;
#    layout(push_constant) uniform Push { vec4 tint; float gain; } pc;
#    void main() { fragColor = pc.tint * pc.gain; }
_PUSH = base64.b64decode("""
AAADGXicrZJPS0JREMV/vnufPrX0qak7MVwG0qIiiIJoYQt3fQJJEqEyzM/R520T
xRnnlYvaNfB4d86cM2fuH6AKRLZRAto8sGbGghtWPLJiXTA+PfgjJI+8cA8cAAmQ
sWHJM5sdm/w3ccaCmVG3jfIdwb+EmirmP1ASQzKqqFQno+9oi8TIdcr2n0zvpuPX
zXx8cnqseoPw3bBJ2abU9zRbang70ZxgWEV6omED7z8hUPPjuSW1tWLk/wIrOaaT
6JAY/5Bg7lr3CJSBIdAnmpdy+Q6JZGBc4ReeVx0bEM2j0Ihf93rN+cr3HOsS2Xcv
zXXkecNnlr7pXPUs6m3nq97xuvzOSG0PxQ1rpncSUuCa1Hpp3/KXx6Xvr+W4OOqn
ZyaOfMRR767jb6Sm6blO+BXBZhD2QYnz7bOIxd0V8QXWNSMZ
""")

#  The eleven functions of a description that give a list, each with the
#  struct its list holds.
_LISTS = (
  ('inputVariables', 'InOutVariable'),
  ('outputVariables', 'InOutVariable'),
  ('uniformBlocks', 'UniformBlock'),
  ('pushConstantBlocks', 'PushConstantBlock'),
  ('storageBlocks', 'StorageBlock'),
  ('combinedImageSamplers', 'InOutVariable'),
  ('separateImages', 'InOutVariable'),
  ('separateSamplers', 'InOutVariable'),
  ('storageImages', 'InOutVariable'),
  ('inputBuiltinVariables', 'BuiltinVariable'),
  ('outputBuiltinVariables', 'BuiltinVariable'),
)


class TestLedgerEldritchShaderDescription(BaseTest):
  """What a baked shader reads and writes, as its description says."""

  @staticmethod
  def _described(data: bytes) -> Any:
    """The description of a baked shader, a QShaderDescription."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShader
    return QShader.fromSerialized(QByteArray(data)).description()

  @staticmethod
  def _value(named: Any) -> Any:
    """Makes the value a text of the table names; anything else is the
    value itself."""
    from cutienator.QtCore import QByteArray, QList
    from cutienator.QtGui import QShaderDescription
    if not isinstance(named, str):
      return named
    kind, _, rest = named.partition(':')
    if kind == 'bytes':
      return QByteArray(rest.encode())
    if kind == 'ints':
      return QList[int]([int(one) for one in rest.split(',') if one])
    if kind == 'blocks':
      blocks = []
      for index in range(int(rest)):
        one = QShaderDescription.BlockVariable()
        one.offset = index
        blocks.append(one)
      return QList[QShaderDescription.BlockVariable](blocks)
    if kind == 'flags':
      name, _, number = rest.partition(':')
      return getattr(QShaderDescription, name)(int(number))
    enum, _, member = named.partition('.')
    return getattr(getattr(QShaderDescription, enum), member)

  @staticmethod
  def _plain(value: Any) -> Any:
    """Gives what a data member holds as something of Python that is
    compared with '=='."""
    from cutienator.QtCore import QByteArray, QList
    from cutienator.QtGui import QShaderDescription
    if isinstance(value, QByteArray):
      return bytes(value)
    if isinstance(value, QList[int]):
      return [*value]
    if isinstance(value, QList[QShaderDescription.BlockVariable]):
      return [one.offset for one in value]
    return value

  def _variables(self, variables: Any) -> List[Tuple]:
    """Gives a list of InOutVariable as tuples of Python."""
    return [(
        bytes(one.name), one.type.name, one.location, one.binding,
        one.descriptorSet) for one in variables]

  def _blocks(self, variables: Any) -> List[Tuple]:
    """Gives a list of BlockVariable as tuples of Python."""
    return [(
        bytes(one.name), one.type.name, one.offset, one.size,
        [*one.arrayDims], self._blocks(one.structMembers))
        for one in variables]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_program_makes_the_class_and_its_structs(self) -> None:
    """QShaderDescription is a value class of QtGui a program makes,
    going by Qt's name, and so is each of the six structs inside it."""
    import cutienator.QtGui as QtGui
    from cutienator.cute import CuteMixin
    cls = QtGui.QShaderDescription
    self.assertTrue(issubclass(cls, CuteMixin))
    self.assertEqual(cls.__qt_class__, 'QShaderDescription')
    self.assertIn('QShaderDescription', QtGui.__all__)
    self.assertIsInstance(cls(), cls)
    for name, _, members in _STRUCTS:
      inner = getattr(cls, name)
      self.assertTrue(issubclass(inner, CuteMixin), name)
      self.assertEqual(
          inner.__qt_class__, 'QShaderDescription::%s' % name)
      self.assertIsInstance(inner(), inner, name)
      for member, _, __ in members:
        self.assertIn(member, inner.__dict__, name)

  def test_the_enumerating_classes_hold_the_numbers_of_qt(self) -> None:
    """Each of the eight enumerating classes has the members of Qt's
    enum with Qt's numbers; the two of flags have Qt's name for their
    combinations as well."""
    from cutienator.QtGui import QShaderDescription as D
    counts = {
        'VariableType': 70, 'ImageFormat': 40, 'ImageFlag': 2,
        'QualifierFlag': 5, 'BuiltinType': 30, 'TessellationMode': 4,
        'TessellationWindingOrder': 3, 'TessellationPartitioning': 4}
    for name, count in counts.items():
      self.assertEqual(len([*getattr(D, name)]), count, name)
    self.assertEqual(D.VariableType.Unknown.value, 0)
    self.assertEqual(D.VariableType.Vec4.value, 4)
    self.assertEqual(D.VariableType.Mat4.value, 11)
    self.assertEqual(D.VariableType.Sampler2D.value, 40)
    self.assertEqual(D.VariableType.Struct.value, 65)
    self.assertEqual(D.VariableType.Half4.value, 69)
    self.assertEqual(D.ImageFormat.ImageFormatRgba8.value, 4)
    self.assertEqual(D.ImageFormat.ImageFormatR8ui.value, 39)
    self.assertEqual(D.BuiltinType.ClipDistanceBuiltin.value, 3)
    self.assertEqual(D.BuiltinType.FragDepthBuiltin.value, 22)
    self.assertEqual(D.BuiltinType.ViewIndexBuiltin.value, 4440)
    self.assertEqual(
        D.TessellationMode.IsolineTessellationMode.value, 3)
    self.assertEqual(
        D.TessellationWindingOrder.CcwTessellationWindingOrder.value, 2)
    partitioning = D.TessellationPartitioning
    self.assertEqual(
        partitioning.FractionalOddTessellationPartitioning.value, 3)
    self.assertIs(D.ImageFlags, D.ImageFlag)
    self.assertIs(D.QualifierFlags, D.QualifierFlag)
    self.assertEqual(D.ImageFlag.WriteOnlyImage.value, 2)
    self.assertEqual(D.QualifierFlag.QualifierRestrict.value, 16)
    both = D.ImageFlag.ReadOnlyImage | D.ImageFlag.WriteOnlyImage
    self.assertIsInstance(both, D.ImageFlags)
    self.assertEqual(both.value, 3)

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the class file names is in one of the seven sigil
    files of the class and its structs, and every sigil there is named
    by the class file."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    path = os.path.join(package, 'QtGui', '_q_shader_description.py')
    with open(path) as file:
      named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
    sigils = set()
    stems = ('q_shader_description', *(stem for _, stem, __ in _STRUCTS))
    for stem in stems:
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
    self.assertGreaterEqual(len(named), 157)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What a description says   # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_empty_description_says_nothing(self) -> None:
    """A description just made is not valid: every list is empty, of
    the struct it is to hold, and every number is zero. So is that of a
    shader that is not valid."""
    from cutienator.QtCore import QList
    from cutienator.QtGui import QShader, QShaderDescription
    for empty in (QShaderDescription(), QShader().description()):
      self.assertIs(empty.isValid(), False)
      for function, struct in _LISTS:
        got = getattr(empty, function)()
        self.assertIsInstance(
            got, QList[getattr(QShaderDescription, struct)], function)
        self.assertEqual(len(got), 0, function)
      self.assertEqual(empty.computeShaderLocalSize(), (0, 0, 0))
      self.assertEqual(empty.tessellationOutputVertexCount(), 0)
      self.assertIs(
          empty.tessellationMode(),
          QShaderDescription.TessellationMode.UnknownTessellationMode)
      self.assertEqual(empty.tessellationWindingOrder().value, 0)
      self.assertEqual(empty.tessellationPartitioning().value, 0)
      self.assertEqual(json.loads(bytes(empty.toJson())), dict())

  def test_the_inputs_and_outputs_of_a_vertex_shader(self) -> None:
    """The description of a vertex shader names each input and output
    with its type and its location, and the variables of the shading
    language it reads and writes."""
    from cutienator.QtGui import QShaderDescription
    described = self._described(_VERTEX)
    self.assertIs(described.isValid(), True)
    inputs = sorted(self._variables(described.inputVariables()))
    self.assertEqual(inputs, [
        (b'color', 'Vec3', 1, -1, -1), (b'position', 'Vec4', 0, -1, -1)])
    self.assertEqual(self._variables(described.outputVariables()), [
        (b'v_color', 'Vec3', 0, -1, -1)])
    first = described.inputVariables()[0]
    self.assertIsInstance(first, QShaderDescription.InOutVariable)
    self.assertIsInstance(first.type, QShaderDescription.VariableType)
    self.assertIs(first.perPatch, False)
    self.assertEqual(first.imageFlags.value, 0)
    self.assertEqual([*first.arrayDims], [])
    self.assertEqual(len(first.structMembers), 0)
    builtin = QShaderDescription.BuiltinType
    read = described.inputBuiltinVariables()
    self.assertEqual(len(read), 1)
    self.assertIsInstance(read[0], QShaderDescription.BuiltinVariable)
    self.assertIs(read[0].type, builtin.VertexIndexBuiltin)
    self.assertIs(read[0].varType, QShaderDescription.VariableType.Int)
    self.assertEqual([*read[0].arrayDims], [])
    written = described.outputBuiltinVariables()
    self.assertEqual(
        [(one.type, one.varType.name) for one in written],
        [(builtin.PositionBuiltin, 'Vec4')])
    for function in ('combinedImageSamplers', 'storageBlocks',
                     'pushConstantBlocks', 'storageImages'):
      self.assertEqual(len(getattr(described, function)()), 0, function)

  def test_a_block_of_uniforms_with_where_each_variable_lies(
      self) -> None:
    """The description names the block of uniforms a shader reads: how
    many bytes it takes, its binding, and each variable with the byte it
    begins at, an array with its length and a struct with its own
    variables."""
    from cutienator.QtGui import QShaderDescription
    blocks = self._described(_VERTEX).uniformBlocks()
    self.assertEqual(len(blocks), 1)
    block = blocks[0]
    self.assertIsInstance(block, QShaderDescription.UniformBlock)
    self.assertEqual(bytes(block.blockName), b'buf')
    self.assertEqual(bytes(block.structName), b'ubuf')
    self.assertEqual(block.size, 144)
    self.assertEqual(block.binding, 0)
    self.assertEqual(block.descriptorSet, 0)
    self.assertEqual(self._blocks(block.members), [
        (b'mvp', 'Mat4', 0, 64, [], []),
        (b'opacity', 'Float', 64, 4, [], []),
        (b'offsets', 'Vec2', 80, 48, [3], []),
        (b'light', 'Struct', 128, 16, [], [
            (b'at', 'Vec3', 0, 12, [], []),
            (b'power', 'Float', 12, 4, [], [])]),
    ])
    matrix = block.members[0]
    self.assertIsInstance(matrix, QShaderDescription.BlockVariable)
    self.assertEqual(matrix.matrixStride, 16)
    self.assertIs(matrix.matrixIsRowMajor, False)
    self.assertEqual(matrix.arrayStride, 0)

  def test_the_samplers_and_images_of_a_fragment_shader(self) -> None:
    """The description names a sampler with its binding, and a texture
    and a sampler the shader names apart each in a list of its own."""
    described = self._described(_FRAGMENT)
    self.assertEqual(
        self._variables(described.combinedImageSamplers()),
        [(b'tex', 'Sampler2D', -1, 1, 0)])
    self.assertEqual(
        self._variables(described.separateImages()),
        [(b'plain', 'Image2D', -1, 2, 0)])
    self.assertEqual(
        self._variables(described.separateSamplers()),
        [(b'how', 'Sampler', -1, 3, 0)])
    self.assertEqual(
        self._variables(described.inputVariables()),
        [(b'v_color', 'Vec3', 0, -1, -1)])
    self.assertEqual(
        self._variables(described.outputVariables()),
        [(b'fragColor', 'Vec4', 0, -1, -1)])
    read = described.inputBuiltinVariables()
    self.assertEqual(
        [one.type.name for one in read], ['FragCoordBuiltin'])
    self.assertEqual(len(described.uniformBlocks()), 0)

  def test_the_storage_of_a_compute_shader(self) -> None:
    """The description of a compute shader names its storage block with
    the bytes that are known and the stride of the array at its end, the
    image it reads with its format, and the size of a work group."""
    from cutienator.QtGui import QShaderDescription
    described = self._described(_COMPUTE)
    self.assertEqual(described.computeShaderLocalSize(), (256, 16, 1))
    blocks = described.storageBlocks()
    self.assertEqual(len(blocks), 1)
    block = blocks[0]
    self.assertIsInstance(block, QShaderDescription.StorageBlock)
    self.assertEqual(bytes(block.blockName), b'StuffSsbo')
    self.assertEqual(bytes(block.instanceName), b'sbuf')
    self.assertEqual(block.knownSize, 16)
    self.assertEqual(block.binding, 0)
    self.assertEqual(block.descriptorSet, 0)
    self.assertEqual(block.runtimeArrayStride, 16)
    self.assertIsInstance(
        block.qualifierFlags, QShaderDescription.QualifierFlags)
    self.assertEqual(block.qualifierFlags.value, 0)
    self.assertEqual(self._blocks(block.members), [
        (b'whatever', 'Vec4', 0, 16, [], []),
        (b'stuff', 'Struct', 16, 0, [0], [
            (b'a', 'Vec2', 0, 8, [], []), (b'b', 'Vec2', 8, 8, [], [])]),
    ])
    images = described.storageImages()
    self.assertEqual(
        self._variables(images), [(b'inputImage', 'Image2D', -1, 1, 0)])
    self.assertIs(
        images[0].imageFormat,
        QShaderDescription.ImageFormat.ImageFormatRgba8)
    self.assertIsInstance(
        images[0].imageFlags, QShaderDescription.ImageFlags)
    self.assertTrue(
        images[0].imageFlags == QShaderDescription.ImageFlag.ReadOnlyImage)
    read = described.inputBuiltinVariables()
    self.assertEqual(
        [(one.type.name, one.varType.name) for one in read],
        [('GlobalInvocationIdBuiltin', 'Uint3')])

  def test_what_tessellation_shaders_say(self) -> None:
    """The description of a tessellation control shader says how many
    corners it gives out, and that of a tessellation evaluation shader
    what it divides, in which direction and how spaced."""
    from cutienator.QtGui import QShaderDescription as D
    control = self._described(_CONTROL)
    self.assertEqual(control.tessellationOutputVertexCount(), 3)
    self.assertEqual(control.tessellationMode().value, 0)
    written = control.outputBuiltinVariables()
    self.assertEqual(
        sorted((one.type.name, [*one.arrayDims]) for one in written),
        [('PositionBuiltin', []), ('TessLevelInnerBuiltin', [2]),
         ('TessLevelOuterBuiltin', [4])])
    evaluation = self._described(_EVALUATION)
    self.assertEqual(evaluation.tessellationOutputVertexCount(), 0)
    self.assertIs(
        evaluation.tessellationMode(),
        D.TessellationMode.TrianglesTessellationMode)
    self.assertIs(
        evaluation.tessellationWindingOrder(),
        D.TessellationWindingOrder.CcwTessellationWindingOrder)
    self.assertIs(
        evaluation.tessellationPartitioning(),
        D.TessellationPartitioning.FractionalOddTessellationPartitioning)
    read = evaluation.inputBuiltinVariables()
    self.assertEqual(
        sorted(one.type.name for one in read),
        ['PositionBuiltin', 'TessCoordBuiltin'])

  def test_a_block_of_push_constants(self) -> None:
    """The description names a block of push constants with its size
    and its variables."""
    from cutienator.QtGui import QShaderDescription
    blocks = self._described(_PUSH).pushConstantBlocks()
    self.assertEqual(len(blocks), 1)
    self.assertIsInstance(blocks[0], QShaderDescription.PushConstantBlock)
    self.assertEqual(bytes(blocks[0].name), b'pc')
    self.assertEqual(blocks[0].size, 20)
    self.assertEqual(self._blocks(blocks[0].members), [
        (b'tint', 'Vec4', 0, 16, [], []),
        (b'gain', 'Float', 16, 4, [], [])])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The description as a whole   # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_description_as_json_and_as_the_bytes_of_qt(self) -> None:
    """'toJson' gives the description as the text of a JSON document;
    'serialize' writes it into a stream in Qt's own bytes, and
    'deserialize' reads the same description back, with the number of
    the form it was written in."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QBuffer, QByteArray, QDataStream
    from cutienator.QtCore import QIODeviceBase
    from cutienator.QtGui import QShaderDescription
    described = self._described(_VERTEX)
    text = described.toJson()
    self.assertIsInstance(text, QByteArray)
    document = json.loads(bytes(text))
    self.assertEqual(
        sorted(one['name'] for one in document['inputs']),
        ['color', 'position'])
    self.assertEqual(document['uniformBlocks'][0]['blockName'], 'buf')
    self.assertEqual(document['uniformBlocks'][0]['size'], 144)
    buffer = QBuffer()
    self.assertTrue(buffer.open(QIODeviceBase.OpenModeFlag.ReadWrite))
    stream = QDataStream(buffer)
    self.assertIsNone(described.serialize(stream, 9))
    self.assertGreater(buffer.size(), 100)
    buffer.seek(0)
    back = QShaderDescription.deserialize(QDataStream(buffer), 9)
    self.assertIsInstance(back, QShaderDescription)
    self.assertIsNot(back, described)
    self.assertIs(back.isValid(), True)
    self.assertTrue(back == described)
    self.assertEqual(json.loads(bytes(back.toJson())), document)
    nothing = QBuffer()
    nothing.open(QIODeviceBase.OpenModeFlag.ReadWrite)
    empty = QShaderDescription.deserialize(QDataStream(nothing), 9)
    self.assertIs(empty.isValid(), False)
    for wrong in ((None, 9), (stream,), (stream, 'nine'), (9, stream),
                  (stream, None), (buffer, 9)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        described.serialize(*wrong)
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        QShaderDescription.deserialize(*wrong)

  def test_descriptions_are_compared_and_copied(self) -> None:
    """Two descriptions are equal where they say the same, by Qt's
    '=='; a copy is an object of its own that says the same; anything
    else is not equal."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QShaderDescription
    described = self._described(_VERTEX)
    self.assertTrue(described == self._described(_VERTEX))
    self.assertFalse(described != self._described(_VERTEX))
    self.assertFalse(described == self._described(_FRAGMENT))
    self.assertTrue(described != self._described(_FRAGMENT))
    self.assertFalse(described == QShaderDescription())
    self.assertTrue(QShaderDescription() == QShaderDescription())
    self.assertFalse(described == 3)
    self.assertTrue(described != 3)
    self.assertFalse(described == None)  # noqa: E711
    twins = (QShaderDescription(described), copy.copy(described),
             copy.deepcopy(described))
    for twin in twins:
      self.assertIsInstance(twin, QShaderDescription)
      self.assertIsNot(twin, described)
      self.assertTrue(twin == described)
      self.assertIsNone(twin.detach())
      self.assertTrue(twin == described)
      self.assertEqual(len(twin.uniformBlocks()), 1)
    for wrong in ((3,), (None,), ('text',), (described, described)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        QShaderDescription(*wrong)

  def test_a_shader_gives_and_takes_its_description(self) -> None:
    """'QShader.description' gives a copy of what the shader says it
    reads and writes; 'setDescription' hands the shader another, and
    changes that QShader alone."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShader, QShaderDescription
    shader = QShader.fromSerialized(QByteArray(_FRAGMENT))
    before = QShader(shader)
    own = shader.description()
    self.assertIsInstance(own, QShaderDescription)
    self.assertIsNot(own, shader.description())
    self.assertTrue(own == shader.description())
    other = self._described(_VERTEX)
    self.assertFalse(own == other)
    self.assertIsNone(shader.setDescription(other))
    self.assertTrue(shader.description() == other)
    self.assertEqual(len(shader.description().inputVariables()), 2)
    self.assertTrue(before.description() == own)
    self.assertEqual(len(before.description().inputVariables()), 1)
    self.assertTrue(shader.isValid())
    shader.setDescription(QShaderDescription())
    self.assertIs(shader.description().isValid(), False)
    for wrong in (None, 3, 'text', QByteArray(_VERTEX), shader):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        shader.setDescription(wrong)

  def test_what_a_description_gives_is_a_copy(self) -> None:
    """A list a description gives, and a struct of that list, are
    copies: changing either changes nothing in the description."""
    described = self._described(_VERTEX)
    inputs = described.inputVariables()
    first = inputs[0]
    location = first.location
    first.location = 77
    first.name = self._value('bytes:changed')
    self.assertEqual(first.location, 77)
    self.assertEqual(inputs[0].location, location)
    self.assertEqual(described.inputVariables()[0].location, location)
    self.assertNotEqual(
        bytes(described.inputVariables()[0].name), b'changed')
    block = described.uniformBlocks()[0]
    block.members = []
    self.assertEqual(len(block.members), 0)
    self.assertEqual(len(described.uniformBlocks()[0].members), 4)
    self.assertTrue(described == self._described(_VERTEX))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The six structs  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_every_data_member_is_read_and_written(self) -> None:
    """Each data member of the six structs holds in a struct just made
    what Qt's declaration says, and holds what is written to it
    afterwards, with the others untouched."""
    from cutienator.QtGui import QShaderDescription
    count = 0
    for name, _, members in _STRUCTS:
      cls = getattr(QShaderDescription, name)
      made = cls()
      for member, fresh, __ in members:
        self.assertEqual(
            self._plain(getattr(made, member)),
            self._plain(self._value(fresh)), '%s.%s' % (name, member))
      for member, fresh, written in members:
        value = self._value(written)
        self.assertNotEqual(
            self._plain(value), self._plain(self._value(fresh)), member)
        setattr(made, member, value)
        self.assertEqual(
            self._plain(getattr(made, member)), self._plain(value),
            '%s.%s' % (name, member))
        self.assertIs(
            type(getattr(made, member)), type(value),
            '%s.%s' % (name, member))
        count += 1
      for member, _, written in members:
        self.assertEqual(
            self._plain(getattr(made, member)),
            self._plain(self._value(written)), '%s.%s' % (name, member))
    self.assertEqual(count, 39)

  def test_a_member_that_is_a_class_of_qt_is_read_in_place(self) -> None:
    """A byte array or a list a struct holds is given as the member
    itself: a change made through it changes the struct, and it keeps
    the struct alive. A list of Python is taken where a list is
    written."""
    from cutienator.QtCore import QByteArray, QList
    from cutienator.QtGui import QShaderDescription
    variable = QShaderDescription.InOutVariable()
    variable.name = QByteArray(b'position')
    name = variable.name
    self.assertIsNot(name, variable.name)
    name.append(QByteArray(b'!'))
    self.assertEqual(bytes(variable.name), b'position!')
    variable.arrayDims = [2, 3]
    self.assertIsInstance(variable.arrayDims, QList[int])
    variable.arrayDims.append(9)
    self.assertEqual([*variable.arrayDims], [2, 3, 9])
    variable.arrayDims = (5,)
    self.assertEqual([*variable.arrayDims], [5])
    inner = QShaderDescription.BlockVariable()
    inner.name = QByteArray(b'inner')
    deep = QShaderDescription.BlockVariable()
    deep.name = QByteArray(b'deep')
    inner.structMembers = [deep]
    variable.structMembers = [inner, QShaderDescription.BlockVariable()]
    held = variable.structMembers
    self.assertIsInstance(
        held, QList[QShaderDescription.BlockVariable])
    self.assertEqual(len(held), 2)
    self.assertEqual(bytes(held[0].name), b'inner')
    self.assertEqual(bytes(held[0].structMembers[0].name), b'deep')
    held.append(deep)
    self.assertEqual(len(variable.structMembers), 3)
    deep.name = QByteArray(b'changed afterwards')
    self.assertEqual(bytes(variable.structMembers[2].name), b'deep')
    dims = variable.arrayDims
    del variable, held, name
    self.assertEqual([*dims], [5])

  def test_structs_are_compared_and_copied(self) -> None:
    """Two structs of one class are equal where every data member is,
    by Qt's '=='; a copy is an object of its own; anything else is not
    equal."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QShaderDescription
    for name, _, members in _STRUCTS:
      cls = getattr(QShaderDescription, name)
      plain, other = cls(), cls()
      self.assertTrue(plain == other, name)
      self.assertFalse(plain != other, name)
      self.assertIsNot(plain, other)
      for member, fresh, written in members:
        which = '%s.%s' % (name, member)
        changed = cls()
        setattr(changed, member, self._value(written))
        self.assertFalse(changed == plain, which)
        self.assertTrue(changed != plain, which)
        twins = (cls(changed), copy.copy(changed), copy.deepcopy(changed))
        for twin in twins:
          self.assertIsInstance(twin, cls)
          self.assertIsNot(twin, changed)
          self.assertTrue(twin == changed, which)
        setattr(changed, member, self._value(fresh))
        self.assertTrue(changed == plain, which)
        for twin in twins:
          self.assertFalse(twin == changed, which)
      self.assertFalse(plain == 3, name)
      self.assertTrue(plain != 3, name)
      self.assertFalse(plain == None, name)  # noqa: E711
      for wrong in ((3,), (None,), (plain, plain),
                    (QShaderDescription(),)):
        with self.assertRaises(DispatchException, msg=repr(wrong)):
          cls(*wrong)
    block = QShaderDescription.BlockVariable()
    variable = QShaderDescription.InOutVariable()
    self.assertFalse(block == variable)
    self.assertTrue(block != variable)
    with self.assertRaises(DispatchException):
      QShaderDescription.InOutVariable(block)

  def test_a_value_of_another_type_is_refused(self) -> None:
    """Writing a data member takes what the member holds and nothing
    else: anything else is refused in Python, and the member keeps what
    it held. No data member can be removed."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.desc import ProtectedError
    from cutienator.QtCore import QByteArray, QList
    from cutienator.QtGui import QShaderDescription as D
    wrongs = {
        'bytes': ('text', 3, None, QList[int]([1])),
        'int': ('1', 1.5, None, QByteArray(b'1')),
        'bool': (1, 0, 'True', None),
        'enum': (3, 'Vec4', None, D.ImageFlag.ReadOnlyImage, 1.0),
        'flags': (1, 'ReadOnlyImage', None, D.VariableType.Vec2),
        'ints': ('ab', 3, None, QByteArray(b'12'), {1, 2}),
        'blocks': ('ab', 3, None, QList[int]([1]), D.BlockVariable()),
    }
    count = 0
    for name, _, members in _STRUCTS:
      cls = getattr(D, name)
      made = cls()
      for member, fresh, written in members:
        if isinstance(fresh, bool):
          kind = 'bool'
        elif isinstance(fresh, int):
          kind = 'int'
        else:
          kind = fresh.partition(':')[0]
          if kind not in wrongs:
            kind = 'enum'
        setattr(made, member, self._value(written))
        for wrong in wrongs[kind]:
          with self.assertRaises(
              TypeException, msg='%s.%s = %r' % (name, member, wrong)):
            setattr(made, member, wrong)
          count += 1
        self.assertEqual(
            self._plain(getattr(made, member)),
            self._plain(self._value(written)), '%s.%s' % (name, member))
        with self.assertRaises(ProtectedError):
          delattr(made, member)
    self.assertGreater(count, 150)
    variable = D.InOutVariable()
    with self.assertRaises(TypeError):
      variable.arrayDims = ['a']
    with self.assertRaises(TypeError):
      variable.structMembers = [3]
    self.assertEqual([*variable.arrayDims], [])
    self.assertEqual(len(variable.structMembers), 0)

  def test_the_lists_of_the_six_structs(self) -> None:
    """'QList' of each of the six structs is a list a program makes of
    structs; it holds copies, and gives copies."""
    from cutienator.QtCore import QList
    from cutienator.QtGui import QShaderDescription
    for name, _, members in _STRUCTS:
      cls = getattr(QShaderDescription, name)
      member, _, written = members[-1]
      changed = cls()
      setattr(changed, member, self._value(written))
      made = QList[cls]([cls(), changed])
      self.assertIsInstance(made, QList[cls], name)
      self.assertEqual(len(made), 2, name)
      self.assertIsInstance(made[1], cls, name)
      self.assertIsNot(made[1], changed, name)
      self.assertTrue(made[0] == cls(), name)
      self.assertTrue(made[1] == changed, name)
      setattr(changed, member, self._value(members[-1][1]))
      self.assertFalse(made[1] == changed, name)
      made.append(cls())
      self.assertEqual(len(made), 3, name)
      self.assertEqual(len([*made]), 3, name)
