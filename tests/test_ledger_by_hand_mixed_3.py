"""
TestLedgerByHandMixed3 tests the items of the ledger written by hand on
2026-12-07 for the group "mixed-3": the constructor of
QQmlTypeNotAvailable, which Qt's library keeps to itself,
QShaderBaker.setGeneratedShaders, which takes a list of std::pair, and
QWebSocketServer.supportedVersions, which gives a list of an enum of the
namespace QWebSocketProtocol. They run against the real target files.
Where a check stands on a ritual written by hand on 2026-12-07, which the
target files here do not have yet, it is skipped, saying so: the four
horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable

#  A fragment shader glslang takes, for QShaderBaker to bake.
FRAGMENT = b"""#version 440
layout(location = 0) out vec4 fragColor;
void main()
{
    fragColor = vec4(1.0, 0.5, 0.25, 1.0);
}
"""


def _app() -> Any:
  """Gives the application of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerByHandMixed3(BaseTest):
  """The items of group mixed-3, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  #  QQmlTypeNotAvailable

  def test_type_not_available_made(self) -> None:
    """Made from Python, it is a QObject of its own class of Qt."""
    from cutienator.QtQml import QQmlTypeNotAvailable
    made = self._orSkip(QQmlTypeNotAvailable)
    self.assertIsInstance(made, QQmlTypeNotAvailable)
    self.assertEqual(made.metaObject().className(), 'QQmlTypeNotAvailable')
    self.assertTrue(made.inherits('QObject'))
    self.assertTrue(made.inherits('QQmlTypeNotAvailable'))
    made.setObjectName('placeholder')
    self.assertEqual(made.objectName(), 'placeholder')
    self.assertIsNone(made.parent())

  def test_type_not_available_refuses_arguments(self) -> None:
    """Qt's constructor takes nothing, and neither does Python's."""
    from cutienator.QtCore import QObject
    from cutienator.QtQml import QQmlTypeNotAvailable
    with self.assertRaises(TypeError):
      QQmlTypeNotAvailable(QObject())
    with self.assertRaises(TypeError):
      QQmlTypeNotAvailable(None)

  #  QShaderBaker

  def _baker(self) -> Any:
    """A baker of the fragment shader, in the standard variant alone: with
    no variant Qt makes no shader at all."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QShader
    from cutienator.QtShaderTools import QShaderBaker
    baker = QShaderBaker()
    baker.setSourceString(QByteArray(FRAGMENT), QShader.Stage.FragmentStage)
    baker.setGeneratedShaderVariants([QShader.Variant.StandardShader])
    return baker

  def test_generated_shaders_baked(self) -> None:
    """The pairs given are the shaders the baker makes, and no others."""
    from cutienator.QtGui import QShader, QShaderVersion
    baker = self._baker()
    self._orSkip(lambda: baker.setGeneratedShaders([
        (QShader.Source.SpirvShader, QShaderVersion(100)),
        (QShader.Source.GlslShader, 330),
        [QShader.Source.GlslShader, QShaderVersion(
            100, QShaderVersion.Flag.GlslEs)],
    ]))
    shader = baker.bake()
    self.assertEqual(baker.errorMessage(), '')
    self.assertTrue(shader.isValid())
    found = sorted(
        (key.source().value, key.sourceVersion().version(),
         key.sourceVersion().flags().value)
        for key in shader.availableShaders())
    spirv = QShader.Source.SpirvShader.value
    glsl = QShader.Source.GlslShader.value
    glslEs = QShaderVersion.Flag.GlslEs.value
    self.assertEqual(found, sorted([
        (spirv, 100, 0), (glsl, 330, 0), (glsl, 100, glslEs)]))

  def test_generated_shaders_empty(self) -> None:
    """An empty list is taken, as in C++: the baker then makes nothing."""
    baker = self._baker()
    self._orSkip(lambda: baker.setGeneratedShaders(()))
    shader = baker.bake()
    self.assertEqual(len(shader.availableShaders()), 0)

  def test_generated_shaders_refused(self) -> None:
    """What C++ takes for no list of pairs is refused before C++."""
    from cutienator.QtGui import QShader, QShaderVersion
    baker = self._baker()
    spirv = QShader.Source.SpirvShader
    for wrong in (
        5, None, ['ab'], [(spirv,)], [(spirv, 100, 1)], [(0, 100)],
        [(QShader.Stage.VertexStage, 100)], [(spirv, True)],
        [(spirv, 1.5)], [(spirv, '100')]):
      with self.assertRaises(TypeError):
        baker.setGeneratedShaders(wrong)
    with self.assertRaises(OverflowError):
      baker.setGeneratedShaders([(spirv, 2 ** 31)])
    with self.assertRaises(OverflowError):
      baker.setGeneratedShaders([(spirv, -2 ** 31 - 1)])
    #  Refused before C++: the call before still holds, and bakes.
    self._orSkip(lambda: baker.setGeneratedShaders(
        [(spirv, QShaderVersion(100))]))
    with self.assertRaises(TypeError):
      baker.setGeneratedShaders([(spirv, 100), (spirv, None)])
    keys = list(baker.bake().availableShaders())
    self.assertEqual(len(keys), 1)
    self.assertEqual(keys[0].source(), spirv)

  #  QWebSocketServer

  def test_supported_versions(self) -> None:
    """Qt's server takes version 13 of the protocol alone."""
    from cutienator.QtCore import QList
    from cutienator.QtWebSockets import QWebSocketProtocol, QWebSocketServer
    server = QWebSocketServer(
        'mixed-3', QWebSocketServer.SslMode.NonSecureMode)
    versions = server.supportedVersions()
    self.assertIsInstance(versions, QList[QWebSocketProtocol.Version])
    self.assertEqual(self._orSkip(lambda: len(versions)), 1)
    self.assertEqual(versions[0], QWebSocketProtocol.Version.Version13)
    self.assertIsInstance(versions[0], QWebSocketProtocol.Version)
    self.assertEqual(list(versions), [QWebSocketProtocol.Version.Version13])

  def test_version_list_made_in_python(self) -> None:
    """The list of the enum is made from Python too, member by member."""
    from cutienator.QtCore import QList
    from cutienator.QtWebSockets import QWebSocketProtocol, QWebSocketServer
    Version = QWebSocketProtocol.Version
    kind = QWebSocketServer._cuteVersionList()
    self.assertIs(kind, QList[Version])
    given = [Version.VersionUnknown, Version.Version0, Version.Version13]
    made = kind(given)
    self.assertEqual(self._orSkip(lambda: len(made)), 3)
    self.assertEqual(list(made), given)
    self.assertEqual(made[0].value, -1)
    with self.assertRaises(TypeError):
      kind([13])
