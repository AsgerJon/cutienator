"""
The ledger's P205: the members and constructors that name an enumerating
class or a class standing beside theirs, the geometry of the scene graph, and
two functions of the graphics view.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import os
import struct
import unittest
from typing import Any, List

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QChar, QPointF, QRectF, QSize  # NOQA
from cutienator.QtCore import QSizeF, Qt, QVariant  # NOQA
from cutienator.QtGui import QAbstractTextDocumentLayout  # NOQA
from cutienator.QtGui import QColor, QImage, QInputMethodEvent  # NOQA
from cutienator.QtGui import QPainter, QPainterPath, QQuaternion  # NOQA
from cutienator.QtGui import QTextCharFormat, QTextCursor  # NOQA
from cutienator.QtGui import QTextDocument, QTextOption, QVector3D  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA
from cutienator.QtWidgets import QGraphicsLayoutItem  # NOQA
from cutienator.QtWidgets import QGraphicsLinearLayout  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsScene  # NOQA
from cutienator.QtWidgets import QGraphicsView, QGraphicsWidget  # NOQA
from cutienator.QtWidgets import QStyleOptionGraphicsItem  # NOQA


class TestMembersBeside(unittest.TestCase):
  """
  Members and constructors naming a class that stands beside theirs.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """A document is drawn with fonts, which need an application."""
    cls.app = QApplication.instance() or QApplication(['p205'])

  def test_a_tab_of_a_type(self) -> None:
    """'QTextOption.Tab(50.0, QTextOption.TabType.RightTab)', with and
    without the character a DelimiterTab stands at."""
    kinds = QTextOption.TabType
    tab = QTextOption.Tab(50.0, kinds.RightTab)
    self.assertEqual((tab.position, tab.type), (50.0, kinds.RightTab))
    self.assertTrue(tab.delimiter.isNull())
    comma = QTextOption.Tab(12, kinds.DelimiterTab, QChar(','))
    self.assertIs(comma.type, kinds.DelimiterTab)
    self.assertEqual(comma.delimiter, QChar(','))
    option = QTextOption()
    option.setTabs([tab, comma])
    self.assertEqual([each.type for each in option.tabs()],
                     [kinds.RightTab, kinds.DelimiterTab])

  def test_the_type_of_a_tab_is_written(self) -> None:
    """Writing 'type' reaches Qt: two tabs are equal only then. What is no
    member is refused, and the tab stays as it was."""
    kinds = QTextOption.TabType
    tab, right = QTextOption.Tab(), QTextOption.Tab(80.0, kinds.RightTab)
    self.assertIs(tab.type, kinds.LeftTab)
    self.assertNotEqual(tab, right)
    tab.type = kinds.RightTab
    self.assertEqual(tab, right)
    self.assertIs(copy.copy(tab).type, kinds.RightTab)
    for wrong in (2, 'CenterTab', QTextOption.WrapMode.WordWrap, None):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          tab.type = wrong
    self.assertIs(tab.type, kinds.RightTab)

  def test_a_tab_of_no_type_is_refused(self) -> None:
    """What names no type of tab makes none."""
    for wrong in (QTextOption.WrapMode.NoWrap, 'x', None, 2.5, object()):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          QTextOption.Tab(1.0, wrong)
        with self.assertRaises(TypeError):
          QTextOption.Tab(1.0, wrong, QChar(','))

  def test_an_attribute_of_an_input_method(self) -> None:
    """An attribute is made with and without a value, and an event has
    it."""
    kinds = QInputMethodEvent.AttributeType
    cursor = QInputMethodEvent.Attribute(kinds.Cursor, 1, 2)
    self.assertEqual((cursor.type, cursor.start, cursor.length),
                     (kinds.Cursor, 1, 2))
    self.assertFalse(cursor.value.isValid())
    form = QTextCharFormat()
    form.setFontUnderline(True)
    drawn = QInputMethodEvent.Attribute(kinds.TextFormat, 0, 3, form)
    self.assertEqual(
        drawn.value.userType(), QVariant(form).userType())
    event = QInputMethodEvent('abc', [cursor, drawn])
    self.assertEqual([each.type for each in event.attributes()],
                     [kinds.Cursor, kinds.TextFormat])
    five = QInputMethodEvent.Attribute(kinds.Selection, 1, 2, 5)
    self.assertEqual(five.value.toInt(), (5, True))

  def test_the_type_of_an_attribute_is_written(self) -> None:
    """Writing 'type' reaches Qt, which a copy shows; and what is no member
    is refused."""
    kinds = QInputMethodEvent.AttributeType
    each = QInputMethodEvent.Attribute(kinds.Cursor, 1, 2)
    each.type = kinds.Ruby
    self.assertIs(copy.copy(each).type, kinds.Ruby)
    for wrong in (3, 'Ruby', QTextOption.TabType.LeftTab, None):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          each.type = wrong
    with self.assertRaises(TypeError):
      QInputMethodEvent.Attribute(QTextOption.TabType.LeftTab, 1, 2)
    with self.assertRaises(TypeError):
      QInputMethodEvent.Attribute()

  def test_the_type_of_an_element(self) -> None:
    """A path gives the type of each element, the points of a curve after
    its first among them, which 'isCurveTo' does not tell."""
    kinds = QPainterPath.ElementType
    path = QPainterPath(QPointF(0, 0))
    path.lineTo(4, 0)
    path.cubicTo(5, 1, 6, 2, 7, 3)
    found = [path.elementAt(i).type for i in range(path.elementCount())]
    self.assertEqual(found, [
        kinds.MoveToElement, kinds.LineToElement, kinds.CurveToElement,
        kinds.CurveToDataElement, kinds.CurveToDataElement])
    element = path.elementAt(0)
    element.type = kinds.LineToElement
    self.assertTrue(element.isLineTo())
    with self.assertRaises(TypeError):
      element.type = 1

  def test_the_selections_of_a_paint_context(self) -> None:
    """A document is drawn with what is selected in red. A list of Python is
    taken, and what is read is the list of the context itself."""
    document = QTextDocument('wwwwwwww')
    layout = document.documentLayout()
    cursor = QTextCursor(document)
    cursor.select(QTextCursor.SelectionType.Document)
    form = QTextCharFormat()
    form.setBackground(QColor(255, 0, 0))
    chosen = QAbstractTextDocumentLayout.Selection()
    chosen.cursor, chosen.format = cursor, form
    context = QAbstractTextDocumentLayout.PaintContext()
    self.assertEqual(len(context.selections), 0)
    self.assertFalse(self._drawsRed(layout, context))
    context.selections = [chosen]
    self.assertTrue(self._drawsRed(layout, context))
    self.assertEqual(context.selections[0].cursor.selectedText(), 'wwwwwwww')
    context.selections = []
    self.assertFalse(self._drawsRed(layout, context))
    context.selections.append(chosen)
    self.assertEqual(len(copy.copy(context).selections), 1)
    self.assertTrue(self._drawsRed(layout, context))
    for wrong in (chosen, [cursor], 1, None):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          context.selections = wrong
    self.assertEqual(len(context.selections), 1)

  @staticmethod
  def _drawsRed(
      layout: QAbstractTextDocumentLayout,
      context: QAbstractTextDocumentLayout.PaintContext,
  ) -> bool:
    """Says whether a document drawn with a context has a red dot."""
    image = QImage(120, 30, QImage.Format.Format_ARGB32)
    image.fill(QColor(255, 255, 255))
    painter = QPainter(image)
    layout.draw(painter, context)
    painter.end()
    red = QColor(255, 0, 0)
    return any(image.pixelColor(x, y) == red
               for x in range(0, 120, 3) for y in range(0, 30, 3))

  def test_the_axes_of_a_quaternion(self) -> None:
    """'toAxes' gives three axes, and three axes written give a
    quaternion."""
    axes = QQuaternion().toAxes()
    self.assertEqual(axes.x.toVector3D(), QVector3D(1, 0, 0))
    self.assertEqual(axes.y.toVector3D(), QVector3D(0, 1, 0))
    self.assertEqual(axes.z.toVector3D(), QVector3D(0, 0, 1))
    turned = QQuaternion.fromAxisAndAngle(QVector3D(0, 0, 1), 90.0)
    wanted, given = QQuaternion.Axes(), turned.toAxes()
    wanted.x, wanted.y, wanted.z = given.x, given.y, given.z
    back = QQuaternion.fromAxes(wanted)
    self.assertLess(abs(back.scalar() - turned.scalar()), 1e-5)
    self.assertLess(abs(back.z() - turned.z()), 1e-5)
    axes.x.y = 5.0
    self.assertEqual(axes.x.toVector3D(), QVector3D(1, 5, 0))
    with self.assertRaises(TypeError):
      axes.x = QVector3D(1, 0, 0)

  def test_the_identifier_of_a_frame(self) -> None:
    """The number of a message that was read out of a frame."""
    try:
      from cutienator.QtSerialBus import QCanFrameProcessor
      result = QCanFrameProcessor.ParseResult()
      self.assertEqual(result.uniqueId, 0)
    except (ImportError, OSError) as error:
      self.skipTest('no QtSerialBus here: %s' % error)
    result.uniqueId = 2 ** 32 - 1
    self.assertEqual(copy.copy(result).uniqueId, 2 ** 32 - 1)
    for wrong, error in ((-1, OverflowError), (2 ** 32, OverflowError),
                         (True, TypeError), ('1', TypeError),
                         (1.0, TypeError),
                         (QCanFrameProcessor.Error.Decoding, TypeError)):
      with self.subTest(wrong=wrong):
        with self.assertRaises(error):
          result.uniqueId = wrong
    self.assertEqual(result.uniqueId, 2 ** 32 - 1)

  def test_the_handler_of_a_group(self) -> None:
    """The GroupHandler of the data of a group, read in place and
    written."""
    try:
      from cutienator import QtTaskTree
      kinds = QtTaskTree.GroupItem
      data = kinds.GroupData()
      flags = data.m_groupHandler.m_callDoneFlags
    except (ImportError, OSError) as error:
      self.skipTest('no QtTaskTree here: %s' % error)
    self.assertEqual(flags, QtTaskTree.CallDone.Always)
    data.m_groupHandler.m_callDoneFlags = QtTaskTree.CallDone.OnError
    kept = copy.copy(data).m_groupHandler
    self.assertEqual(kept.m_callDoneFlags, QtTaskTree.CallDone.OnError)
    data.m_groupHandler = kinds.GroupHandler()
    self.assertEqual(
        data.m_groupHandler.m_callDoneFlags, QtTaskTree.CallDone.Always)
    with self.assertRaises(TypeError):
      data.m_groupHandler = data

  def test_the_attribute_of_a_target(self) -> None:
    """The Attribute of a TargetAttribute of a 3D geometry."""
    try:
      from cutienator.QtQuick3D import QQuick3DGeometry
      target = QQuick3DGeometry.TargetAttribute()
      given = QQuick3DGeometry.Attribute()
    except (ImportError, OSError) as error:
      self.skipTest('no QtQuick3D here: %s' % error)
    kinds = QQuick3DGeometry.Attribute.Semantic
    given.semantic, given.offset = kinds.NormalSemantic, 12
    target.targetId, target.stride, target.attr = 1, 24, given
    self.assertEqual(target.attr.semantic, kinds.NormalSemantic)
    target.attr.offset = 8
    self.assertEqual((copy.copy(target).attr.offset, given.offset), (8, 12))
    with self.assertRaises(TypeError):
      target.attr = target


class TestGeometry(unittest.TestCase):
  """
  QSGGeometry: its attributes, its vertices and its indexes.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """Every test needs QtQuick."""
    try:
      from cutienator.QtQuick import QSGGeometry
      QSGGeometry.defaultAttributes_Point2D()
    except (ImportError, OSError) as error:
      raise unittest.SkipTest('no QtQuick here: %s' % error)
    cls.geometry = QSGGeometry

  def _form(self, *sizes: int) -> Any:
    """Gives an AttributeSet of numbers of 'float', one attribute of so many
    for each size, the first the position."""
    kinds = self.geometry
    floats = kinds.Type.FloatType.value
    form = kinds.AttributeSet()
    form.attributes = [
        kinds.Attribute.create(place, size, floats, place == 0)
        for place, size in enumerate(sizes)]
    form.stride = 4 * sum(sizes)
    return form

  def test_a_passing_set_stays(self) -> None:
    """A geometry made of a set nobody holds reads its attributes as long as
    it lives, whatever is made in the memory the set had."""
    kinds = self.geometry
    made = []
    for give, size, count in (
        (kinds.defaultAttributes_Point2D, 8, 1),
        (kinds.defaultAttributes_TexturedPoint2D, 16, 2),
        (kinds.defaultAttributes_ColoredPoint2D, 12, 2)):
      made.append((kinds(give(), 3), size, count))
    gc.collect()
    others = [kinds.AttributeSet() for _ in range(200)]
    for other in others:
      other.count, other.stride = 77, 99
    for geometry, size, count in made:
      with self.subTest(size=size):
        self.assertEqual(geometry.sizeOfVertex(), size)
        self.assertEqual(geometry.attributeCount(), count)
        self.assertEqual(len(geometry.attributes()), count)

  def test_a_change_of_the_set_changes_no_geometry(self) -> None:
    """The memory of a geometry is made for the set as it was."""
    form = self._form(2)
    geometry = self.geometry(form, 100)
    form.stride = 4000
    form.attributes = []
    self.assertEqual(geometry.sizeOfVertex(), 8)
    self.assertEqual(geometry.attributes()[0].tupleSize, 2)
    self.assertEqual(len(geometry.vertexData()), 800)

  def test_equal_sets_are_one(self) -> None:
    """Qt's renderer draws geometries at one go only where the address of
    their attributes is the same, and then takes them for alike in all: so
    equal sets give one address, Qt's own sets that of Qt, and a set of
    another stride or count another."""
    kinds, form = self.geometry, self._form(2, 4)

    def start(attribs: Any) -> int:
      """Where the attributes of a geometry made of a set begin."""
      made.append(kinds(attribs, 3))
      return made[-1].uglySide.call('ritual_ZNK11QSGGeometry10attributesEv')

    made = []
    first = start(form)
    self.assertEqual({start(form), start(self._form(2, 4))}, {first})
    own = kinds.defaultAttributes_Point2D()
    self.assertEqual(start(own), own.uglySide.call(
        'ritual_get_11QSGGeometry12AttributeSet10attributes'))
    others = [self._form(2, 3), self._form(2, 4), self._form(2, 4),
              kinds.defaultAttributes_Point2D(),
              kinds.defaultAttributes_ColoredPoint2D()]
    others[1].stride = 32
    others[2].count = 1
    others[3].stride = 16
    others[4].count = 1
    starts = [start(each) for each in others]
    self.assertEqual(len({first, start(own), *starts}), 7)
    self.assertEqual([each.sizeOfVertex() for each in made[-6:-1]],
                     [20, 32, 24, 16, 12])
    #  The copy is there as long as one geometry reads it.
    last = made[1]
    made.clear()
    gc.collect()
    self.assertEqual([each.tupleSize for each in last.attributes()], [2, 4])

  def test_the_attributes_of_a_set(self) -> None:
    """The attributes of Qt's own sets, and of one a program writes, with
    the count they bring, in a copy as well."""
    kinds = self.geometry
    given = kinds.defaultAttributes_ColoredPoint2D().attributes
    self.assertEqual(
        [(each.position, each.tupleSize, each.type) for each in given],
        [(0, 2, kinds.Type.FloatType.value),
         (1, 4, kinds.Type.UnsignedByteType.value)])
    self.assertEqual(
        [each.attributeType for each in given],
        [kinds.AttributeType.PositionAttribute,
         kinds.AttributeType.ColorAttribute])
    form = kinds.AttributeSet()
    self.assertEqual((form.count, form.attributes), (0, ()))
    form.attributes = given
    self.assertEqual(form.count, 2)
    twin = copy.copy(form)
    form.attributes = [given[0]]
    self.assertEqual((form.count, twin.count), (1, 2))
    del form
    gc.collect()
    self.assertEqual([each.tupleSize for each in twin.attributes], [2, 4])
    for wrong in (given[0], [given[0], 5], None, 7):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          twin.attributes = wrong
    self.assertEqual(len(twin.attributes), 2)

  def test_an_attribute_read_changes_no_set(self) -> None:
    """The attributes of Qt's own sets are the same for all of a program, and
    C++ lets nobody change them."""
    kinds = self.geometry
    kinds.defaultAttributes_Point2D().attributes[0].tupleSize = 4
    kinds(kinds.defaultAttributes_Point2D(), 1).attributes()[0].position = 9
    again = kinds.defaultAttributes_Point2D().attributes[0]
    self.assertEqual((again.position, again.tupleSize), (0, 2))

  def test_the_type_of_an_attribute(self) -> None:
    """'attributeType' is read and written, and nothing else beside it
    changes."""
    kinds = self.geometry.AttributeType
    each = self.geometry.Attribute.createWithAttributeType(
        3, 2, 5126, kinds.TexCoordAttribute)
    self.assertIs(each.attributeType, kinds.TexCoordAttribute)
    each.attributeType = kinds.TexCoord2Attribute
    self.assertIs(copy.copy(each).attributeType, kinds.TexCoord2Attribute)
    self.assertEqual((each.position, each.isVertexCoordinate), (3, 0))
    for wrong in (3, 'ColorAttribute', self.geometry.Type.FloatType):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          each.attributeType = wrong

  def test_a_set_that_reaches_too_far_is_refused(self) -> None:
    """Qt would read past the attributes, or past the vertices."""
    kinds = self.geometry
    many, wide, none, odd = (self._form(2, 4) for _ in range(4))
    many.count = 3
    wide.stride = 20
    none.attributes = []
    odd.attributes = [kinds.Attribute.create(0, 2, 7)]
    zero = self._form(2)
    zero.attributes = [kinds.Attribute.create(0, 0, 5126)]
    for form in (many, wide, none, odd, zero, kinds.AttributeSet()):
      with self.assertRaises(ValueError):
        kinds(form, 3)
    fewer = self._form(2, 4)
    fewer.count = 1
    self.assertEqual(kinds(fewer, 3).attributeCount(), 1)

  def test_the_vertices_are_an_array(self) -> None:
    """Every vertex is written in place, counted and gone through."""
    kinds = self.geometry
    geometry = kinds(kinds.defaultAttributes_Point2D(), 3)
    vertices = geometry.vertexDataAsPoint2D()
    self.assertEqual(len(vertices), 3)
    for place, vertex in enumerate(vertices):
      self.assertIsInstance(vertex, kinds.Point2D)
      vertex.set(place, 2 * place)
    vertices[-1].y = 9.0
    self.assertEqual(
        struct.unpack('6f', geometry.vertexData()), (0, 0, 1, 2, 2, 9))
    self.assertEqual([each.x for each in vertices[1:]], [1.0, 2.0])
    for wrong in (3, -4, 10 ** 12):
      with self.subTest(wrong=wrong):
        with self.assertRaises(IndexError):
          vertices[wrong]
    with self.assertRaises(TypeError):
      vertices['0']

  def test_the_other_two_forms_of_vertices(self) -> None:
    """Vertices with a place in a texture, and with a colour."""
    kinds = self.geometry
    textured = kinds(kinds.defaultAttributes_TexturedPoint2D(), 2)
    textured.vertexDataAsTexturedPoint2D()[1].set(1.0, 2.0, 0.5, 0.25)
    self.assertEqual(
        struct.unpack_from('4f', textured.vertexData(), 16),
        (1.0, 2.0, 0.5, 0.25))
    coloured = kinds(kinds.defaultAttributes_ColoredPoint2D(), 2)
    coloured.vertexDataAsColoredPoint2D()[1].set(1.0, 2.0, 255, 0, 7, 9)
    self.assertEqual(
        struct.unpack_from('2f4B', coloured.vertexData(), 12),
        (1.0, 2.0, 255, 0, 7, 9))
    for call in (textured.vertexDataAsPoint2D,
                 textured.vertexDataAsColoredPoint2D,
                 coloured.vertexDataAsTexturedPoint2D):
      with self.assertRaises(ValueError):
        call()

  def test_the_indexes(self) -> None:
    """The indexes are whole numbers of the type the geometry was made
    with."""
    kinds = self.geometry
    short = kinds(kinds.defaultAttributes_Point2D(), 3, 6)
    short.indexDataAsUShort()[5] = 65535
    self.assertEqual(short.indexDataAsUShort()[5], 65535)
    self.assertEqual(bytes(short.indexData())[10:], b'\xff\xff')
    with self.assertRaises(IndexError):
      short.indexDataAsUShort()[6] = 1
    with self.assertRaises(ValueError):
      short.indexDataAsUShort()[0] = 65536
    with self.assertRaises(ValueError):
      short.indexDataAsUInt()
    long = kinds(kinds.defaultAttributes_Point2D(), 3, 2,
                 kinds.Type.UnsignedIntType)
    long.indexDataAsUInt()[1] = 2 ** 32 - 1
    self.assertEqual(long.indexDataAsUInt()[1], 2 ** 32 - 1)
    with self.assertRaises(ValueError):
      long.indexDataAsUShort()
    bare = kinds(kinds.defaultAttributes_Point2D(), 3)
    self.assertEqual(len(bare.indexDataAsUShort()), 0)

  def test_other_memory_ends_what_was_read(self) -> None:
    """'allocate' gives other memory: a vertex and a view kept from before
    say so, and the array goes on with the new vertices."""
    kinds = self.geometry
    geometry = kinds(kinds.defaultAttributes_Point2D(), 300)
    vertices = geometry.vertexDataAsPoint2D()
    vertex, view = vertices[299], geometry.vertexData()
    geometry.allocate(300)
    vertex.set(1.0, 2.0)
    self.assertEqual(struct.unpack_from('2f', view, 2392), (1.0, 2.0))
    geometry.allocate(5, 3)
    with self.assertRaises(RuntimeError):
      vertex.set(1.0, 2.0)
    with self.assertRaises(ValueError):
      view[0] = 1
    self.assertEqual(len(vertices), 5)
    vertices[4].set(1.0, 2.0)
    self.assertEqual((vertices[4].x, geometry.indexCount()), (1.0, 3))

  def test_memory_in_use_is_not_taken_away(self) -> None:
    """A piece of a view cannot be ended, so 'allocate' is refused."""
    kinds = self.geometry
    geometry = kinds(kinds.defaultAttributes_Point2D(), 300)
    piece = geometry.vertexData()[8:16]
    with self.assertRaises(BufferError):
      geometry.allocate(5)
    piece[0] = 1
    self.assertEqual(geometry.vertexCount(), 300)
    del piece
    geometry.allocate(5)
    self.assertEqual(geometry.vertexCount(), 5)

  def test_a_view_holds_the_geometry(self) -> None:
    """What was read of a geometry nobody else holds is there still."""
    kinds = self.geometry
    view = kinds(kinds.defaultAttributes_Point2D(), 500).vertexData()
    vertex = kinds(
        kinds.defaultAttributes_Point2D(), 500).vertexDataAsPoint2D()[499]
    gc.collect()
    view[3999] = 7
    vertex.set(3.0, 4.0)
    self.assertEqual((view[3999], vertex.y), (7, 4.0))

  def test_counts_there_is_memory_for(self) -> None:
    """Fewer vertices or indexes are drawn, and as many again, but no more
    than there is memory for."""
    kinds = self.geometry
    geometry = kinds(kinds.defaultAttributes_Point2D(), 100, 60)
    geometry.setVertexCount(10)
    geometry.setIndexCount(6)
    self.assertEqual(len(geometry.vertexDataAsPoint2D()), 10)
    self.assertEqual(len(geometry.indexDataAsUShort()), 6)
    geometry.setVertexCount(100)
    geometry.setIndexCount(60)
    for call, wrong in ((geometry.setVertexCount, 101),
                        (geometry.setVertexCount, -1),
                        (geometry.setIndexCount, 61),
                        (geometry.setIndexCount, -1),
                        (geometry.allocate, -1),
                        (geometry.allocate, 2 ** 29)):
      with self.subTest(call=call.__name__, wrong=wrong):
        with self.assertRaises(ValueError):
          call(wrong)
    self.assertEqual((geometry.vertexCount(), geometry.indexCount()),
                     (100, 60))
    geometry.allocate(20, 6)
    with self.assertRaises(ValueError):
      geometry.setIndexCount(60)

  def test_a_geometry_qt_cannot_make(self) -> None:
    """A type of index there is not, for which Qt ends the program, and
    counts that are none."""
    kinds = self.geometry
    form = kinds.defaultAttributes_Point2D()
    for wrong in ((3, 3, 7), (3, 3, kinds.Type.FloatType), (-1,), (3, -3),
                  (2 ** 31 - 1,)):
      with self.subTest(wrong=wrong):
        with self.assertRaises(ValueError):
          kinds(form, *wrong)

  def test_a_rectangle_is_written(self) -> None:
    """The three functions writing a rectangle write four vertices, and
    refuse a geometry that has others. It stays Python's own."""
    kinds = self.geometry
    rect = QRectF(1, 2, 10, 20)
    plain = kinds(kinds.defaultAttributes_Point2D(), 4)
    kinds.updateRectGeometry(plain, rect)
    self.assertEqual([(each.x, each.y) for each in
                      plain.vertexDataAsPoint2D()],
                     [(1, 2), (1, 22), (11, 2), (11, 22)])
    self.assertTrue(plain.uglySide.isOwned())
    textured = kinds(kinds.defaultAttributes_TexturedPoint2D(), 4)
    kinds.updateTexturedRectGeometry(textured, rect, QRectF(0, 0, 1, 1))
    self.assertEqual(textured.vertexDataAsTexturedPoint2D()[3].tx, 1.0)
    coloured = kinds(kinds.defaultAttributes_ColoredPoint2D(), 4)
    kinds.updateColoredRectGeometry(coloured, rect)
    self.assertEqual(coloured.vertexDataAsColoredPoint2D()[2].x, 11.0)
    few = kinds(kinds.defaultAttributes_Point2D(), 3)
    for wrong in (few, textured, coloured):
      with self.assertRaises(ValueError):
        kinds.updateRectGeometry(wrong, rect)
    with self.assertRaises(ValueError):
      kinds.updateTexturedRectGeometry(plain, rect, rect)
    with self.assertRaises(ValueError):
      kinds.updateColoredRectGeometry(plain, rect)
    with self.assertRaises(TypeError):
      kinds.updateRectGeometry(None, rect)

  def test_a_node_rebuilds_a_geometry(self) -> None:
    """The static functions of QSGImageNode and QSGNinePatchNode writing a
    geometry of the caller: a wrong one is refused."""
    from cutienator.QtGui import QVector4D
    from cutienator.QtQuick import QSGImageNode, QSGNinePatchNode
    kinds, rect = self.geometry, QRectF(0, 0, 40, 40)
    plain = kinds(kinds.defaultAttributes_Point2D(), 4)
    few = kinds(kinds.defaultAttributes_TexturedPoint2D(), 3)
    flags = QSGImageNode.TextureCoordinatesTransformMode()
    texture = self._texture()
    for wrong in (plain, few):
      with self.assertRaises(ValueError):
        QSGImageNode.rebuildGeometry(wrong, texture, rect, rect, flags)
    with self.assertRaises(TypeError):
      QSGImageNode.rebuildGeometry(None, texture, rect, rect, flags)
    with self.assertRaises(ValueError):
      QSGNinePatchNode.rebuildGeometry(
          texture, plain, QVector4D(1, 1, 1, 1), rect, 1.0)
    vertex = few.vertexDataAsTexturedPoint2D()[0]
    QSGNinePatchNode.rebuildGeometry(
        texture, few, QVector4D(2, 2, 2, 2), rect, 1.0)
    self.assertEqual((few.vertexCount(), few.indexCount()), (16, 28))
    self.assertEqual(few.vertexDataAsTexturedPoint2D()[15].x, 40.0)
    self.assertEqual(few.indexDataAsUShort()[1], 4)
    with self.assertRaises(RuntimeError):
      vertex.set(1, 2, 3, 4)
    few.setIndexCount(28)
    with self.assertRaises(ValueError):
      few.setIndexCount(29)
    for wrong in ((None, few), (texture, None)):
      with self.assertRaises(TypeError):
        QSGNinePatchNode.rebuildGeometry(
            *wrong, QVector4D(2, 2, 2, 2), rect, 1.0)

  def test_the_counts_after_a_rebuild(self) -> None:
    """A geometry a node rebuilt has memory for what it was rebuilt for, also
    where its counts are what they were with more memory."""
    from cutienator.QtGui import QVector4D
    from cutienator.QtQuick import QSGNinePatchNode
    kinds, rect = self.geometry, QRectF(0, 0, 40, 40)
    form = kinds.defaultAttributes_TexturedPoint2D()
    texture = self._texture()
    geometry = kinds(form, 100, 100)
    geometry.setVertexCount(4)
    geometry.setIndexCount(0)
    for border, counts in ((2, (16, 28)), (0, (4, 0))):
      QSGNinePatchNode.rebuildGeometry(
          texture, geometry, QVector4D(*[border] * 4), rect, 1.0)
      self.assertEqual(
          (geometry.vertexCount(), geometry.indexCount()), counts)
    for call in (geometry.setVertexCount, geometry.setIndexCount):
      with self.assertRaises(ValueError):
        call(100)

  def test_a_geometry_its_node_removes(self) -> None:
    """A node that owns its geometry removes it as it is given another: what
    was read of it says so, and is not taken away from a program that goes on
    using it."""
    from cutienator.QtQuick import QSGGeometryNode, QSGNode
    kinds, node = self.geometry, QSGGeometryNode()
    first, second, third = (
        kinds(kinds.defaultAttributes_Point2D(), 300) for _ in range(3))
    node.setGeometry(first)
    node.setGeometry(second)
    self.assertEqual(first.vertexCount(), 300)
    node.setFlag(QSGNode.Flag.OwnsGeometry)
    node.setGeometry(second)
    vertex, view = second.vertexDataAsPoint2D()[299], second.vertexData()
    piece = view[8:16]
    with self.assertRaises(BufferError):
      node.setGeometry(third)
    self.assertIs(node.geometry(), second)
    vertex.set(1.0, 2.0)
    del piece
    node.setGeometry(third)
    self.assertIs(node.geometry(), third)
    for call in (second.vertexCount, second.vertexData,
                 lambda: vertex.set(1.0, 2.0)):
      with self.assertRaises(RuntimeError):
        call()
    with self.assertRaises(ValueError):
      view[0] = 1
    node.setGeometry(None)
    self.assertIsNone(node.geometry())
    with self.assertRaises(RuntimeError):
      third.vertexCount()

  @staticmethod
  def _texture() -> Any:
    """Gives a texture of 8 by 8 that has no memory on a graphics card."""
    from cutienator.QtQuick import QSGTexture

    class Plain(QSGTexture):
      """A texture of a program."""

      def comparisonKey(self) -> int:
        """Seven."""
        return 7

      def textureSize(self) -> QSize:
        """Eight by eight."""
        return QSize(8, 8)

      def hasAlphaChannel(self) -> bool:
        """It has one."""
        return True

      def hasMipmaps(self) -> bool:
        """It has none."""
        return False

    return Plain()

  def test_a_node_takes_what_qt_draws(self) -> None:
    """Qt's renderer has no format for every type, and runs past the end of
    its own function without one."""
    from cutienator.QtQuick import QSGGeometryNode
    kinds, node = self.geometry, QSGGeometryNode()
    shorts, doubles, three = (self._form(2) for _ in range(3))
    shorts.attributes = [kinds.Attribute.create(0, 2, 5122)]
    doubles.stride = 16
    doubles.attributes = [kinds.Attribute.create(0, 2, 5130)]
    three.attributes = [kinds.Attribute.create(0, 3, 5121)]
    for form in (shorts, doubles, three):
      with self.assertRaises(ValueError):
        node.setGeometry(kinds(form, 3))
    with self.assertRaises(ValueError):
      node.setGeometry(kinds(self._form(2), 3, 0, 5121))
    self.assertIsNone(node.geometry())
    geometry = kinds(self._form(2, 4), 3)
    node.setGeometry(geometry)
    self.assertIs(node.geometry(), geometry)

  def test_geometries_are_drawn(self) -> None:
    """A scene of three items goes through Qt's renderer, on a QRhi that
    draws nothing: one with a form of vertices of the program's own, one
    with indexes and a clip. Qt removes the geometries with their nodes."""
    from cutienator.QtQuick import QQuickItem, QQuickWindow
    from cutienator.QtQuick import QSGRendererInterface
    app = QApplication.instance() or QApplication(['p205'])
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)
    drawn = []
    test = self

    class Item(QQuickItem):
      """An item that draws a geometry of its own."""

      def updatePaintNode(self, old: Any, data: Any) -> Any:
        """Gives the nodes of the item, made once."""
        if old is None:
          old = test._nodes(len(drawn))
          drawn.append(old)
        return old

    window, frame = self._window()
    items = [Item() for _ in range(3)]
    for item in items:
      item.setFlag(QQuickItem.Flag.ItemHasContents)
      item.setParentItem(window.contentItem())
      item.setWidth(64)
      item.setHeight(48)
    frame()
    gc.collect()
    frame()
    self.assertEqual(len(drawn), 3)
    drawn.clear()
    for item in items:
      item.setParentItem(None)
    frame()
    gc.collect()
    frame()
    self.assertIsNotNone(app)

  def _nodes(self, number: int) -> Any:
    """Gives the nodes of one item of the scene, which Qt removes with all
    they have. The sets of attributes are nobody's by then."""
    from cutienator.QtQuick import QSGClipNode, QSGFlatColorMaterial
    from cutienator.QtQuick import QSGGeometryNode, QSGNode
    from cutienator.QtQuick import QSGVertexColorMaterial
    kinds, node = self.geometry, QSGGeometryNode()
    if number == 0:
      geometry = kinds(self._form(2, 3), 30)
      view = geometry.vertexData()
      for place in range(30):
        struct.pack_into(
            '5f', view, 20 * place, place, place % 5, 1.0, 1.0, 1.0)
      material = QSGFlatColorMaterial()
    else:
      geometry = kinds(kinds.defaultAttributes_ColoredPoint2D(), 4, 6)
      for place, vertex in enumerate(geometry.vertexDataAsColoredPoint2D()):
        vertex.set(place % 2 * 30, place // 2 * 30, 255, 0, 0, 255)
      for place, index in enumerate((0, 1, 2, 2, 1, 3)):
        geometry.indexDataAsUShort()[place] = index
      geometry.setDrawingMode(kinds.DrawingMode.DrawTriangles)
      material = QSGVertexColorMaterial()
    node.setGeometry(geometry)
    node.setMaterial(material)
    node.setFlag(QSGNode.Flag.OwnsGeometry)
    node.setFlag(QSGNode.Flag.OwnsMaterial)
    if number < 2:
      return node
    clip = QSGClipNode()
    corners = kinds(kinds.defaultAttributes_Point2D(), 4)
    kinds.updateRectGeometry(corners, QRectF(5, 5, 9, 9))
    clip.setGeometry(corners)
    clip.setFlag(QSGNode.Flag.OwnsGeometry)
    node.setFlag(QSGNode.Flag.OwnedByParent)
    clip.appendChildNode(node)
    return clip

  def _window(self) -> List[Any]:
    """Gives a window drawn into a texture, and a function drawing one
    frame of it."""
    from cutienator.QtGui import QRhiColorAttachment, QRhiTexture
    from cutienator.QtGui import QRhiTextureRenderTargetDescription
    from cutienator.QtQuick import QQuickRenderControl, QQuickRenderTarget
    from cutienator.QtQuick import QQuickWindow
    control = QQuickRenderControl()
    window = QQuickWindow(control)
    window.resize(128, 96)
    self.assertTrue(control.initialize())
    rhi = control.rhi()
    texture = rhi.newTexture(
        QRhiTexture.Format.RGBA8, QSize(128, 96), 1,
        QRhiTexture.Flag.RenderTarget)
    self.assertTrue(texture.create())
    target = rhi.newTextureRenderTarget(
        QRhiTextureRenderTargetDescription(QRhiColorAttachment(texture)))
    passes = target.newCompatibleRenderPassDescriptor()
    target.setRenderPassDescriptor(passes)
    self.assertTrue(target.create())
    window.setRenderTarget(QQuickRenderTarget.fromRhiRenderTarget(target))
    kept = (control, texture, target, passes)

    def frame() -> None:
      """Draws one frame."""
      control = kept[0]
      control.polishItems()
      control.beginFrame()
      control.sync()
      control.render()
      control.endFrame()

    return [window, frame]


class TestGraphicsView(unittest.TestCase):
  """
  'drawItems' of a graphics view and a scene, and 'sizeHint' of an item of a
  layout.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    cls.app = QApplication.instance() or QApplication(['p205'])

  def test_an_override_is_handed_lists(self) -> None:
    """With 'IndirectPainting' Qt calls 'drawItems' of the view, which calls
    that of the scene: each is handed the items and an option for each, and
    what it hands on is drawn."""
    seen, kept = [], []

    class Scene(QGraphicsScene):
      """A scene that draws all but the last item."""

      def drawItems(self, painter: Any, numItems: int, items: Any,
                    options: Any, widget: Any = None) -> None:
        """Notes the items."""
        seen.append(('scene', numItems, items, len(options), widget))
        super().drawItems(
            painter, numItems - 1, items[:-1], options[:-1], widget)

    class View(QGraphicsView):
      """A view that notes what it is handed."""

      def drawItems(self, painter: Any, numItems: int, items: Any,
                    options: Any) -> None:
        """Notes the items and where each is exposed."""
        seen.append(('view', numItems, items,
                     [each.exposedRect.width() for each in options]))
        kept.extend(options)
        super().drawItems(painter, numItems, items, options)

    scene, view = self._scene(Scene), None
    first, second = scene.items(Qt.SortOrder.AscendingOrder)
    view = View(scene)
    view.setOptimizationFlag(
        QGraphicsView.OptimizationFlag.IndirectPainting)
    view.setFrameStyle(0)
    view.resize(40, 20)
    image = view.grab().toImage()
    self.assertEqual(seen[0][:3], ('view', 2, [first, second]))
    self.assertEqual(len(seen[0][3]), 2)
    self.assertGreater(min(seen[0][3]), 0.0)
    self.assertEqual(seen[1], ('scene', 2, [first, second], 2,
                               view.viewport()))
    self.assertIsInstance(seen[0][2][0], QGraphicsRectItem)
    self.assertEqual(image.pixelColor(5, 10), QColor(255, 0, 0))
    self.assertNotEqual(image.pixelColor(30, 10), QColor(0, 0, 255))
    #  Qt's own options are gone; these are copies.
    self.assertIsInstance(kept[1], QStyleOptionGraphicsItem)
    self.assertGreater(kept[1].exposedRect.width(), 0.0)

  @staticmethod
  def _scene(kind: type) -> Any:
    """Gives a scene of 40 by 20: its left half red, its right half
    blue."""
    scene = kind(0, 0, 40, 20)
    for x, color in ((0, QColor(255, 0, 0)), (20, QColor(0, 0, 255))):
      item = scene.addRect(QRectF(x, 0, 20, 20))
      item.setBrush(color)
      item.setPen(Qt.PenStyle.NoPen)
    return scene

  def test_items_are_drawn_by_hand(self) -> None:
    """A program calls 'drawItems' with a list, a QList or a tuple, and with
    one option where there is one item."""
    scene = self._scene(QGraphicsScene)
    first, second = scene.items(Qt.SortOrder.AscendingOrder)
    option = QStyleOptionGraphicsItem()
    for items, options, colors in (
        ([first], option, ('#ff0000', '#ffffff')),
        ([first, second], [option], ('#ff0000', '#ffffff')),
        ((second,), (option,), ('#ffffff', '#0000ff')),
        (scene.items(), [option, option], ('#ff0000', '#0000ff'))):
      count = min(len(items), 1 if options is option else len(options))
      image = QImage(40, 20, QImage.Format.Format_ARGB32)
      image.fill(QColor(255, 255, 255))
      painter = QPainter(image)
      scene.drawItems(painter, count, items, options)
      painter.end()
      self.assertEqual((image.pixelColor(5, 10).name(),
                        image.pixelColor(30, 10).name()), colors)
    self.assertEqual(len(scene.items()), 2)

  def test_wrong_items_are_refused(self) -> None:
    """More than there are, what is no item, and an address."""
    scene = self._scene(QGraphicsScene)
    view, option = QGraphicsView(scene), QStyleOptionGraphicsItem()
    items = [*scene.items()]
    image = QImage(40, 20, QImage.Format.Format_ARGB32)
    painter = QPainter(image)
    for target in (scene, view):
      for wrong, error in (((3, items, [option] * 3), ValueError),
                           ((2, items, [option]), ValueError),
                           ((2, items, option), ValueError),
                           ((1, [], option), ValueError),
                           ((1, [None], option), TypeError),
                           ((1, [scene], option), TypeError),
                           ((1, items, [items[0]]), TypeError),
                           ((1, items, None), TypeError),
                           ((1, items, iter([option])), TypeError),
                           ((1, 4096, option), TypeError)):
        with self.subTest(target=target, wrong=wrong):
          with self.assertRaises(error):
            target.drawItems(painter, *wrong)
      with self.assertRaises(TypeError):
        target.drawItems(None, 1, items, option)
      target.drawItems(painter, 0, [], [])
      target.drawItems(painter, -1, items, option)
    painter.end()

  def test_the_hint_of_an_item_in_a_layout(self) -> None:
    """A layout inside a layout comes back as a plain item, whose 'sizeHint'
    is asked without a constraint, as Qt declares it."""
    preferred = Qt.SizeHint.PreferredSize
    inner, outer = QGraphicsLinearLayout(), QGraphicsLinearLayout()
    held = QGraphicsWidget()
    held.setPreferredSize(30, 20)
    inner.setContentsMargins(0, 0, 0, 0)
    inner.addItem(held)
    outer.addItem(inner)
    window = QGraphicsWidget()
    window.setLayout(outer)
    del inner
    gc.collect()
    item = outer.itemAt(0)
    self.assertEqual(item.sizeHint(preferred), QSizeF(30, 20))
    self.assertEqual(item.sizeHint(preferred, QSizeF()), QSizeF(30, 20))
    self.assertEqual(item.effectiveSizeHint(preferred), QSizeF(30, 20))

  def test_the_hint_a_program_writes(self) -> None:
    """A class of a program writes 'sizeHint' as before, and has none of Qt
    to call upwards."""
    preferred = Qt.SizeHint.PreferredSize

    class Item(QGraphicsLayoutItem):
      """An item of a layout of a program."""

      def sizeHint(self, which: Any, constraint: Any = QSizeF()) -> QSizeF:
        """Three by four."""
        return QSizeF(3, 4)

    class Upwards(QGraphicsLayoutItem):
      """One that asks Qt."""

      def sizeHint(self, which: Any, constraint: Any = QSizeF()) -> QSizeF:
        """Asks what Qt has not."""
        return super().sizeHint(which)

    self.assertEqual(Item().sizeHint(preferred), QSizeF(3, 4))
    self.assertEqual(Item().effectiveSizeHint(preferred), QSizeF(3, 4))
    with self.assertRaises(NotImplementedError):
      Upwards().sizeHint(preferred)


if __name__ == '__main__':
  unittest.main()
