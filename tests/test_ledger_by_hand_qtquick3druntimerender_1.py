"""
TestLedgerByHandQtQuick3DRuntimeRender1 tests the functions of
QtQuick3DRuntimeRender written by hand on 2026-12-07 (group
qtquick3druntimerender-1): the lists of the ids of QtQuick3D,
'QList[QSSGNodeId]' and 'QList[QSSGResourceId]', whose rituals are
written by hand in QtQuick3DUtils, and the functions giving and taking
them, QSSGFrameData.getLayerNodes, QSSGRenderHelpers.createRenderables
and QSSGModelHelpers.setModelMaterials, and
QSSGCameraHelpers.getViewProjectionMatrix, which hands its id over by its
address. They run against the real target files. Where a check stands on
a ritual written by hand on 2026-12-07, which the target files here do
not have yet, it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the application of the tests, made once: a QCoreApplication
  where none is made, which the context of a renderer is content with."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerByHandQtQuick3DRuntimeRender1(BaseTest):
  """The items of group qtquick3druntimerender-1, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which the context of a renderer wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _listsOrSkip(self) -> None:
    """Skips the test where the target files here lack the rituals of
    the lists of ids, before any C++ list is made: an empty list asked
    for its size makes none when they are missing. The two lists are
    completed as QSSGFrameData and QSSGModelHelpers are brought in."""
    from cutienator.QtCore import QList
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    from cutienator.QtQuick3DRuntimeRender import QSSGModelHelpers
    from cutienator.QtQuick3DUtils import QSSGNodeId, QSSGResourceId
    self._orSkip(lambda: len(QList[QSSGNodeId]()))
    self._orSkip(lambda: len(QList[QSSGResourceId]()))

  def _context(self) -> Any:
    """Gives a QSSGFrameData of a real context of a renderer, on a QRhi of
    the Null backend, which draws nothing. Its renderer has no current
    layer, so Qt's functions reading the layer warn and return."""
    from cutienator.QtGui import QRhi, QRhiNullInitParams
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderContextInterface
    rhi = QRhi.create(QRhi.Implementation.Null, QRhiNullInitParams())
    self.assertIsNotNone(rhi)
    context = QSSGRenderContextInterface(rhi)
    self.assertIsNotNone(context.renderer())
    #  The QRhi and the context live as long as the test.
    self._kept = (rhi, context)
    return QSSGFrameData(context)

  def test_lists_of_ids(self) -> None:
    """QList[QSSGNodeId] and QList[QSSGResourceId] hold members, the 64
    bits of each kept whole, nameless members included."""
    self._listsOrSkip()
    from cutienator.QtCore import QList
    from cutienator.QtQuick3DUtils import QSSGNodeId, QSSGResourceId
    import cutienator.QtQuick3DRuntimeRender as render
    self.assertIs(
        QList[QSSGNodeId], render.QSSGFrameData._createNodeIdList())
    self.assertIs(QList[QSSGResourceId],
                  render.QSSGModelHelpers._createResourceIdList())
    nodes = QList[QSSGNodeId](
        [QSSGNodeId.Invalid, QSSGNodeId(7), QSSGNodeId(2 ** 64 - 1)])
    self.assertEqual(len(nodes), 3)
    self.assertIs(nodes[0], QSSGNodeId.Invalid)
    self.assertEqual(nodes[1].value, 7)
    self.assertEqual(nodes[2].value, 2 ** 64 - 1)
    self.assertIsInstance(nodes[2], QSSGNodeId)
    nodes.append(QSSGNodeId(3))
    self.assertEqual([node.value for node in nodes], [0, 7, 2 ** 64 - 1, 3])
    materials = QList[QSSGResourceId]((QSSGResourceId(12345678901234),))
    self.assertEqual(len(materials), 1)
    self.assertEqual(materials[0].value, 12345678901234)
    self.assertIsInstance(materials[0], QSSGResourceId)
    with self.assertRaises(TypeError):
      QList[QSSGNodeId]([QSSGResourceId.Invalid])
    with self.assertRaises(TypeError):
      QList[QSSGResourceId]([7])

  def test_get_layer_nodes(self) -> None:
    """Both forms give a cute QList[QSSGNodeId]: empty for a frame with no
    context, and for one whose renderer has no current layer. The type
    mask is a member of BaseType, a join of members or a whole number."""
    self._listsOrSkip()
    from cutienator.QtCore import QList
    from cutienator.QtQuick3DUtils import QSSGCameraId, QSSGNodeId
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderGraphObject
    baseType = QSSGRenderGraphObject.BaseType
    frames = (QSSGFrameData(), self._context())
    for frame in frames:
      for found in (
          frame.getLayerNodes(1),
          frame.getLayerNodes(0xFFFFFFFF, baseType.Renderable),
          frame.getLayerNodes(1, baseType.Node | baseType.Light),
          frame.getLayerNodes(1, 0x1000),
          frame.getLayerNodes(QSSGCameraId.Invalid),
          frame.getLayerNodes(QSSGCameraId.Invalid, baseType.Camera),
          frame.getLayerNodes(QSSGCameraId.Invalid, 0)):
        self.assertIsInstance(found, QList[QSSGNodeId])
        self.assertEqual(len(found), 0)

  def test_get_layer_nodes_refused(self) -> None:
    """What C++ does not take, and numbers its 32 or 64 bits do not hold,
    are refused before C++."""
    from cutienator.QtQuick3DUtils import QSSGCameraId
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderGraphObject
    frame = QSSGFrameData()
    for wrong in (QSSGRenderGraphObject.Type.Model, None, 2.5, True, 'x'):
      with self.assertRaises(TypeException):
        frame.getLayerNodes(1, wrong)
      with self.assertRaises(TypeException):
        frame.getLayerNodes(QSSGCameraId.Invalid, wrong)
    with self.assertRaises(TypeException):
      frame.getLayerNodes(True)
    for big in (2 ** 32, -1):
      with self.assertRaises(OverflowError):
        frame.getLayerNodes(big)
      with self.assertRaises(OverflowError):
        frame.getLayerNodes(1, big)
    for big in (2 ** 64, -1):
      with self.assertRaises(OverflowError):
        frame.getLayerNodes(QSSGCameraId(big))
    with self.assertRaises(DispatchException):
      frame.getLayerNodes('x')

  def test_create_renderables(self) -> None:
    """An empty list, of any form, gives QSSGRenderablesId.Invalid; a list
    of nodes reaches Qt, which finds no current layer and gives
    QSSGRenderablesId.Invalid."""
    self._listsOrSkip()
    from cutienator.QtCore import QList
    from cutienator.QtQuick3DUtils import QSSGNodeId
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    from cutienator.QtQuick3DRuntimeRender import QSSGPrepContextId
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderHelpers
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderablesId
    create = QSSGRenderHelpers.createRenderables
    flags = QSSGRenderHelpers.CreateFlag
    frame, prep = QSSGFrameData(), QSSGPrepContextId.Invalid
    for nodes in ([], (), QList[QSSGNodeId]()):
      self.assertIs(create(frame, prep, nodes), QSSGRenderablesId.Invalid)
      self.assertIs(create(frame, prep, nodes, flags.Recurse),
                    QSSGRenderablesId.Invalid)
    context = self._context()
    for nodes in ([QSSGNodeId(1)], (QSSGNodeId(1), QSSGNodeId(2)),
                  QList[QSSGNodeId]([QSSGNodeId(1)])):
      self.assertIs(create(context, prep, nodes, flags.Steal),
                    QSSGRenderablesId.Invalid)

  def test_create_renderables_refused(self) -> None:
    """What is no list of QSSGNodeId is refused before C++."""
    from cutienator.QtQuick3DUtils import QSSGNodeId, QSSGResourceId
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    from cutienator.QtQuick3DRuntimeRender import QSSGPrepContextId
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderHelpers
    create = QSSGRenderHelpers.createRenderables
    frame, prep = QSSGFrameData(), QSSGPrepContextId.Invalid
    with self.assertRaises(TypeException):
      create(frame, prep, frame)
    with self.assertRaises(TypeError):
      create(frame, prep, [QSSGResourceId.Invalid])
    with self.assertRaises(TypeError):
      create(frame, prep, [1])
    for big in (2 ** 64, -1):
      with self.assertRaises(OverflowError):
        create(frame, prep, [QSSGNodeId(big)])
    with self.assertRaises(DispatchException):
      create(frame, prep, 5)

  def test_set_model_materials(self) -> None:
    """Both forms reach Qt with the materials, of any form of list; Qt
    finds no current layer and returns."""
    self._listsOrSkip()
    from cutienator.QtCore import QList
    from cutienator.QtQuick3DUtils import QSSGNodeId, QSSGResourceId
    from cutienator.QtQuick3DRuntimeRender import QSSGModelHelpers
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderablesId
    put = QSSGModelHelpers.setModelMaterials
    context, renderables = self._context(), QSSGRenderablesId.Invalid
    for materials in ([QSSGResourceId(5)], (), QList[QSSGResourceId](
        [QSSGResourceId(5), QSSGResourceId(2 ** 64 - 1)])):
      self.assertIsNone(put(context, renderables, materials))
      self.assertIsNone(
          put(context, renderables, QSSGNodeId.Invalid, materials))

  def test_set_model_materials_refused(self) -> None:
    """What is no list of QSSGResourceId is refused before C++."""
    from cutienator.QtQuick3DUtils import QSSGNodeId, QSSGResourceId
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    from cutienator.QtQuick3DRuntimeRender import QSSGModelHelpers
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderablesId
    put = QSSGModelHelpers.setModelMaterials
    frame, renderables = QSSGFrameData(), QSSGRenderablesId.Invalid
    with self.assertRaises(TypeException):
      put(frame, renderables, frame)
    with self.assertRaises(TypeException):
      put(frame, renderables, QSSGNodeId.Invalid, frame)
    with self.assertRaises(TypeError):
      put(frame, renderables, [QSSGNodeId.Invalid])
    with self.assertRaises(TypeError):
      put(frame, renderables, QSSGNodeId.Invalid, ['a'])
    for big in (2 ** 64, -1):
      with self.assertRaises(OverflowError):
        put(frame, renderables, [QSSGResourceId(big)])

  def test_set_model_materials_no_context(self) -> None:
    """A QSSGFrameData with no context is refused before C++, which reads
    through its context with no check and would end the process."""
    from cutienator.QtQuick3DUtils import QSSGNodeId, QSSGResourceId
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    from cutienator.QtQuick3DRuntimeRender import QSSGModelHelpers
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderablesId
    put = QSSGModelHelpers.setModelMaterials
    renderables = QSSGRenderablesId.Invalid
    for frame in (QSSGFrameData(), QSSGFrameData(None)):
      with self.assertRaises(ValueError):
        put(frame, renderables, [])
      with self.assertRaises(ValueError):
        put(frame, renderables, (QSSGResourceId(5),))
      with self.assertRaises(ValueError):
        put(frame, renderables, QSSGNodeId.Invalid, [QSSGResourceId(5)])

  def test_create_renderables_no_context(self) -> None:
    """A list that is not empty with a QSSGFrameData with no context is
    refused before C++; an empty one still gives
    QSSGRenderablesId.Invalid, as Qt reads no context for it."""
    self._listsOrSkip()
    from cutienator.QtCore import QList
    from cutienator.QtQuick3DUtils import QSSGNodeId
    from cutienator.QtQuick3DRuntimeRender import QSSGFrameData
    from cutienator.QtQuick3DRuntimeRender import QSSGPrepContextId
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderHelpers
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderablesId
    create = QSSGRenderHelpers.createRenderables
    frame, prep = QSSGFrameData(), QSSGPrepContextId.Invalid
    for nodes in ([QSSGNodeId(1)], (QSSGNodeId(1), QSSGNodeId(2)),
                  QList[QSSGNodeId]([QSSGNodeId(1)])):
      with self.assertRaises(ValueError):
        create(frame, prep, nodes)
      with self.assertRaises(ValueError):
        create(frame, prep, nodes, QSSGRenderHelpers.CreateFlag.Recurse)
    self.assertIs(create(frame, prep, []), QSSGRenderablesId.Invalid)

  def test_get_view_projection_matrix(self) -> None:
    """The id reaches Qt by its address: for QSSGCameraId.Invalid Qt finds
    no camera, warns and gives the identity, with or without a global
    transform."""
    from cutienator.QtGui import QMatrix4x4
    from cutienator.QtQuick3DUtils import QSSGCameraId
    from cutienator.QtQuick3DRuntimeRender import QSSGCameraHelpers
    view = QSSGCameraHelpers.getViewProjectionMatrix
    transform = QMatrix4x4()
    transform.translate(1.0, 2.0, 3.0)
    for found in (view(QSSGCameraId.Invalid),
                  view(QSSGCameraId.Invalid, None),
                  view(QSSGCameraId.Invalid, transform)):
      self.assertIsInstance(found, QMatrix4x4)
      self.assertTrue(found.isIdentity())
    self.assertFalse(transform.isIdentity())

  def test_get_view_projection_matrix_refused(self) -> None:
    """An id of another type, a transform that is no QMatrix4x4 and a
    number the 64 bits do not hold are refused before C++."""
    from cutienator.QtQuick3DUtils import QSSGCameraId, QSSGNodeId
    from cutienator.QtQuick3DRuntimeRender import QSSGCameraHelpers
    view = QSSGCameraHelpers.getViewProjectionMatrix
    for wrong in (QSSGNodeId.Invalid, 0, None):
      with self.assertRaises(TypeException):
        view(wrong)
    with self.assertRaises(TypeException):
      view(QSSGCameraId.Invalid, 5)
    for big in (2 ** 64, -1):
      with self.assertRaises(OverflowError):
        view(QSSGCameraId(big))
    with self.assertRaises(DispatchException):
      view()
