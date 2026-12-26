"""
TestSaidByAnOperator writes into a QDebug and a QDataStream what C++ writes
there by an operator Qt has for one class alone: types without a meta-object,
the parts of Qt's rendering layer, and what is written by its address, as an
event, a widget or a node. By hand: the texts are those a program in C++
gets.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import Any

from cutienator.QtCore import QByteArray, QCborKnownTags, QCborSimpleType
from cutienator.QtCore import QBuffer, QDataStream, QDebug, QDir, QEvent
from cutienator.QtCore import QIODevice, QMetaType, QObject, QPointF, QRect
from cutienator.QtCore import QRegularExpression, QSize, QTimerEvent
from cutienator.QtCore import QVariant, Qt
from cutienator.occult import Rituals

from worktoy.work_test import BaseTest

NONE = Qt.KeyboardModifier.NoModifier
LEFT = Qt.MouseButton.LeftButton


class TestSaidByAnOperator(BaseTest):
  """TestSaidByAnOperator reads what is written of values of odd types."""

  def _need(self, *partNames: str) -> None:
    """Skips a test where a package of Qt is not installed; else makes the
    application."""
    for partName in partNames:
      if partName not in Rituals.getInstalledParts():
        self.skipTest('%s is not installed here' % partName)
    if 'QtWidgets' in Rituals.getInstalledParts():
      from cutienator.QtWidgets import QApplication as Application
    else:
      from cutienator.QtGui import QGuiApplication as Application
    self.app = Application.instance() or Application([])

  def said(self, value: Any, text: str) -> None:
    """Checks what 'toString', '<<' and a tuple write of a value, where '@'
    stands for an address."""
    pattern = '^%s$' % ''.join(
        '0x[0-9a-f]+' if each == '@' else
        ('\\' + each if not each.isalnum() and each.isascii() else each)
        for each in text)
    with self.subTest(text=text):
      self.assertRegex(QDebug.toString(value), pattern)
      held = QByteArray()
      buffer = QBuffer(held)
      buffer.open(QIODevice.OpenModeFlag.WriteOnly)
      debug = QDebug(buffer)
      debug.nospace() << value << (value,)
      del debug
      whole = bytes(held).decode()
      self.assertRegex(whole, '%sstd::tuple\\(%s\\)$' % (
          pattern[:-1], pattern[1:-1]))

  def test_members_no_type_knew(self) -> None:
    """A member of an enumerating class Qt declares without Q_ENUM is written
    by its name all the same, where Qt has an operator for it."""
    pattern = QRegularExpression.PatternOption
    for value, text in (
        (QDir.Filter.Files, 'QDir::Filters( Files ) '),
        (QDir.Filter.Files | QDir.Filter.Hidden,
         'QDir::Filters( Files|Hidden ) '),
        (QIODevice.OpenModeFlag.ReadWrite | QIODevice.OpenModeFlag.Text,
         'OpenMode("ReadOnly|Text|WriteOnly")'),
        (pattern.CaseInsensitiveOption | pattern.MultilineOption,
         'QRegularExpression::PatternOptions('
         '"CaseInsensitiveOption|MultilineOption")'),
        (QCborSimpleType.Null, 'QCborSimpleType::Null'),
        (QCborSimpleType(200), 'QCborSimpleType(200)'),
        (QCborKnownTags.Url, 'QCborKnownTags::Url'),
        (QVariant.Type.Color, 'QVariant::QColor')):
      self.said(value, text)

  def test_members_of_sound_and_pictures(self) -> None:
    """The same for sound, video and the items of a scene."""
    self._need('QtMultimedia', 'QtWidgets')
    from cutienator.QtMultimedia import QAudio, QAudioFormat, QVideoFrame
    from cutienator.QtWidgets import QGraphicsItem
    flag = QGraphicsItem.GraphicsItemFlag
    for value, text in (
        (QAudio.Error.OpenError, 'OpenError'),
        (QAudio.State.ActiveState, 'ActiveState'),
        (QAudio.VolumeScale.CubicVolumeScale, 'CubicVolumeScale'),
        (QAudioFormat.SampleFormat.Float, 'Float'),
        (QVideoFrame.HandleType.RhiTextureHandle, 'RhiTextureHandle'),
        (QGraphicsItem.GraphicsItemChange.ItemPositionChange,
         'ItemPositionChange'),
        (flag.ItemIsMovable | flag.ItemIsSelectable,
         '(ItemIsMovable|ItemIsSelectable)')):
      self.said(value, text)

  def test_parts_of_the_rendering_layer(self) -> None:
    """What a program gives Qt's rendering layer."""
    self._need('QtGui')
    from cutienator.QtGui import QRhiDepthStencilClearValue, QRhiDriverInfo
    from cutienator.QtGui import QRhiScissor, QRhiStats, QRhiViewport
    from cutienator.QtGui import QRhiVertexInputAttribute, QShader
    from cutienator.QtGui import QRhiVertexInputBinding, QShaderDescription
    from cutienator.QtGui import QRhiVertexInputLayout, QShaderKey
    from cutienator.QtGui import QShaderVersion
    layout = QRhiVertexInputLayout()
    layout.setBindings([QRhiVertexInputBinding(8)])
    for value, text in (
        (QRhiViewport(1, 2, 3, 4),
         'QRhiViewport(bottom-left-x=1 bottom-left-y=2 width=3 height=4 '
         'minDepth=0 maxDepth=1)'),
        (QRhiScissor(1, 2, 3, 4),
         'QRhiScissor(bottom-left-x=1 bottom-left-y=2 width=3 height=4)'),
        (QRhiDepthStencilClearValue(.5, 3),
         'QRhiDepthStencilClearValue(depth-clear=0.5 stencil-clear=3)'),
        (QRhiVertexInputAttribute(
            0, 1, QRhiVertexInputAttribute.Format.Float2, 4),
         'QRhiVertexInputAttribute(binding=0 location=1 format=2 offset=4)'),
        (layout,
         'QRhiVertexInputLayout(bindings=QVarLengthArray('
         'QRhiVertexInputBinding(stride=8 cls=0 step-rate=1)) '
         'attributes=QVarLengthArray())'),
        (QRhiDriverInfo(),
         'QRhiDriverInfo(deviceName="" deviceId=0x0 vendorId=0x0 '
         'deviceType=Unknown)'),
        (QRhiStats(),
         'QRhiStats(totalPipelineCreationTime=0 blockCount=0 allocCount=0 '
         'usedBytes=0 unusedBytes=0 totalUsageBytes=0)'),
        (QShader(), 'QShader()'),
        (QShaderVersion(440), 'Version(440 QFlags())'),
        (QShaderKey(QShader.Source.GlslShader, QShaderVersion(440)),
         'ShaderKey(1 Version(440 QFlags()) 0)'),
        (QShaderDescription(), 'QShaderDescription(null)'),
        (QShaderDescription.BlockVariable(),
         'BlockVariable("" "" offset=0 size=0)')):
      self.said(value, text)

  def test_events(self) -> None:
    """An event, as C++ writes 'qDebug() << event'."""
    self._need('QtGui')
    from cutienator.QtGui import QFocusEvent, QKeyEvent, QMouseEvent
    from cutienator.QtGui import QPaintEvent, QResizeEvent
    kind = QEvent.Type
    for value, text in (
        (QEvent(kind.Quit), 'QEvent(Quit, @)'),
        (QTimerEvent(3), 'QTimerEvent(id=3)'),
        (QKeyEvent(kind.KeyPress, Qt.Key.Key_A, NONE, 'a'),
         'QKeyEvent(KeyPress, Key_A, text="a")'),
        (QResizeEvent(QSize(3, 4), QSize(1, 2)),
         'QResizeEvent(3, 4, non-spontaneous)'),
        (QFocusEvent(kind.FocusIn, Qt.FocusReason.TabFocusReason),
         'QFocusEvent(FocusIn, TabFocusReason)'),
        (QPaintEvent(QRect(1, 2, 3, 4)),
         'QPaintEvent(QRegion(1,2 3x4))')):
      self.said(value, text)
    mouse = QMouseEvent(
        kind.MouseButtonPress, QPointF(1, 2), QPointF(3, 4), QPointF(5, 6),
        LEFT, LEFT, Qt.KeyboardModifier.ShiftModifier)
    self.assertTrue(QDebug.toString(mouse).startswith(
        'QMouseEvent(MouseButtonPress LeftButton, ShiftModifier pos=1,2 '
        'scn=3,4 gbl=5,6 dev='))
    #  C++ would read a QMouseEvent where there is none.
    with self.assertRaises(ValueError):
      QDebug.toString(QEvent(kind.MouseMove))

  def test_events_and_things_of_a_scene(self) -> None:
    """An event of a scene and its items."""
    self._need('QtWidgets')
    from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsSceneEvent
    from cutienator.QtWidgets import QGraphicsSceneMouseEvent
    from cutienator.QtWidgets import QGraphicsTextItem
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    event.setButton(LEFT)
    self.said(event, 'QGraphicsSceneMouseEvent(GraphicsSceneMousePress, '
                     'LeftButton, pos=0,0, scenePos=0,0, screenPos=0,0)')
    moved = QEvent.Type.GraphicsSceneMouseMove
    with self.assertRaises(ValueError):
      QDebug.toString(QGraphicsSceneEvent(moved))
    item = QGraphicsRectItem()
    item.setPos(1, 2)
    self.said(item, 'QGraphicsItem(@, pos=1,2)')
    self.said(QGraphicsTextItem('a'),
              'QGraphicsTextItem(@, pos=0,0, '
              'flags=(ItemUsesExtendedStyleOption))')

  def test_widgets_and_windows(self) -> None:
    """A widget is written by its own operator, which says more the louder
    the QDebug is; a class without one by that of a QObject."""
    self._need('QtWidgets')
    from cutienator.QtGui import QAction, QWindow
    from cutienator.QtWidgets import QDockWidget, QLabel, QTapGesture
    from cutienator.QtWidgets import QWidget
    page, window, plain = QWidget(), QWindow(), QObject()
    page.setObjectName('page')
    page.resize(30, 40)
    window.setObjectName('win')
    plain.setObjectName('plain')
    action, dock = QAction('Open'), QDockWidget('side')
    dock.setObjectName('dock')
    for value, text in (
        (page, 'QWidget(@, name="page")'), (QLabel(), 'QLabel(@)'),
        (window, 'QWindow(@, name="win")'),
        (plain, 'QObject(@, name = "plain")'),
        (action, 'QAction(@ text="Open" toolTip="Open" '
                 'menuRole=TextHeuristicRole enabled=true visible=true)'),
        (QTapGesture(), 'QTapGesture(state=NoGesture,position=0,0)'),
        (dock, 'QDockWidget(@->(ObjectName="dock"; floating=true; '
               'features=QFlags<QDockWidget::DockWidgetFeature>('
               'DockWidgetClosable|DockWidgetMovable|DockWidgetFloatable);'
               '))')):
      self.said(value, text)
    held = QByteArray()
    buffer = QBuffer(held)
    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
    debug = QDebug(buffer)
    debug.setVerbosity(7)
    debug << page
    del debug
    self.assertIn(b'window, 30x40+0+0', bytes(held))

  def test_items_and_nodes_of_qt_quick(self) -> None:
    """An item of Qt Quick and a node of its scene graph."""
    self._need('QtQuick')
    from cutienator.QtCore import QSizeF
    from cutienator.QtQuick import QQuickItem, QSGGeometryNode, QSGNode
    from cutienator.QtQuick import QSGOpacityNode, QSGTransformNode
    item = QQuickItem()
    item.setObjectName('item')
    item.setSize(QSizeF(3, 4))
    for value, text in (
        (item, 'QQuickItem(@, name="item", parent=0x0, geometry=0,0 3x4)'),
        (QSGNode(), 'Node(@flags=1)'),
        (QSGTransformNode(), 'TransformNode(@identity)'),
        (QSGOpacityNode(), 'OpacityNode(@opacity=1combined=1)'),
        (QSGGeometryNode(), 'GeometryNode(@no geometry)')):
      with self.subTest(text=text):
        self.assertRegex(
            QDebug.toString(value).replace(' ', ''),
            '^%s$' % ''.join('0x[0-9a-f]+' if each == '@' else (
                '\\' + each if not each.isalnum() else each)
                for each in text.replace(' ', '')))

  def test_each_written_by_its_address(self) -> None:
    """Each class C++ writes by its address names its nearest operator, and
    its type has one."""
    named = {
        'QtCore': ('QEvent',),
        'QtGui': ('QInputDevice', 'QPointingDevice', 'QWindow', 'QScreen',
                  'QAccessibleInterface', 'QOpenGLContext', 'QAction',
                  'QOpenGLContextGroup', 'QPlatformSurface'),
        'QtOpenGL': ('QOpenGLTexture',),
        'QtQuick': ('QQuickItem', 'QQuickWindow', 'QSGNode'),
        'QtQuickControls2': ('QQuickAttachedPropertyPropagator',),
        'QtWidgets': ('QWidget', 'QDockWidget', 'QGesture', 'QGestureEvent',
                      'QGraphicsItem', 'QGraphicsObject',
                      'QGraphicsSceneEvent')}
    for partName, names in named.items():
      if partName not in Rituals.getInstalledParts():
        continue
      package = importlib.import_module('cutienator.' + partName)
      for name in names:
        with self.subTest(name=name):
          said = vars(getattr(package, name))['__said_by_address__']
          self.assertEqual(said[1], name)
          held = QMetaType._cuteOwning(Rituals.callFrom(
              said[0], 'ritual_address_type_%s' % name))
          self.assertTrue(held.hasRegisteredDebugStreamOperator())
          self.assertEqual(held.name(), 'CuteSaid%s' % name)

  def test_a_texture_without_opengl(self) -> None:
    """C++ asks OpenGL whether the texture is bound, and reads through
    nothing where no context is current."""
    self._need('QtGui', 'QtOpenGL')
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtOpenGL import QOpenGLTexture
    if QOpenGLContext.currentContext() is not None:
      self.skipTest('a context is current here')
    texture = QOpenGLTexture(QOpenGLTexture.Target.Target2D)
    with self.assertRaises(RuntimeError):
      QDebug.toString(texture)

  def test_into_a_data_stream(self) -> None:
    """Two types a QDataStream refused: a simple type of CBOR, and a message
    of Modbus as such, not a request nor a response."""
    for value, read in ((QCborSimpleType.Null, b'\x16'),
                        (QCborSimpleType(200), b'\xc8')):
      held = QByteArray()
      stream = QDataStream(held, QIODevice.OpenModeFlag.WriteOnly)
      stream << value
      self.assertEqual(bytes(held), read)
      stream = QDataStream(held)
      self.assertEqual(stream >> QCborSimpleType, value)
    if 'QtSerialBus' not in Rituals.getInstalledParts():
      self.skipTest('QtSerialBus is not installed here')
    from cutienator.QtSerialBus import QModbusExceptionResponse, QModbusPdu
    code = QModbusPdu.FunctionCode.ReadCoils
    for pdu, read in (
        (QModbusPdu(code, QByteArray(b'ab')), b'\x01ab'),
        (QModbusPdu(QModbusExceptionResponse(
            code, QModbusPdu.ExceptionCode.IllegalDataValue)), b'\x81\x03')):
      held = QByteArray()
      stream = QDataStream(held, QIODevice.OpenModeFlag.WriteOnly)
      self.assertIs(stream << pdu, stream)
      self.assertEqual(bytes(held), read)
