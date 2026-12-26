"""
TestLedgerEldritchShaderForms tests what was written by hand on
2026-12-14 so that a program can see which forms a baked shader holds
and read, add and remove one: the value classes QShaderVersion,
QShaderCode and QShaderKey of QtGui, the list 'QList[QShaderKey]', and
'availableShaders', 'shader', 'setShader' and 'removeShader' of QShader.
They run against the real target files, on a shader Qt's tool 'qsb'
baked.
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
  from typing import Any

#  The class, the stem of its class file and of its ritual file; for
#  QShader also those of the two structs Qt writes inside it.
_CLASSES = (
  ('QShaderVersion', '_q_shader_version', 'q_shader_version'),
  ('QShaderCode', '_q_shader_code', 'q_shader_code'),
  ('QShaderKey', '_q_shader_key', 'q_shader_key'),
  ('QShader', '_q_shader', 'q_shader',
   'q_shader__separate_to_combined_image_sampler_mapping',
   'q_shader__native_shader_info'),
)

#  A fragment shader as Qt's tool 'qsb' baked it, of this source:
#    #version 440
#    layout(location = 0) out vec4 fragColor;
#    void main() { fragColor = vec4(1.0, 0.5, 0.0, 1.0); }
#  It holds one form: SPIR-V of version 100, the standard variant.
_FRAGMENT = base64.b64decode("""
AAAB83ictZHPSoJBFMV/zozfp35qlqA7MVoa0iJDEExw0cadTyCIIlSC9QA9dptI
zv1mpBfowDD3nnvuufMHqAOBEhXghh0nNuxZcuSVI6ek+I3gH6DRwvYPtfDuLlep
oEY7stc4Exdktr+s1qvxx+d2/Dh5UL2NvxhekdnJtd42h3fxum8Hb1yufoJxg+jf
xeGAW7w5Ke7hyYAh0CdYn3J5DAnUwLTiZzGXp7gRwbQNc/96TnlRjrvkzTj/ntx8
WrFHOtUUP1G186T/kv83jiowx9tM9f1QYVo+aUj3TjgDR/salg==
""")

#  The first four bytes of SPIR-V, as a machine of Intel writes them.
_SPIRV = b'\x03\x02\x23\x07'


class TestLedgerEldritchShaderForms(BaseTest):
  """The forms a baked shader holds: their keys and their code."""

  @staticmethod
  def _shader() -> Any:
    """The fragment shader, a QShader."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShader
    return QShader.fromSerialized(QByteArray(_FRAGMENT))

  @staticmethod
  def _glsl(version: int = 440) -> Any:
    """A key naming GLSL of a version, the standard variant."""
    from cutienator.QtGui import QShader, QShaderKey, QShaderVersion
    return QShaderKey(QShader.Source.GlslShader, QShaderVersion(version))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_program_makes_the_three(self) -> None:
    """QShaderVersion, QShaderCode and QShaderKey are value classes of
    QtGui a program makes, each going by Qt's name."""
    import cutienator.QtGui as QtGui
    from cutienator.cute import CuteMixin
    for name, *_ in _CLASSES:
      cls = getattr(QtGui, name)
      self.assertTrue(issubclass(cls, CuteMixin), name)
      self.assertEqual(cls.__qt_class__, name)
      self.assertIn(name, QtGui.__all__)
      self.assertIsInstance(cls(), cls, name)
    self.assertEqual(QtGui.QShaderVersion.Flag.GlslEs.value, 1)
    self.assertIs(QtGui.QShaderVersion.Flags, QtGui.QShaderVersion.Flag)

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual the four class files name is in a sigil file of
    its class, and every sigil there is named by the class file."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    count = 0
    for name, classStem, *ritualStems in _CLASSES:
      path = os.path.join(package, 'QtGui', '%s.py' % classStem)
      with open(path) as file:
        named = set(re.findall(r"'(ritual_cute_\w+)'", file.read()))
      sigils = set()
      for ritualStem in ritualStems:
        path = os.path.join(
            package, 'occult', 'rituals', 'QtGuiRituals',
            '%s.json' % ritualStem)
        with open(path) as file:
          #  Its QMetaType is asked for by QMetaType.
          sigils |= {one for one in json.load(file)['sigils']
                     if not one.startswith('ritual_meta_type_')}
      self.assertTrue(named, name)
      #  Those of a list for Qt's meta-type system are found by the name
      #  of the one making it; see 'CuteContainer.getMetaRitual'.
      sigils = {each for each in sigils if '_list_meta_' not in each}
      self.assertEqual(named, sigils, name)
      count += len(named)
    self.assertGreaterEqual(count, 50)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QShaderVersion   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_shader_version_holds_a_number_and_flags(self) -> None:
    """A QShaderVersion is made of nothing, of a number, or of a number
    and flags; each can be changed, and a copy is its own."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QShaderVersion
    flag = QShaderVersion.Flag
    plain = QShaderVersion()
    self.assertEqual(plain.version(), 100)
    self.assertEqual(plain.flags().value, 0)
    desktop = QShaderVersion(440)
    self.assertEqual(desktop.version(), 440)
    self.assertEqual(desktop.flags().value, 0)
    embedded = QShaderVersion(300, flag.GlslEs)
    self.assertEqual(embedded.version(), 300)
    self.assertIsInstance(embedded.flags(), QShaderVersion.Flags)
    self.assertTrue(embedded.flags() == flag.GlslEs)
    self.assertIsNone(desktop.setVersion(450))
    self.assertIsNone(desktop.setFlags(flag.GlslEs))
    self.assertEqual(desktop.version(), 450)
    self.assertEqual(desktop.flags().value, 1)
    desktop.setFlags(QShaderVersion.Flags(0))
    self.assertEqual(desktop.flags().value, 0)
    twins = (QShaderVersion(desktop), copy.copy(desktop),
             copy.deepcopy(desktop))
    desktop.setVersion(120)
    for twin in twins:
      self.assertIsNot(twin, desktop)
      self.assertEqual(twin.version(), 450)
    for wrong in (('440',), (440, 1.5), (440, flag.GlslEs, 3), (None,),
                  (4.4,)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        QShaderVersion(*wrong)
    for call, wrong in ((desktop.setVersion, 'new'),
                        (desktop.setVersion, None),
                        (desktop.setFlags, None),
                        (desktop.setFlags, desktop)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        call(wrong)

  def test_shader_versions_are_compared_as_qt_does(self) -> None:
    """Two versions are equal where the number and the flags are; one
    is less by the number first, and with the same number where it has
    no flags and the other has. Anything else is not equal. A number is
    made a version for the order alone, as C++ does (the ledger's P204)."""
    from cutienator.QtGui import QShaderVersion
    flag = QShaderVersion.Flag
    low, high = QShaderVersion(300), QShaderVersion(440)
    embedded = QShaderVersion(300, flag.GlslEs)
    self.assertTrue(low == QShaderVersion(300))
    self.assertFalse(low != QShaderVersion(300))
    self.assertTrue(low != embedded)
    self.assertFalse(low == embedded)
    self.assertFalse(low == 300)
    self.assertTrue(low != 300)
    self.assertFalse(low == None)  # noqa: E711
    self.assertTrue(low < high)
    self.assertFalse(high < low)
    self.assertTrue(high > low)
    self.assertFalse(low < QShaderVersion(300))
    self.assertTrue(low < embedded)
    self.assertFalse(embedded < low)
    self.assertTrue(embedded < high)
    self.assertEqual(
        [one.version() for one in sorted([high, embedded, low])],
        [300, 300, 440])
    self.assertEqual(sorted([high, embedded, low])[0].flags().value, 0)
    self.assertTrue(low < 440)
    self.assertFalse(low < 300)
    with self.assertRaises(TypeError):
      low < 'x'
    with self.assertRaises(TypeError):
      low <= high

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QShaderCode  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_shader_code_holds_code_and_the_name_it_begins_at(
      self) -> None:
    """A QShaderCode is made of nothing, of code, or of code and the
    name of the function it begins at; each can be changed; two are
    equal where both are."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShaderCode
    text = b'void main() { }'
    empty = QShaderCode()
    self.assertIsInstance(empty.shader(), QByteArray)
    self.assertEqual(bytes(empty.shader()), b'')
    self.assertEqual(bytes(empty.entryPoint()), b'')
    only = QShaderCode(QByteArray(text))
    self.assertEqual(bytes(only.shader()), text)
    self.assertEqual(bytes(only.entryPoint()), b'')
    whole = QShaderCode(QByteArray(text), QByteArray(b'main'))
    self.assertEqual(bytes(whole.shader()), text)
    self.assertEqual(bytes(whole.entryPoint()), b'main')
    self.assertTrue(whole != only)
    self.assertFalse(whole == only)
    self.assertIsNone(only.setEntryPoint(QByteArray(b'main')))
    self.assertTrue(whole == only)
    self.assertIsNone(only.setShader(QByteArray(b'other')))
    self.assertEqual(bytes(only.shader()), b'other')
    self.assertTrue(whole != only)
    self.assertTrue(QShaderCode() == empty)
    self.assertFalse(whole == text)
    self.assertFalse(whole == None)  # noqa: E711
    twins = (QShaderCode(whole), copy.copy(whole), copy.deepcopy(whole))
    whole.setShader(QByteArray(b'changed'))
    for twin in twins:
      self.assertIsNot(twin, whole)
      self.assertEqual(bytes(twin.shader()), text)
      self.assertEqual(bytes(twin.entryPoint()), b'main')
    #  The bytes of Python stand for a QByteArray, and a text does not.
    self.assertTrue(QShaderCode(text, b'main') == twins[0])
    for wrong in ((text.decode(),), (None,), (3,), (text, 'main'),
                  (QByteArray(text), None),
                  (QByteArray(text), QByteArray(), QByteArray())):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        QShaderCode(*wrong)
    for call in (whole.setShader, whole.setEntryPoint):
      for wrong in ('text', None, 3):
        with self.assertRaises(DispatchException, msg=repr(wrong)):
          call(wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QShaderKey   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_shader_key_names_a_language_a_version_and_a_variant(
      self) -> None:
    """A QShaderKey is made of nothing, or of a language and a version,
    with a variant or the standard one; each can be changed; the
    version it gives is a copy."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtGui import QShader, QShaderKey, QShaderVersion
    source, variant = QShader.Source, QShader.Variant
    plain = QShaderKey()
    self.assertIs(plain.source(), source.SpirvShader)
    self.assertIsInstance(plain.sourceVersion(), QShaderVersion)
    self.assertEqual(plain.sourceVersion().version(), 100)
    self.assertIs(plain.sourceVariant(), variant.StandardShader)
    glsl = QShaderKey(source.GlslShader, QShaderVersion(440))
    self.assertIs(glsl.source(), source.GlslShader)
    self.assertEqual(glsl.sourceVersion().version(), 440)
    self.assertIs(glsl.sourceVariant(), variant.StandardShader)
    batched = QShaderKey(
        source.GlslShader, QShaderVersion(300, QShaderVersion.Flag.GlslEs),
        variant.BatchableVertexShader)
    self.assertIs(batched.sourceVariant(), variant.BatchableVertexShader)
    self.assertEqual(batched.sourceVersion().flags().value, 1)
    self.assertIsNone(glsl.setSource(source.HlslShader))
    self.assertIsNone(glsl.setSourceVersion(QShaderVersion(50)))
    self.assertIsNone(
        glsl.setSourceVariant(variant.HdrCapableFragmentShader))
    self.assertIs(glsl.source(), source.HlslShader)
    self.assertEqual(glsl.sourceVersion().version(), 50)
    self.assertIs(glsl.sourceVariant(), variant.HdrCapableFragmentShader)
    #  The version given is a copy; the key keeps a copy of what it took.
    held = glsl.sourceVersion()
    self.assertIsNot(glsl.sourceVersion(), held)
    held.setVersion(60)
    self.assertEqual(glsl.sourceVersion().version(), 50)
    taken = QShaderVersion(51)
    glsl.setSourceVersion(taken)
    taken.setVersion(52)
    self.assertEqual(glsl.sourceVersion().version(), 51)
    twins = (QShaderKey(glsl), copy.copy(glsl), copy.deepcopy(glsl))
    glsl.setSource(source.MslShader)
    for twin in twins:
      self.assertIsNot(twin, glsl)
      self.assertIs(twin.source(), source.HlslShader)
      self.assertEqual(twin.sourceVersion().version(), 51)
    #  A number is a version by itself, as in C++ (P198).
    self.assertEqual(
        QShaderKey(source.GlslShader, 440).sourceVersion().version(), 440)
    glsl.setSourceVersion(330)
    self.assertEqual(glsl.sourceVersion().version(), 330)
    for wrong in ((source.GlslShader,), (source.GlslShader, '440'),
                  (None, QShaderVersion(440)), (QShaderVersion(440),),
                  (source.GlslShader, QShaderVersion(440), None),
                  (source.GlslShader, QShaderVersion(440),
                   variant.StandardShader, 0)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        QShaderKey(*wrong)
    for call, wrong in ((glsl.setSource, None),
                        (glsl.setSource, QShaderVersion()),
                        (glsl.setSourceVersion, '440'),
                        (glsl.setSourceVersion, None),
                        (glsl.setSourceVariant, None)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        call(wrong)

  def test_shader_keys_are_compared_as_qt_does(self) -> None:
    """Two keys are equal where the language, the version and the
    variant are; one stands before another by the language first, then
    the version, then the variant."""
    from cutienator.QtGui import QShader, QShaderKey, QShaderVersion
    source, variant = QShader.Source, QShader.Variant
    spirv = QShaderKey()
    glsl = self._glsl(440)
    older = self._glsl(330)
    batched = QShaderKey(
        source.GlslShader, QShaderVersion(440),
        variant.BatchableVertexShader)
    self.assertTrue(glsl == self._glsl(440))
    self.assertFalse(glsl != self._glsl(440))
    self.assertTrue(glsl != older)
    self.assertTrue(glsl != batched)
    self.assertFalse(glsl == batched)
    self.assertFalse(glsl == 440)
    self.assertFalse(glsl == None)  # noqa: E711
    self.assertTrue(spirv < glsl)
    self.assertFalse(glsl < spirv)
    self.assertTrue(glsl > spirv)
    self.assertTrue(older < glsl)
    self.assertTrue(glsl < batched)
    self.assertFalse(batched < glsl)
    self.assertFalse(glsl < self._glsl(440))
    ordered = sorted([batched, glsl, spirv, older])
    self.assertTrue(ordered[0] == spirv)
    self.assertTrue(ordered[1] == older)
    self.assertTrue(ordered[2] == glsl)
    self.assertTrue(ordered[3] == batched)
    with self.assertRaises(TypeError):
      glsl < 440

  def test_a_list_of_shader_keys(self) -> None:
    """'QList[QShaderKey]' is the list of keys: made of a list of
    Python, counted, read by place and gone through."""
    from cutienator.QtCore import QList
    from cutienator.QtGui import QShader, QShaderKey
    glsl, older = self._glsl(440), self._glsl(330)
    keys = QList[QShaderKey]([glsl, older, QShaderKey()])
    self.assertEqual(len(keys), 3)
    self.assertIsInstance(keys[0], QShaderKey)
    self.assertTrue(keys[0] == glsl)
    self.assertTrue(keys[1] == older)
    self.assertIs(keys[2].source(), QShader.Source.SpirvShader)
    self.assertEqual(
        [key.sourceVersion().version() for key in keys], [440, 330, 100])
    self.assertEqual(len(QList[QShaderKey]()), 0)
    with self.assertRaises(Exception):
      QList[QShaderKey]([glsl, 440])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The forms of a shader   # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_baked_shader_gives_its_keys_and_its_forms(self) -> None:
    """'availableShaders' gives the keys of the forms a baked shader
    holds, here the one of SPIR-V; 'shader' gives the form a key names,
    whose bytes begin as SPIR-V does, and one that holds nothing for a
    key the shader has no form of."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QList
    from cutienator.QtGui import QShader, QShaderCode, QShaderKey
    shader = self._shader()
    self.assertTrue(shader.isValid())
    keys = shader.availableShaders()
    self.assertIsInstance(keys, QList[QShaderKey])
    self.assertEqual(len(keys), 1)
    key = keys[0]
    self.assertIsInstance(key, QShaderKey)
    self.assertIs(key.source(), QShader.Source.SpirvShader)
    self.assertEqual(key.sourceVersion().version(), 100)
    self.assertIs(key.sourceVariant(), QShader.Variant.StandardShader)
    self.assertTrue(key == QShaderKey())
    code = shader.shader(key)
    self.assertIsInstance(code, QShaderCode)
    held = bytes(code.shader())
    self.assertGreater(len(held), 100)
    self.assertEqual(held[:4], _SPIRV)
    self.assertEqual(len(held) % 4, 0)
    self.assertEqual(bytes(code.entryPoint()), b'main')
    self.assertTrue(shader.shader(QShaderKey()) == code)
    absent = shader.shader(self._glsl())
    self.assertIsInstance(absent, QShaderCode)
    self.assertEqual(bytes(absent.shader()), b'')
    self.assertTrue(absent == QShaderCode())
    self.assertEqual(len(QShader().availableShaders()), 0)
    for wrong in (None, 3, code, 'key'):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        shader.shader(wrong)
    with self.assertRaises(DispatchException):
      shader.shader()

  def test_a_form_is_added_and_removed_in_one_shader_alone(self) -> None:
    """'setShader' puts a form at a key and 'removeShader' takes it
    away, in the QShader it is called on: a copy made before keeps what
    it held, and the two are equal again once the form is gone."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShaderCode, QShaderKey
    shader = self._shader()
    twin = copy.copy(shader)
    self.assertTrue(shader == twin)
    glsl = self._glsl()
    text = b'#version 440\nvoid main() { }\n'
    code = QShaderCode(QByteArray(text), QByteArray(b'main'))
    self.assertIsNone(shader.setShader(glsl, code))
    self.assertEqual(len(shader.availableShaders()), 2)
    self.assertEqual(len(twin.availableShaders()), 1)
    self.assertTrue(shader != twin)
    self.assertTrue(shader.shader(glsl) == code)
    self.assertEqual(bytes(shader.shader(glsl).shader()), text)
    self.assertEqual(bytes(twin.shader(glsl).shader()), b'')
    #  Qt keeps the keys sorted: SPIR-V stands before GLSL.
    keys = shader.availableShaders()
    self.assertTrue(keys[0] == QShaderKey())
    self.assertTrue(keys[1] == glsl)
    #  The shader keeps copies of what it took.
    code.setShader(QByteArray(b'changed'))
    self.assertEqual(bytes(shader.shader(glsl).shader()), text)
    #  Another form at the same key takes its place.
    shader.setShader(glsl, code)
    self.assertEqual(len(shader.availableShaders()), 2)
    self.assertEqual(bytes(shader.shader(glsl).shader()), b'changed')
    #  It goes through the bytes of a '.qsb' file and comes back.
    from cutienator.QtGui import QShader
    again = QShader.fromSerialized(shader.serialized())
    self.assertEqual(len(again.availableShaders()), 2)
    self.assertEqual(bytes(again.shader(glsl).shader()), b'changed')
    self.assertIsNone(shader.removeShader(glsl))
    self.assertEqual(len(shader.availableShaders()), 1)
    self.assertTrue(shader == twin)
    self.assertIsNone(shader.removeShader(glsl))
    self.assertEqual(len(shader.availableShaders()), 1)
    for wrong in ((glsl,), (glsl, None), (None, code), (code, glsl),
                  (glsl, 'code'), (glsl, code, code)):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        shader.setShader(*wrong)
    for wrong in (None, code, 3):
      with self.assertRaises(DispatchException, msg=repr(wrong)):
        shader.removeShader(wrong)
