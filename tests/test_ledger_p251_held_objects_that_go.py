"""
Ledger P251: an object Qt holds by its bare address goes, with its parent or
by 'deleteLater', and the program goes on. Qt read through the address: an
animation, a state machine, a progress dialog, a stream whose socket is gone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any, Callable, List
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QBuffer, QCborStreamReader  # NOQA
from cutienator.QtCore import QCborStreamWriter, QCoreApplication  # NOQA
from cutienator.QtCore import QDataStream, QEvent  # NOQA
from cutienator.QtCore import QIdentityProxyModel, QObject  # NOQA
from cutienator.QtCore import QPropertyAnimation, QRect, QSize  # NOQA
from cutienator.QtCore import QSortFilterProxyModel, QStringListModel  # NOQA
from cutienator.QtCore import QTextStream, QThread, QTimer  # NOQA
from cutienator.QtCore import QTransposeProxyModel, QUrl  # NOQA
from cutienator.QtCore import QXmlStreamReader, QXmlStreamWriter  # NOQA
from cutienator.QtGui import QImage, QImageReader, QImageWriter  # NOQA
from cutienator.QtGui import QMovie, QPainter, QPdfWriter  # NOQA
from cutienator.QtGui import QStandardItemModel, QTextDocument  # NOQA
from cutienator.QtGui import QTextDocumentWriter, QVector3D  # NOQA
from cutienator.QtWidgets import QApplication, QDataWidgetMapper  # NOQA
from cutienator.QtWidgets import QGraphicsScene, QGraphicsView  # NOQA
from cutienator.QtWidgets import QLabel, QLineEdit, QProgressBar  # NOQA
from cutienator.QtWidgets import QProgressDialog, QPushButton  # NOQA
from cutienator.QtWidgets import QStyledItemDelegate, QTreeView  # NOQA
from cutienator.QtWidgets import QWidget  # NOQA
from cutienator.occult import Rituals  # NOQA

GIF = (b'GIF89a\x02\x00\x02\x00\x80\x00\x00\xff\x00\x00\x00\x00\xff!\xff\x0b'
       b'NETSCAPE2.0\x03\x01\x00\x00\x00!\xf9\x04\x04\x05\x00\x00\x00,\x00'
       b'\x00\x00\x00\x02\x00\x02\x00\x00\x02\x02\x84Q\x00!\xf9\x04\x04\x05'
       b'\x00\x00\x00,\x00\x00\x00\x00\x02\x00\x02\x00\x00\x02\x02\x8cS\x00;')


class _Going(TestCase):
  """What the tests share."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def setUp(self) -> None:
    """Holds what fills freed memory again."""
    self.kept = []  # type: List[Any]

  def _flush(self) -> None:
    """Has Qt do what waits, the removals too, and memory filled again."""
    for _ in range(3):
      self.app.processEvents()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.kept.append([bytes(300) for _ in range(400)])

  def _remove(self, *objects: Any) -> None:
    """Has Qt remove some objects."""
    for each in objects:
      each.deleteLater()
    self._flush()

  def _look(self, widget: QWidget) -> None:
    """Has a widget drawn."""
    widget.resize(200, 150)
    widget.show()
    self._flush()
    widget.grab()

  def _part(self, name: str) -> Any:
    """A part of Qt, or no test where it is not here."""
    if name not in Rituals.getInstalledParts():
      self.skipTest('%s is not here' % name)
    return __import__('cutienator.%s' % name, fromlist=['x'])


class TestDevices(_Going):
  """A device that goes with its parent, as a socket or a file."""

  def _device(self, data: bytes = b'') -> QBuffer:
    """A device in 'self.page', open both ways."""
    self.page = QObject()
    held = QBuffer(self.page)
    held.setData(data)
    held.open(QBuffer.OpenModeFlag.ReadWrite)
    return held

  def _refused(self, *works: Callable) -> None:
    """After the parent of the device went, each raises RuntimeError."""
    self._remove(self.page)
    for work in works:
      with self.assertRaises(RuntimeError):
        work()

  def test_text(self) -> None:
    """A QTextStream reads until then, and says so after."""
    stream = QTextStream(self._device(b'one\ntwo\n'))
    self.assertEqual(stream.readLine(), 'one')
    self._refused(stream.readLine, stream.atEnd, stream.device)
    stream = QTextStream(self._device())
    stream << 'abc'
    self._refused(stream.flush)
    del stream
    other = QTextStream()
    other.setDevice(self._device(b'one'))
    self._refused(other.readAll)

  def test_data(self) -> None:
    """Binary data, XML and CBOR."""
    stream = QDataStream(self._device(bytes(50)))
    self._refused(stream.atEnd)
    reader = QXmlStreamReader(self._device(b'<a><b/></a>'))
    reader.readNext()
    self._refused(reader.readNext, reader.device)
    writer = QXmlStreamWriter(self._device())
    writer.writeStartElement('a')
    self._refused(lambda: writer.writeStartElement('b'))
    small = QCborStreamWriter(self._device())
    small.append(5)
    self._refused(lambda: small.append('abc'))
    read = QCborStreamReader(self._device(b'\x01' * 50))
    self._refused(read.next)

  def test_pictures(self) -> None:
    """Pictures and documents."""
    image = QImage(5, 5, QImage.Format.Format_RGB32)
    held = QBuffer()
    held.open(QBuffer.OpenModeFlag.ReadWrite)
    image.save(held, 'PNG')
    reader = QImageReader(self._device(bytes(held.data().data())))
    self.assertEqual(reader.size(), QSize(5, 5))
    self._refused(reader.read)
    writer = QImageWriter(self._device(), b'png')
    self._refused(lambda: writer.write(image))
    pages = QTextDocumentWriter(self._device(), b'plaintext')
    self._refused(lambda: pages.write(QTextDocument('abc')))

  def test_another_device(self) -> None:
    """One that was put in its place counts, and the first may go."""
    first = self._device(b'one')
    stream, page = QTextStream(first), self.page
    stream.setDevice(self._device(b'two'))
    self._remove(page)
    self.assertEqual(stream.readAll(), 'two')

  def test_paper(self) -> None:
    """A QPdfWriter and its painter, and what removes it."""
    writer = QPdfWriter(self._device())
    painter = QPainter(writer)
    painter.drawText(9, 9, 'a')
    self._refused(lambda: painter.drawText(9, 9, 'b'), writer.newPage)
    idle, gone = QPdfWriter(self._device()), []  # type: Any, List[int]
    idle.destroyed.connect(lambda *_: gone.append(1))
    self._refused(lambda: QPainter().begin(idle))
    self._remove(idle)
    self.assertEqual(gone, [1])

  def test_svg(self) -> None:
    """A QSvgGenerator writes all of it as the painter ends."""
    svg = self._part('QtSvg')
    generator = svg.QSvgGenerator()
    generator.setOutputDevice(self._device())
    painter = QPainter(generator)
    painter.drawRect(1, 1, 2, 2)
    self._refused(painter.end, lambda: painter.drawRect(1, 1, 2, 2))

  def test_movie(self) -> None:
    """A QMovie that runs lets go of it."""
    movie, label = QMovie(self._device(GIF)), QLabel()
    label.setMovie(movie)
    movie.start()
    self._look(label)
    self._remove(self.page)
    self.assertIsNone(movie.device())
    movie.jumpToNextFrame()
    movie.start()
    QThread.msleep(60)
    self._look(label)

  def test_media(self) -> None:
    """A QMediaPlayer and a QAudioDecoder read on a thread of Qt's."""
    media = self._part('QtMultimedia')
    player = media.QMediaPlayer()
    player.setSourceDevice(self._device(b'x' * 9000))
    self._flush()
    self._remove(self.page)
    self.assertIsNone(player.sourceDevice())
    player.play()
    self._flush()
    decoder = media.QAudioDecoder()
    decoder.setSourceDevice(self._device(b'x' * 9000))
    decoder.start()
    self._remove(self.page)
    self.assertIsNone(decoder.sourceDevice())
    decoder.start()
    self._flush()
    decoder.stop()

  def test_upload(self) -> None:
    """A part of an upload whose file is gone."""
    network = self._part('QtNetwork')
    whole = network.QHttpMultiPart(
        network.QHttpMultiPart.ContentType.MixedType)
    part = network.QHttpPart()
    part.setBodyDevice(self._device(b'abc'))
    other = network.QHttpPart(part)
    whole.append(part)
    self._remove(self.page)
    manager = network.QNetworkAccessManager()
    request = network.QNetworkRequest(QUrl('http://127.0.0.1:9/'))
    reply = manager.post(request, whole)
    QThread.msleep(30)
    self._flush()
    self.assertIsNotNone(reply)
    with self.assertRaises(RuntimeError):
      whole.append(other)

  def test_positions(self) -> None:
    """The two sources that read NMEA sentences."""
    where = self._part('QtPositioning')
    line = (b'$GPRMC,134524.0,A,2734.76859,S,15305.99361,E,0.3,357.2,040908'
            b',,,A*7B\n')
    for kind in (where.QNmeaPositionInfoSource,
                 where.QNmeaSatelliteInfoSource):
      with self.subTest(kind.__name__):
        source = kind(kind.UpdateMode.SimulationMode)
        source.setDevice(self._device(line * 50))
        source.startUpdates()
        self._flush()
        self._remove(self.page)
        self.assertIsNone(source.device())
        source.startUpdates()
        QThread.msleep(120)
        self._flush()


class TestWidgets(_Going):
  """What a widget or an item was handed."""

  def test_progress(self) -> None:
    """The three parts of a QProgressDialog, which removes them itself."""
    dialog = QProgressDialog('a', 'b', 0, 10)
    label, bar, button = QLabel('l'), QProgressBar(), QPushButton('c')
    dialog.setLabel(label)
    dialog.setBar(bar)
    dialog.setCancelButton(button)
    dialog.setRange(0, 10)
    dialog.setValue(4)
    self._remove(label, bar, button)
    dialog.setLabelText('more')
    self.assertEqual((dialog.value(), dialog.maximum()), (4, 10))
    dialog.setValue(5)
    self._look(dialog)
    self.assertEqual(dialog.value(), 5)
    dialog.close()

  def test_mapper(self) -> None:
    """The delegate of a QDataWidgetMapper."""
    mapper, delegate = QDataWidgetMapper(), QStyledItemDelegate()
    model, line = QStandardItemModel(2, 2), QLineEdit()
    mapper.setItemDelegate(delegate)
    mapper.setModel(model)
    mapper.addMapping(line, 0)
    mapper.toFirst()
    self._remove(delegate)
    self.assertIsNotNone(mapper.itemDelegate())
    line.setText('new')
    self.assertTrue(mapper.submit())
    self.assertEqual(model.index(0, 0).data(), 'new')

  def test_paint_device(self) -> None:
    """The widget a QTextDocument measures its fonts by."""
    page, widget = QTextDocument('abc'), QWidget()
    page.documentLayout().setPaintDevice(widget)
    self._remove(widget)
    self.assertIsNone(page.documentLayout().paintDevice())
    page.setPlainText('zz ' * 40)
    self.assertGreater(page.size().height(), 0)

  def test_svg_item(self) -> None:
    """The renderer several items share."""
    svg, widgets = self._part('QtSvg'), self._part('QtSvgWidgets')
    renderer = svg.QSvgRenderer(
        b'<svg xmlns="http://www.w3.org/2000/svg" width="9" height="9">'
        b'<rect id="a" width="5" height="5"/></svg>')
    item, scene = widgets.QGraphicsSvgItem(), QGraphicsScene()
    item.setSharedRenderer(renderer)
    scene.addItem(item)
    view = QGraphicsView(scene)
    self._look(view)
    self._remove(renderer)
    self.assertIsNot(item.renderer(), renderer)
    item.setElementId('a')
    self._look(view)

  def test_pdf(self) -> None:
    """The document four models and a renderer read."""
    pdf = self._part('QtPdf')
    page = pdf.QPdfDocument()
    readers = [pdf.QPdfLinkModel(), pdf.QPdfBookmarkModel(),
               pdf.QPdfSearchModel(), pdf.QPdfPageRenderer()]
    for each in readers:
      each.setDocument(page)
    self._remove(page)
    for each in readers:
      with self.subTest(type(each).__name__):
        self.assertIsNone(each.document())
    readers[2].setSearchString('x')
    readers[0].setPage(0)
    self.assertEqual(readers[1].rowCount(), 0)

  def test_quick(self) -> None:
    """The component of a QQuickView, and the document of a TextEdit."""
    quick, qml = self._part('QtQuick'), self._part('QtQml')
    quick.QQuickWindow.setGraphicsApi(
        quick.QSGRendererInterface.GraphicsApi.Software)
    view = quick.QQuickView()
    component = qml.QQmlComponent(view.engine())
    component.setData(b'import QtQuick\nTextEdit { text: "abc" }', QUrl())
    edit = component.create()
    view.setContent(QUrl(), component, edit)
    view.show()
    self._remove(component)
    self.assertEqual(view.errors(), [])
    self.assertEqual(view.status(), view.status())
    text, page = edit.property('textDocument').value(), QTextDocument('words')
    text.setTextDocument(page)
    self.assertEqual(edit.property('text'), 'words')
    self._remove(page)
    edit.setProperty('width', 60)
    view.grabWindow()
    self.assertEqual(edit.property('text'), '')
    edit.setProperty('text', 'more')
    self.assertEqual(text.textDocument().toPlainText(), 'more')

  def test_graphs(self) -> None:
    """The data and the formatter of the 3D graphs, which Qt removed a
    second time with the series."""
    for part in ('QtGraphs', 'QtDataVisualization'):
      if part not in Rituals.getInstalledParts():
        continue
      module = self._part(part)
      for name, proxy in (('QBar3DSeries', 'QBarDataProxy'),
                          ('QScatter3DSeries', 'QScatterDataProxy'),
                          ('QSurface3DSeries', 'QSurfaceDataProxy')):
        with self.subTest('%s.%s' % (part, name)):
          series = getattr(module, name)()
          self._remove(series.dataProxy())
          self.assertIsNotNone(series.dataProxy())
          held = getattr(module, proxy)()
          series.setDataProxy(held)
          self._remove(held)
          self.assertIsNot(series.dataProxy(), held)
          self._remove(series)
      axis = module.QValue3DAxis()
      self._remove(axis.formatter())
      self.assertIsNotNone(axis.formatter())
      self._remove(axis)
    if 'QtDataVisualization' in Rituals.getInstalledParts():
      scene = self._part('QtDataVisualization').Q3DScene()
      self._remove(scene.activeCamera(), scene.activeLight())
      self.assertIsNotNone(scene.activeCamera())
      self.assertIsNotNone(scene.activeLight())

  def test_area_monitor(self) -> None:
    """The source of a QGeoAreaMonitorSource, which removes it itself."""
    where = self._part('QtPositioning')
    monitor = where.QGeoAreaMonitorSource.createDefaultSource(None)
    if monitor is None:
      self.skipTest('no monitor is here')
    source = where.QNmeaPositionInfoSource(
        where.QNmeaPositionInfoSource.UpdateMode.SimulationMode)
    monitor.setPositionInfoSource(source)
    self._remove(source)
    self.assertIsNone(monitor.positionInfoSource())


  def test_source_of_a_proxy(self) -> None:
    """The views of a proxy are told as its source goes, by function and by
    name, and not of a source it had before."""
    for kind in (QSortFilterProxyModel, QIdentityProxyModel,
                 QTransposeProxyModel):
      for by_name in (False, True):
        with self.subTest('%s, %s' % (kind.__name__, by_name)):
          first = QStringListModel(['a', 'b'])
          source = QStringListModel(['a', 'b', 'c'])
          proxy, view = kind(), QTreeView()
          proxy.setSourceModel(first)
          if by_name:
            self.assertTrue(proxy.setProperty('sourceModel', source))
          else:
            proxy.setSourceModel(source)
          view.setModel(proxy)
          view.setCurrentIndex(proxy.index(0, 0))
          self._look(view)
          told = []  # type: List[int]
          proxy.modelReset.connect(lambda: told.append(1))
          self._remove(first)
          self.assertEqual(told, [])
          self._remove(source)
          self.assertGreaterEqual(len(told), 1)
          self.assertEqual(proxy.rowCount(), 0)
          self._look(view)

  def test_sounds(self) -> None:
    """What plays in a QAudioEngine goes before it."""
    audio = self._part('QtSpatialAudio')
    page = QObject()
    for way in ('itself', 'its parent'):
      with self.subTest(way):
        engine = audio.QAudioEngine()
        engine.setParent(page)
        played = [audio.QAudioListener(engine), audio.QAmbientSound(engine),
                  audio.QSpatialSound(engine), audio.QAudioRoom(engine)]
        self._remove(engine if way == 'itself' else page)
        for each in played:
          with self.assertRaises(RuntimeError):
            each.objectName()
    engine = audio.QAudioEngine()
    sound = audio.QAmbientSound(engine)
    self._remove(sound)
    self._remove(engine)


class TestStateMachine(_Going):
  """What a QStateMachine runs."""

  def setUp(self) -> None:
    """Two states, and a timer that leads from one to the other."""
    super().setUp()
    states = self._part('QtStateMachine')
    self.machine = states.QStateMachine()
    self.first = states.QState(self.machine)
    self.second = states.QState(self.machine)
    self.error = states.QState(self.machine)
    self.widget, self.timer = QWidget(), QTimer()
    self.timer.setSingleShot(True)
    self.second.assignProperty(
        self.widget, 'geometry', QRect(0, 0, 50, 50))
    self.leading = self.first.addTransition(
        self.timer.timeout, self.second)
    self.machine.setInitialState(self.first)
    self.first.setErrorState(self.error)

  def _go(self) -> None:
    """Has the timer run out, and the animations."""
    self.timer.start(0)
    for _ in range(5):
      self._flush()
      QThread.msleep(4)

  def _animation(self) -> QPropertyAnimation:
    """One of the widget, short."""
    held = QPropertyAnimation(self.widget, b'geometry')
    held.setDuration(8)
    return held

  def test_animations(self) -> None:
    """Of a transition, and one for all."""
    mine, common = self._animation(), self._animation()
    self.leading.addAnimation(mine)
    self.machine.addDefaultAnimation(common)
    self._remove(mine, common)
    self.assertEqual(len(self.leading.animations()), 0)
    self.assertEqual(len(self.machine.defaultAnimations()), 0)
    self.machine.start()
    self._flush()
    self._go()
    self.assertIn(self.second, self.machine.configuration())

  def test_while_it_runs(self) -> None:
    """The state it is in goes, with an animation under way."""
    mine = self._animation()
    mine.setDuration(20)
    self.leading.addAnimation(mine)
    self.machine.start()
    self._flush()
    self.timer.start(0)
    self._flush()
    self.assertIn(self.second, self.machine.configuration())
    self._remove(self.second)
    self.assertEqual(len(self.machine.configuration()), 0)
    QThread.msleep(30)
    self._flush()
    self.assertTrue(self.machine.isRunning())
    self.machine.stop()
    self._flush()

  def test_sender(self) -> None:
    """Whose signal a transition waits for."""
    self._remove(self.timer, self.widget)
    self.assertIsNone(self.leading.senderObject())
    self.machine.start()
    self._flush()
    self.assertTrue(self.machine.isRunning())

  def test_states(self) -> None:
    """The first one, and the one for errors."""
    self._remove(self.error)
    self.assertIsNone(self.first.errorState())
    self._remove(self.first)
    self.assertIsNone(self.machine.initialState())


class TestAnimationsOfQt3D(_Going):
  """What an animation of Qt3D moves, and between what."""

  def setUp(self) -> None:
    """The parts, and an entity in another."""
    super().setUp()
    self.core = self._part('Qt3DCore')
    self.render = self._part('Qt3DRender')
    self.moving = self._part('Qt3DAnimation')
    self.shapes = self._part('Qt3DExtras')
    self.root = self.core.QEntity()
    self.entity = self.core.QEntity(self.root)

  def _go(self, held: Any) -> None:
    """Sets some positions."""
    for at in (0.2, 0.9, 1.5, 0.4, 7.0, 0.1):
      held.setPosition(at)
      self._flush()

  def _keyframes(self) -> Any:
    """An animation by keyframes, what it moves, and these."""
    held = self.moving.QKeyframeAnimation(self.entity)
    held.setAnimationName('walk')
    target = self.core.QTransform(self.entity)
    held.setTarget(target)
    held.setFramePositions([0.0, 1.0, 2.0])
    frames = []
    for number in range(3):
      frame = self.core.QTransform(self.entity)
      frame.setTranslation(QVector3D(number, 0, 0))
      frames.append(frame)
      held.addKeyframe(frame)
    return held, target, frames

  def _morph(self, name: str) -> Any:
    """An animation between two morph targets, its mesh, and these."""
    held = getattr(self.moving, name)(self.entity)
    mesh = self.render.QGeometryRenderer(self.entity)
    mesh.setGeometry(self.shapes.QSphereGeometry(self.entity))
    held.setTarget(mesh)
    targets = []
    for number in range(2):
      ball = self.shapes.QSphereGeometry(self.entity)
      target = self.moving.QMorphTarget.fromGeometry(
          ball, ['vertexPosition'])
      target.setParent(self.entity)
      targets.append((target, ball))
      held.addMorphTarget(target)
    held.setTargetPositions([0.0, 1.0])
    if name == 'QMorphingAnimation':
      held.setWeights(0, [1.0, 0.0])
      held.setWeights(1, [0.0, 1.0])
    return held, mesh, targets

  def test_keyframes(self) -> None:
    """What it moves, one keyframe, and all with the entity."""
    held, target, frames = self._keyframes()
    self._go(held)
    self._remove(target)
    self.assertIsNone(held.target())
    self._go(held)
    held, target, frames = self._keyframes()
    self._go(held)
    self._remove(frames[1])
    self.assertEqual(len(held.keyframeList()), 2)
    self._go(held)
    held.setParent(self.root)
    self._remove(self.entity)
    self.assertEqual(len(held.keyframeList()), 0)
    self._go(held)

  def test_morphing(self) -> None:
    """The mesh, a morph target, one taken out first, and what it is of."""
    for name in ('QMorphingAnimation', 'QVertexBlendAnimation'):
      for way in ('mesh', 'first', 'taken', 'geometry', 'entity'):
        with self.subTest('%s, %s' % (name, way)):
          self.entity = self.core.QEntity(self.root)
          held, mesh, targets = self._morph(name)
          self._go(held)
          if way == 'mesh':
            self._remove(mesh)
            self.assertIsNone(held.target())
          elif way == 'first':
            self._remove(targets[0][0])
            self.assertEqual(len(held.morphTargetList()), 1)
          elif way == 'taken':
            held.removeMorphTarget(targets[1][0])
            self._remove(targets[1][0])
          elif way == 'geometry':
            self._remove(targets[0][1])
            self.assertEqual(len(targets[0][0].attributeList()), 0)
          else:
            held.setParent(self.root)
            self._remove(self.entity)
            self.assertEqual(len(held.morphTargetList()), 0)
          self._go(held)

  def test_group(self) -> None:
    """'removeAnimation' removes it, which Qt's own did not."""
    group = self.moving.QAnimationGroup()
    first, second = self._keyframes()[0], self._keyframes()[0]
    group.addAnimation(first)
    group.addAnimation(second)
    self._go(group)
    group.removeAnimation(first)
    self.assertEqual([*group.animationList()], [second])
    self._remove(first)
    self._go(group)
    self._remove(second)
    self.assertEqual(len(group.animationList()), 0)
    self._go(group)

  def test_controller(self) -> None:
    """Its groups, and those it makes for an entity."""
    control = self.moving.QAnimationController()
    group = self.moving.QAnimationGroup()
    held = self._keyframes()[0]
    group.addAnimation(held)
    control.addAnimationGroup(group)
    self._go(control)
    self._remove(group)
    self.assertEqual(len(control.animationGroupList()), 0)
    self._go(control)
    control.setEntity(self.entity)
    self.assertEqual(len(control.animationGroupList()), 1)
    self._go(control)
    self._remove(held)
    self._go(control)
    self._remove(self.entity)
    self.assertIsNone(control.entity())
    self._go(control)
