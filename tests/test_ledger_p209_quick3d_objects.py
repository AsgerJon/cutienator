"""
TestLedgerP209Quick3DObjects tests the faults of the ledger's P209: what a
program gives Qt Quick 3D to draw, takes back, lists in a View3D and asks
about, where Qt goes on reading what is gone. It uses the scene of the tests
of P197, drawn through a QRhi of the Null backend.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import struct
import sys
import threading
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

import test_ledger_p197_render_extensions as drawn

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  A View3D that is in the window without being below its content: Qt draws
#  it into a texture alone.
_INNER = """
ShaderEffectSource { width: 50; height: 50; live: true
  sourceItem: View3D { objectName: "inner"; width: 100; height: 100
    camera: PerspectiveCamera { z: 300 } } }
"""


class TestLedgerP209Quick3DObjects(BaseTest):
  """Qt Quick 3D reads nothing the program has taken away."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw through a QRhi of the Null
    backend, before its first window."""
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    from cutienator.QtWidgets import QApplication
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)
    cls.Drawing, cls.Item = drawn._createClasses()

  def _createScene(self, *args: str) -> Any:
    """Gives a scene, or skips where Qt's module of QML 'QtQuick3D' is not
    installed."""
    scene = drawn._Scene(*args)
    if scene.root is None:
      self.skipTest('QML has no scene here: %s' % scene.errors)
    self.addCleanup(self._endScene, scene)
    return scene

  def _endScene(self, scene: Any) -> None:
    """Closes a scene, whose objects go with it."""
    scene.view.close()
    scene.remove(scene.view)
    scene.folder.cleanup()

  @staticmethod
  def _createShape(base: type, write: Any) -> Any:
    """Gives a triangle of a class built on 'base', which is
    QQuick3DGeometry, with 'write' as its 'updateSpatialNode'."""
    from cutienator.QtQuick3D import QQuick3DGeometry
    shape = type('Shape', (base,), {'updateSpatialNode': write})()
    shape.setVertexData(struct.pack('<9f', 0, 9, 0, -9, -9, 0, 9, -9, 0))
    shape.setStride(12)
    shape.addAttribute(
        QQuick3DGeometry.Attribute.Semantic.PositionSemantic, 0,
        QQuick3DGeometry.Attribute.ComponentType.F32Type)
    return shape

  def testWhatDrawsWithANodeIsToldOfItsEnd(self) -> None:
    """'updateSpatialNode' gives None for a node Qt has: the Model or the
    Texture that keeps the address of the node is told, and Qt makes
    another one once the program has its own function run again."""
    from cutienator.QtCore import QByteArray, QSize
    from cutienator.QtQuick3D import QQuick3DGeometry, QQuick3DInstancing
    from cutienator.QtQuick3D import QQuick3DTextureData
    scene = self._createScene("""
        Model { objectName: "bare"; materials: DefaultMaterial { } }""")
    gives, handed = ['own'], []

    def give(one: Any, node: Any) -> Any:
      """What Qt's own gives, or None."""
      handed.append(node is None)
      if gives[0] == 'nothing':
        return None
      return super(type(one), one).updateSpatialNode(node)

    def fill(one: Any) -> Any:
      """The table of 50 copies of a model."""
      row = struct.pack('<20f', 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0,
                        1, 1, 1, 1, 0, 0, 0, 0)
      return QByteArray(row * 50), 50
    shape = self._createShape(QQuick3DGeometry, give)
    copies = type('Copies', (QQuick3DInstancing,), {
        'updateSpatialNode': give, 'getInstanceBuffer': fill})()
    picture = type('Picture', (QQuick3DTextureData,), {
        'updateSpatialNode': give})()
    picture.setSize(QSize(32, 32))
    picture.setFormat(QQuick3DTextureData.Format.RGBA8)
    picture.setTextureData(QByteArray(b'\x7f' * 4096))
    for one, name, member, signal in (
        (shape, 'bare', 'geometry', shape.geometryNodeDirty),
        (copies, 'cube', 'instancing', copies.instanceNodeDirty),
        (picture, 'tex', 'textureData', picture.textureDataNodeDirty)):
      with self.subTest(member=member):
        gives[0], told = 'own', []
        self.assertTrue(scene.find(name).setProperty(member, one))
        scene.draw()
        signal.connect(lambda: told.append(True))
        gives[0] = 'nothing'
        one.update()
        scene.draw(4)
        self.assertEqual(len(told), 1)
        self.assertFalse(handed[-1])
        gives[0] = 'own'
        one.update()
        scene.draw(2)
        self.assertGreaterEqual(len(told), 2)
        self.assertTrue(handed[-1])

  def testANodeIsLentForTheCallAlsoWhereItRaises(self) -> None:
    """A node the program keeps is refused after the call, whether the
    program raised in it, gave something wrong or gave the node back."""
    from cutienator.QtQuick3D import QQuick3DGeometry
    scene = self._createScene("""
        Model { objectName: "bare"; materials: DefaultMaterial { } }""")
    kept, does = [], ['give']

    def write(one: Any, node: Any) -> Any:
      """Keeps the node and what Qt's own gave."""
      out = super(type(one), one).updateSpatialNode(node)
      kept.extend(one for one in (node, out) if one is not None)
      if does[0] == 'raise':
        raise KeyError('a mistake of the program')
      return out if does[0] == 'give' else 'a mistake'
    shape = self._createShape(QQuick3DGeometry, write)
    scene.find('bare').setProperty('geometry', shape)
    scene.draw()
    for how, kind in (('raise', KeyError), ('wrong', TypeError)):
      with self.subTest(how=how):
        del kept[:]
        does[0] = how
        shape.update()
        with self.assertRaises(kind):
          scene.draw(2)
        self.assertTrue(kept)
        for one in kept:
          with self.assertRaises(RuntimeError) as caught:
            one.type
          self.assertIn('for that call alone', str(caught.exception))
    does[0] = 'give'
    scene.remove(shape)
    scene.draw(2)

  def testAnObjectLeavesAListNoWindowLeadsTo(self) -> None:
    """A View3D that is drawn into a texture alone, or is out of its window
    for a while, keeps no object that is gone in its list."""
    from cutienator.QtQml import QQmlListReference
    scene = self._createScene(_INNER)
    inner = QQmlListReference(scene.find('inner'), 'extensions')
    whole, parent = scene.root, scene.root.parentItem()
    for listed, comesBack in ((inner, None), (scene.listed, parent)):
      with self.subTest(inner=listed is inner):
        items = [self.Item(self.Drawing) for _ in range(3)]
        for item in items:
          self.assertTrue(listed.append(item))
        scene.draw()
        if comesBack is not None:
          whole.setParentItem(None)
          self.assertIsNone(whole.window())
        scene.remove(items.pop(0))
        self.assertEqual(listed.count(), 2)
        for place, item in enumerate(items):
          self.assertIs(listed.at(place), item)
        if comesBack is not None:
          whole.setParentItem(comesBack)
        items[0].update()
        items.append(self.Item(self.Drawing))
        listed.append(items[-1])
        scene.draw(4)
        self.assertEqual(listed.count(), 3)

  def testAnObjectLeavesTheListOfAViewWithNothingInIt(self) -> None:
    """A View3D in no window, with nothing declared in it, leads nowhere:
    that the program has held it is enough, whatever way the object came
    into its list and wherever else it has its place."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent, QQmlListReference
    from cutienator.QtQml import QQmlProperty
    scene = self._createScene()
    component = QQmlComponent(scene.view.engine())
    component.setData(
        b'import QtQuick3D; View3D { width: 50; height: 50 }', QUrl())
    placed = self.Item(self.Drawing)
    placed.setParentItem(scene.find('cube'))
    for item, isWritten in ((self.Item(self.Drawing), False),
                            (self.Item(self.Drawing), True),
                            (placed, False)):
      with self.subTest(isPlaced=item is placed, isWritten=isWritten):
        view = component.create()
        listed = QQmlListReference(view, 'extensions')
        other = self.Item(self.Drawing)
        if isWritten:
          self.assertTrue(QQmlProperty.write(
              view, 'extensions', [item, other]))
        else:
          self.assertTrue(listed.append(item) and listed.append(other))
        scene.remove(item)
        self.assertEqual(listed.count(), 1)
        self.assertIs(listed.at(0), other)
        view.setParentItem(scene.view.contentItem())
        scene.draw()
        scene.remove(view)

  def testEveryObjectLeavesTheList(self) -> None:
    """Qt takes any object of a scene into the list, not extensions alone,
    and one that another took the place of there leaves nothing."""
    from cutienator.QtQuick3D import QQuick3DGeometry, QQuick3DObject
    scene = self._createScene()
    last = self.Item(self.Drawing)
    scene.listed.append(last)
    for one in (QQuick3DGeometry(), QQuick3DObject(scene.find('cube')),
                type('Own', (QQuick3DObject,), {})()):
      with self.subTest(kind=type(one).__name__):
        scene.listed.append(one)
        scene.draw(1)
        scene.remove(one)
        self.assertEqual(scene.listed.count(), 1)
        scene.draw(1)
    first, taken = (self.Item(self.Drawing) for _ in range(2))
    scene.listed.append(first)
    scene.listed.replace(1, taken)
    scene.remove(first)
    self.assertIs(scene.listed.at(1), taken)
    scene.remove(taken)
    self.assertEqual(scene.listed.count(), 1)
    self.assertIs(scene.listed.at(0), last)
    scene.draw()

  def testANewNumberIsOneMemberForAllThreads(self) -> None:
    """Ids are asked for on the thread Qt draws on and on the program's
    own, and one number is one member there too."""
    from cutienator.QtQuick3DUtils import QSSGNodeId
    count, rounds = 8, 1200
    gate, got = threading.Barrier(count, timeout=60), [None] * count
    apart = []  # type: List[int]

    def ask(place: int) -> None:
      """Asks for each number at the same time as the others."""
      for number in range(0x9000, 0x9000 + rounds):
        gate.wait()
        got[place] = QSSGNodeId(number)
        gate.wait()
        if not place and any(one is not got[0] for one in got):
          apart.append(number)
        gate.wait()
        got[place] = None
    before = sys.getswitchinterval()
    sys.setswitchinterval(1e-5)
    try:
      threads = [threading.Thread(target=ask, args=(place,))
                 for place in range(count)]
      for thread in threads:
        thread.start()
      for thread in threads:
        thread.join()
    finally:
      sys.setswitchinterval(before)
    self.assertEqual(apart, [])
    gc.collect()
    self.assertNotIn(0x9000, QSSGNodeId.__nameless_members__)

  def testTheTypeOfAnIdThatIsNotKnown(self) -> None:
    """An id of the frame data is known in the call of the extension alone,
    and one of 'getNodeId' while its object is there. Any other is refused:
    'Unknown' would be said of a node that is there."""
    from cutienator.QtQuick3D import QQuick3DExtensionHelpers as Helpers
    from cutienator.QtQuick3DRuntimeRender import QSSGRenderGraphObject
    from cutienator.QtQuick3DUtils import QSSGNodeId
    scene, kept, seen = self._createScene(), [], []

    def look(drawing: Any, data: Any) -> None:
      """Keeps the nodes and notes what they are."""
      kept[:] = data.getLayerNodes(1)
      seen[:] = [Helpers.getNodeIdType(one).name for one in kept]
    scene.listed.append(
        self.Item(lambda: self.Drawing(prepareData=look)))
    scene.draw(2)
    self.assertIn('Model', seen)
    for one in kept:
      with self.assertRaises(ValueError):
        Helpers.getNodeIdType(one)
    Type, cube = QSSGRenderGraphObject.Type, scene.find('cube')
    known = Helpers.getNodeId(cube)
    self.assertIn(known, kept)
    self.assertIs(Helpers.getNodeIdType(known), Type.Model)
    self.assertIs(Helpers.getNodeIdType(QSSGNodeId.Invalid), Type.Unknown)
    scene.remove(cube)
    with self.assertRaises(ValueError):
      Helpers.getNodeIdType(known)

  def testAClassBuiltOnTheObjectItself(self) -> None:
    """The C++ object is there at once. Qt draws nothing for a class built
    on QQuick3DObject itself, and takes no extension from it."""
    from cutienator.QtQuick3D import QQuick3DObject
    scene, gave = self._createScene(), []
    Drawing = self.Drawing

    class Own(QQuick3DObject):
      """Gives an extension once it is told to."""
      draws = False

      def updateSpatialNode(self, node: Any) -> Any:
        """What Qt's own gives is noted."""
        gave.append(super().updateSpatialNode(node))
        return Drawing() if self.draws else gave[-1]
    cube = scene.find('cube')
    before = cube.childItems().size()
    own = Own(cube)
    self.assertEqual(cube.childItems().size(), before + 1)
    scene.draw()
    self.assertEqual(gave, [None])
    own.draws = True
    own.update()
    with self.assertRaises(ValueError) as caught:
      scene.draw(2)
    self.assertIn('QQuick3DRenderExtension', str(caught.exception))

  def testAUnionGivesTheMemberThatWasWritten(self) -> None:
    """'ItemChangeData' of both classes holds one member at a time, and a
    number is never read as the address of an object."""
    from cutienator.QtQuick import QQuickItem, QQuickWindow
    from cutienator.QtQuick3D import QQuick3DObject
    window = QQuickWindow()
    self.addCleanup(drawn._Scene.remove, window)
    for owner, other in ((QQuick3DObject, None), (QQuickItem, window)):
      with self.subTest(owner=owner.__name__):
        Data, item = owner.ItemChangeData, owner()
        names = ['item', 'realValue', 'boolValue']
        values = [item, 0.5, True]
        if other is not None:
          names.append('window')
          values.append(other)
        written = Data(0.5)
        for name, value in zip(names, values):
          setattr(written, name, value)
          for data in (Data(value), written, copy.copy(written)):
            self.assertEqual(getattr(data, name), value)
            for wrong in names:
              if wrong != name:
                with self.assertRaises(ValueError):
                  getattr(data, wrong)
        nothing = Data(None)
        self.assertIsNone(nothing.item)
        with self.assertRaises(ValueError):
          nothing.realValue
        held = Data(item)
        drawn._Scene.remove(item)
        for data in (held, copy.copy(held)):
          with self.assertRaises(RuntimeError):
            data.item
    self.assertIsNone(QQuickItem.ItemChangeData(None).window)

  def testACopyOfAChangeOutlastsTheCall(self) -> None:
    """A copy of the data made in 'itemChange' is looked at as one the
    program made: Qt is not handed a window that is gone. A change that has
    no name in Qt has no member Qt reads."""
    from cutienator.QtQuick import QQuickItem, QQuickWindow
    Change, kept, windows = QQuickItem.ItemChange, [], []

    def keep(one: Any, change: Any, data: Any) -> None:
      """Copies the data, and hands Qt the copy in the place of it."""
      if change is Change.ItemSceneChange:
        kept.append(copy.copy(data))
        data = kept[-1]
      super(type(one), one).itemChange(change, data)
    item = type('Own', (QQuickItem,), {'itemChange': keep})()
    item.windowChanged.connect(windows.append)
    window = QQuickWindow()
    item.setParentItem(window.contentItem())
    item.setParentItem(None)
    self.assertEqual(windows, [window, None])
    self.assertIs(kept[0].window, window)
    again = super(type(item), item).itemChange
    again(Change.ItemSceneChange, kept[0])
    self.assertEqual(windows, [window, None, window])
    drawn._Scene.remove(window)
    del windows[:]
    for data in (kept[0], copy.copy(kept[0])):
      with self.assertRaises(RuntimeError):
        again(Change.ItemSceneChange, data)
    self.assertEqual(windows, [])
    again(Change.ItemSceneChange, kept[1])
    self.assertEqual(windows, [None])
    again(Change(99), QQuickItem.ItemChangeData(0.5))

  def testAChangeSaysWhichMemberQtWrote(self) -> None:
    """In 'itemChange' the member of the change is read and no other, and
    an object Qt names there is known after the call only where the program
    read it in the call."""
    from cutienator.QtQuick import QQuickItem, QQuickPaintedItem
    from cutienator.QtQuick3D import QQuick3DRenderExtension
    Change, got, kept = QQuickItem.ItemChange, {}, []

    def note(one: Any, change: Any, data: Any) -> None:
      """Reads all that can be read, and has Qt do its part."""
      for name in ('item', 'window', 'realValue', 'boolValue'):
        try:
          got.setdefault(change.name, {})[name] = getattr(data, name)
        except (AttributeError, ValueError):
          continue
      super(type(one), one).itemChange(change, data)

    def keep(one: Any, change: Any, data: Any) -> None:
      """Keeps the data of the children, and a copy of the first, which
      reads it."""
      if change is Change.ItemChildAddedChange:
        kept.append(data)
        if len(kept) == 1:
          kept.append(copy.copy(data))
    scene = self._createScene()
    for base in (QQuickItem, QQuickPaintedItem):
      with self.subTest(base=base.__name__):
        got.clear()
        body = {'itemChange': note, 'paint': lambda one, painter: None}
        item, child = type('Own', (base,), body)(), QQuickItem()
        windows = []
        item.windowChanged.connect(windows.append)
        item.setParentItem(scene.view.contentItem())
        child.setParentItem(item)
        item.setOpacity(0.5)
        item.setVisible(False)
        self.assertEqual(got['ItemChildAddedChange'], {'item': child})
        self.assertEqual(got['ItemOpacityHasChanged'], {'realValue': 0.5})
        self.assertEqual(got['ItemVisibleHasChanged'], {'boolValue': False})
        self.assertEqual(got['ItemSceneChange'], {'window': scene.view})
        self.assertEqual(windows, [scene.view])
        for change, value in ((Change.ItemSceneChange, 0.5),
                              (Change.ItemSceneChange, child),
                              (Change.ItemRotationHasChanged, True)):
          with self.assertRaises(ValueError):
            super(type(item), item).itemChange(
                change, QQuickItem.ItemChangeData(value))
        item.setParentItem(None)
        self.assertEqual(
            got['ItemSceneChange'], {'window': None, 'item': None})
        self.assertEqual(windows, [scene.view, None])
    keeper = type('Keeper', (QQuickItem,), {'itemChange': keep})()
    child, second = QQuickItem(), QQuickItem()
    child.setParentItem(keeper)
    second.setParentItem(keeper)
    data, again, unread = kept
    self.assertIs(again.item, child)
    self.assertIs(data.item, child)
    drawn._Scene.remove(child)
    for one in (data, again, unread):
      with self.assertRaises(RuntimeError):
        one.item
    changes = []

    class Placed(QQuick3DRenderExtension):
      """Reads 'item' at every change."""

      def itemChange(self, change: Any, data: Any) -> None:
        """Notes what is there."""
        try:
          changes.append((change.name, data.item))
        except ValueError:
          changes.append((change.name, 'none'))
        super().itemChange(change, data)
    placed = Placed()
    scene.listed.append(placed)
    self.assertIn(('ItemSceneChange', 'none'), changes)
    self.assertIn(
        ('ItemParentHasChanged', scene.find('cube').parentItem()), changes)
