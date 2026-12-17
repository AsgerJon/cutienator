"""
TestLedgerEldritchShaderBaker tests QShaderBaker, the class of Qt that makes
a QShader of the source of a shader while the program runs. Qt declares it in
'rhi/qshaderbaker.h', beside QRhi; it was written by hand on 2026-12-17 (the
ledger's P95). What each test expects was first seen with Qt 6.12.0. Qt says
'Failed to parse shader' in a warning wherever a source has an error in it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import tempfile
import threading
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.QtCore import QBuffer, QByteArray, QFile, QIODevice, QSize
from cutienator.QtGui import QRhi, QRhiColorAttachment, QRhiShaderStage
from cutienator.QtGui import QRhiTexture, QRhiVertexInputLayout, QShader
from cutienator.QtGui import QRhiTextureRenderTargetDescription
from cutienator.QtGui import QShaderDescription, QShaderVersion
from cutienator.QtShaderTools import QShaderBaker
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple

Source, Stage, Variant = QShader.Source, QShader.Stage, QShader.Variant
ES = QShaderVersion.Flag.GlslEs

FRAGMENT = b"""#version 440
layout(location = 0) in vec3 tint;
layout(location = 0) out vec4 color;
layout(std140, binding = 0) uniform buf { mat4 mvp; float opacity; };
void main() { color = vec4(tint, opacity); }
"""
VERTEX = b"""#version 440
layout(location = 0) in vec4 position;
layout(location = 1) in vec3 color;
layout(location = 0) out vec3 tint;
layout(std140, binding = 0) uniform buf { mat4 mvp; float opacity; };
void main() { tint = color; gl_Position = mvp * position; }
"""
COMPUTE = b"""#version 440
layout(local_size_x = 4) in;
layout(std430, binding = 0) buffer Numbers { float numbers[]; };
void main() { numbers[gl_GlobalInvocationID.x] *= 2.0; }
"""
EVALUATION = b"""#version 440
layout(triangles, fractional_odd_spacing, ccw) in;
layout(location = 0) in vec3 tint[];
void main() {
  gl_Position = gl_TessCoord.x * gl_in[0].gl_Position + vec4(tint[0], 0);
}
"""
CONTROL = b"""#version 440
layout(vertices = 3) out;
layout(location = 0) in vec3 taken[];
layout(location = 0) out vec3 given[];
void main() {
  gl_TessLevelOuter[0] = gl_TessLevelOuter[1] = gl_TessLevelOuter[2] = 2.0;
  gl_TessLevelInner[0] = 2.0;
  gl_out[gl_InvocationID].gl_Position = gl_in[gl_InvocationID].gl_Position;
  given[gl_InvocationID] = taken[gl_InvocationID];
}
"""
#  GLSL 100 of OpenGL ES has no 'textureSize', GLSL 330 has.
SIZED = b"""#version 440
layout(binding = 1) uniform sampler2D picture;
layout(location = 0) out vec4 color;
void main() { color = vec4(textureSize(picture, 0), 0, 1); }
"""
INCLUDING = b"""#version 440
#extension GL_GOOGLE_include_directive : enable
#include "half.glsl"
layout(location = 0) out vec4 color;
void main() { color = vec4(halfOf(1.0)); }
"""
HALF = b'float halfOf(float x) { return x / 2.0; }\n'
SPIRV = (Source.SpirvShader, 100)
MSL = (Source.MslShader, 12)


class _Device(QIODevice):
  """A device written in Python, giving the text it was made with."""

  def __init__(self, text: bytes) -> None:
    """Keeps the text and opens for reading."""
    super().__init__()
    self.text = text
    self.open(QIODevice.OpenModeFlag.ReadOnly)

  def readData(self, data: memoryview, size: int) -> int:
    """Gives the next 'size' bytes."""
    out, self.text = self.text[:size], self.text[size:]
    data[:len(out)] = out
    return len(out)


class _Failing(_Device):
  """A device that raises where it is read."""

  def readData(self, data: memoryview, size: int) -> int:
    """Raises."""
    raise RuntimeError('nothing to read')


class TestLedgerEldritchShaderBaker(BaseTest):
  """Tests of QShaderBaker."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """Looks whether this Qt has the package."""
    if 'QtShaderTools' not in Rituals.getInstalledParts():
      raise SkipTest('QtShaderTools is not installed here')

  @staticmethod
  def _baker(
      source: bytes = FRAGMENT,
      stage: Stage = Stage.FragmentStage,
      forms: Tuple = (SPIRV,),
      variants: Tuple = (Variant.StandardShader,),
  ) -> QShaderBaker:
    """A baker with all it needs."""
    baker = QShaderBaker()
    baker.setSourceString(source, stage)
    baker.setGeneratedShaders([*forms])
    baker.setGeneratedShaderVariants([*variants])
    return baker

  @staticmethod
  def _code(baker: QShaderBaker) -> bytes:
    """What the first form of the shader 'baker' makes is written as."""
    shader = baker.bake()
    if not shader.isValid():
      raise AssertionError(baker.errorMessage())
    key = [*shader.availableShaders()][0]
    return bytes(shader.shader(key).shader().data())

  def _assertBakes(self, baker: QShaderBaker, count: int = 1) -> None:
    """Bakes, and counts the shaders in it."""
    shader = baker.bake()
    self.assertTrue(shader.isValid(), baker.errorMessage())
    self.assertEqual(len([*shader.availableShaders()]), count)
    self.assertEqual(baker.errorMessage(), '')

  def _assertFails(self, baker: QShaderBaker, words: str) -> None:
    """Bakes, and looks for 'words' in the error."""
    self.assertFalse(baker.bake().isValid())
    self.assertIn(words, baker.errorMessage())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IT WRITES # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_each_language(self) -> None:
    """The four languages, each with its version, in one QShader."""
    forms = [
        (Source.SpirvShader, QShaderVersion(100)),
        (Source.GlslShader, QShaderVersion(300, ES)),
        (Source.GlslShader, QShaderVersion(330)),
        (Source.HlslShader, QShaderVersion(50)),
        (Source.MslShader, QShaderVersion(12))]
    baker = self._baker(forms=forms)
    self._assertBakes(baker, 5)
    shader = baker.bake()
    self.assertIs(shader.stage(), Stage.FragmentStage)
    found = {(key.source(), key.sourceVersion().version())
             for key in shader.availableShaders()}
    self.assertEqual(
        found, {(source, version.version()) for source, version in forms})

  def test_text(self) -> None:
    """The text of each language is of that language."""
    for source, version, words in (
        (Source.GlslShader, 330, b'#version 330'),
        (Source.GlslShader, QShaderVersion(300, ES), b'#version 300 es'),
        (Source.HlslShader, 50, b'cbuffer buf : register(b0)'),
        (Source.MslShader, 12, b'#include <metal_stdlib>')):
      with self.subTest(source=source, words=words):
        code = self._code(self._baker(forms=((source, version),)))
        self.assertIn(words, code)
    #  SPIR-V begins with a number of its own.
    self.assertEqual(self._code(self._baker())[:4], b'\x03\x02\x23\x07')

  def test_variants(self) -> None:
    """Each variant asked for is written in each form."""
    variants = (Variant.StandardShader, Variant.BatchableVertexShader)
    baker = self._baker(
        VERTEX, Stage.VertexStage, (SPIRV, MSL), variants)
    baker.setBatchableVertexShaderExtraInputLocation(5)
    self._assertBakes(baker, 4)
    found = {key.sourceVariant() for key in baker.bake().availableShaders()}
    self.assertEqual(found, {*variants})

  def test_description(self) -> None:
    """What the source declares is told by the QShader."""
    block, = self._baker().bake().description().uniformBlocks()
    self.assertEqual(bytes(block.blockName.data()), b'buf')
    self.assertEqual(block.size, 68)
    shader = self._baker(COMPUTE, Stage.ComputeStage).bake()
    size = shader.description().computeShaderLocalSize()
    self.assertEqual(tuple(size), (4, 1, 1))

  def test_saved(self) -> None:
    """A baked shader outlives its baker, is saved and read again."""
    shader = self._baker().bake()
    gc.collect()
    self.assertEqual(QShader.fromSerialized(shader.serialized()), shader)

  def test_pipeline(self) -> None:
    """Qt's rendering layer takes the shaders baked."""
    rhi = QRhi.create(QRhi.Implementation.Null, None)
    texture = rhi.newTexture(
        QRhiTexture.Format.RGBA8, QSize(8, 8), 1,
        QRhiTexture.Flag.RenderTarget)
    self.assertTrue(texture.create())
    target = rhi.newTextureRenderTarget(
        QRhiTextureRenderTargetDescription(QRhiColorAttachment(texture)))
    descriptor = target.newCompatibleRenderPassDescriptor()
    bindings = rhi.newShaderResourceBindings()
    self.assertTrue(bindings.create())
    pipeline = rhi.newGraphicsPipeline()
    pipeline.setVertexInputLayout(QRhiVertexInputLayout())
    pipeline.setShaderResourceBindings(bindings)
    pipeline.setRenderPassDescriptor(descriptor)
    self.assertFalse(pipeline.create())
    pipeline.setShaderStages([
        QRhiShaderStage(
            QRhiShaderStage.Type.Vertex,
            self._baker(VERTEX, Stage.VertexStage).bake()),
        QRhiShaderStage(
            QRhiShaderStage.Type.Fragment, self._baker().bake())])
    self.assertTrue(pipeline.create())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IS WRONG  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_error(self) -> None:
    """An error is told with its line, and the baker is used again."""
    baker = self._baker(FRAGMENT.replace(b'vec4(tint', b'vec5(tint'))
    self._assertFails(baker, ":5: 'vec5'")
    baker.setSourceString(FRAGMENT, Stage.FragmentStage)
    self._assertBakes(baker)

  def test_nothing_asked_for(self) -> None:
    """No source is an error for Qt, no form and no variant are none."""
    self._assertFails(QShaderBaker(), 'No source specified')
    for baker in (self._baker(forms=()), self._baker(variants=())):
      self.assertFalse(baker.bake().isValid())
      self.assertEqual(baker.errorMessage(), '')

  def test_languages_refused(self) -> None:
    """The languages Qt's baker does not write are refused, where Qt goes on
    without looking."""
    for name in ('DxbcShader', 'DxilShader', 'MetalLibShader', 'WgslShader'):
      with self.subTest(name=name):
        with self.assertRaises(ValueError) as context:
          self._baker(forms=(SPIRV, (getattr(Source, name), 50)))
        self.assertIn(name, str(context.exception))
        self.assertIn("'v[1]'", str(context.exception))

  def test_pairs_refused(self) -> None:
    """What is no pair of a language and a version is refused."""
    for wrong in (
        Source.GlslShader, (QShaderVersion(50), Source.GlslShader),
        (Source.GlslShader, None), (Source.GlslShader, True),
        (None, QShaderVersion(330))):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeException):
          self._baker(forms=(wrong,))
    with self.assertRaises(ValueError) as context:
      self._baker(forms=((Source.GlslShader, 330, ES),))
    self.assertIn('holds 3 things', str(context.exception))
    with self.assertRaises(TypeException):
      self._baker(variants=(Source.GlslShader,))

  def test_arguments_refused(self) -> None:
    """None for a device ends a program in C++, and never reaches it."""
    baker = QShaderBaker()
    for call in (
        lambda: baker.setSourceDevice(None, Stage.VertexStage),
        lambda: baker.setSourceString(None, Stage.VertexStage),
        lambda: baker.setSourceString('a str', Stage.VertexStage),
        lambda: baker.setGeneratedShaders((SPIRV,)),
        lambda: baker.setGeneratedShaderVariants(None),
        lambda: QShaderBaker(baker)):
      with self.assertRaises(DispatchException):
        call()
    with self.assertRaises(OverflowError):
      baker.setMultiViewCount(2 ** 40)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHERE THE SOURCE IS FROM # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_device(self) -> None:
    """All there is in a device is read at once."""
    kept = QByteArray(FRAGMENT)
    buffer = QBuffer(kept)
    for device in (buffer, _Device(FRAGMENT)):
      if not device.isOpen():
        device.open(QIODevice.OpenModeFlag.ReadOnly)
      baker = self._baker(b'')
      baker.setSourceDevice(device, Stage.FragmentStage)
      self.assertTrue(device.atEnd() or device.text == b'')
      del device
      self._assertBakes(baker)

  def test_device_unread(self) -> None:
    """A closed device gives no source, and one that raises says so."""
    baker = self._baker()
    baker.setSourceDevice(QBuffer(), Stage.FragmentStage)
    self._assertFails(baker, 'No source specified')
    with self.assertRaises(RuntimeError) as context:
      baker.setSourceDevice(_Failing(b''), Stage.FragmentStage)
    self.assertIn('nothing to read', str(context.exception))

  def test_files(self) -> None:
    """The ending of a file says the stage, where none is given."""
    with tempfile.TemporaryDirectory() as folder:
      for name, stages, expected in (
          ('one.frag', (), Stage.FragmentStage),
          ('one.txt', (), Stage.VertexStage),
          ('one.txt', (Stage.FragmentStage,), Stage.FragmentStage)):
        with self.subTest(name=name, stages=stages):
          path = os.path.join(folder, name)
          with open(path, 'wb') as file:
            file.write(FRAGMENT)
          baker = self._baker(b'')
          baker.setSourceFileName(path, *stages)
          self._assertBakes(baker)
          self.assertIs(baker.bake().stage(), expected)
      baker = self._baker()
      baker.setSourceFileName(os.path.join(folder, 'none.frag'))
      self._assertBakes(baker)

  def test_include(self) -> None:
    """'#include' looks beside the file the source is said to be of."""
    with tempfile.TemporaryDirectory() as folder:
      for name, text in (('half.glsl', HALF), ('main.frag', INCLUDING)):
        with open(os.path.join(folder, name), 'wb') as file:
          file.write(text)
      path = os.path.join(folder, 'main.frag')
      baker = self._baker(INCLUDING)
      self._assertFails(baker, 'half.glsl')
      baker.setSourceString(INCLUDING, Stage.FragmentStage, path)
      self._assertBakes(baker)
      baker.setSourceFileName(path)
      self._assertBakes(baker)
      file = QFile(path)
      file.open(QIODevice.OpenModeFlag.ReadOnly)
      baker.setSourceDevice(file, Stage.FragmentStage, path)
      file.close()
      self._assertBakes(baker)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HOW IT IS WRITTEN  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_preamble(self) -> None:
    """The preamble is read before the source, whose lines keep their
    numbers."""
    baker = self._baker(FRAGMENT.replace(b'opacity)', b'OPACITY)'))
    self._assertFails(baker, ":5: 'OPACITY'")
    baker.setPreamble(b'#define OPACITY 1.0\n')
    self._assertBakes(baker)
    baker.setPreamble(b'\n\n#define OTHER\n')
    self._assertFails(baker, ":5: 'OPACITY'")

  def test_per_target(self) -> None:
    """The source is read once for each form, where that is asked for."""
    source = FRAGMENT.replace(
        b'void main()', b'#if QSHADER_HLSL\n#error no HLSL\n#endif\n'
                        b'void main()')
    baker = self._baker(source, forms=((Source.HlslShader, 50),))
    self._assertBakes(baker)
    baker.setPerTargetCompilation(True)
    self._assertFails(baker, 'no HLSL')
    baker.setGeneratedShaders([(Source.GlslShader, 330)])
    self._assertBakes(baker)

  def test_form_left_out(self) -> None:
    """A form that cannot be written ends it all, or is left out."""
    forms = ((Source.GlslShader, QShaderVersion(100, ES)),
             (Source.GlslShader, 330))
    baker = self._baker(SIZED, forms=forms)
    self._assertFails(baker, 'textureSize is not supported')
    baker.setBreakOnShaderTranslationError(False)
    shader = baker.bake()
    self.assertTrue(shader.isValid())
    self.assertEqual(len([*shader.availableShaders()]), 1)
    self.assertIn('textureSize', baker.errorMessage())

  def test_options(self) -> None:
    """The options of SPIR-V and GLSL change what is written."""
    option = QShaderBaker.SpirvOption
    self.assertIs(QShaderBaker.SpirvOptions, option)
    sizes = []
    for options in (option.StripDebugAndVarInfo, option(0),
                    option.GenerateFullDebugInfo):
      baker = self._baker()
      baker.setSpirvOptions(options)
      sizes.append(len(self._code(baker)))
    self.assertEqual(sizes, sorted({*sizes}))
    baker = self._baker(
        forms=((Source.GlslShader, QShaderVersion(300, ES)),))
    self.assertNotIn(b'precision mediump', self._code(baker))
    baker.setGlslOptions(
        QShaderBaker.GlslOption.GlslEsFragDefaultFloatPrecisionMedium)
    self.assertIn(b'precision mediump', self._code(baker))

  def test_tessellation(self) -> None:
    """What MSL has to be told of the stages of tessellation."""
    mode = QShaderDescription.TessellationMode.TrianglesTessellationMode
    baker = self._baker(
        CONTROL, Stage.TessellationControlStage, (SPIRV, MSL))
    baker.setTessellationMode(mode)
    self._assertBakes(baker, 2)
    baker = self._baker(
        EVALUATION, Stage.TessellationEvaluationStage, (SPIRV, MSL))
    baker.setTessellationOutputVertexCount(3)
    self._assertBakes(baker, 2)

  def test_views(self) -> None:
    """A shader drawing two views at once is told how many."""
    baker = self._baker(
        VERTEX.replace(b'mvp *', b'gl_ViewIndex * mvp *'),
        Stage.VertexStage, ((Source.GlslShader, QShaderVersion(300, ES)),))
    baker.setMultiViewCount(2)
    self.assertIn(b'num_views = 2', self._code(baker))

  def test_threads(self) -> None:
    """Four threads bake at once, each with a baker of its own."""
    found: List[Any] = []

    def run() -> None:
      """Bakes ten times."""
      baker = self._baker()
      found.extend(baker.bake().isValid() for _ in range(10))

    threads = [threading.Thread(target=run) for _ in range(4)]
    for thread in threads:
      thread.start()
    for thread in threads:
      thread.join()
    self.assertEqual(found, [True] * 40)
