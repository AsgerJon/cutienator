"""
Ledger P247: plain arguments that ended the program, those of the functions
that belong to no class, of the parts of a picture, and of the packages
walked for the first time.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import tempfile
from typing import Any
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QCoreApplication, QEvent  # NOQA
from cutienator.QtCore import QFileDevice, QItemSelectionModel  # NOQA
from cutienator.QtCore import QMargins  # NOQA
from cutienator.QtCore import QObject, QPoint, QPointF, QRect  # NOQA
from cutienator.QtCore import QModelIndex, QRangeModel, QRectF, Qt  # NOQA
from cutienator.QtCore import QSortFilterProxyModel, QStringListModel  # NOQA
from cutienator.QtGui import QColor, QImage, QPainter, QPalette  # NOQA
from cutienator.QtGui import QPdfWriter, QPixmap, QTextDocument  # NOQA
from cutienator.QtGui import QIcon, QStandardItemModel  # NOQA
from cutienator.QtGui import QTextCursor, QTextFrame  # NOQA
from cutienator.QtGui import QTextFrameFormat, QTextTable  # NOQA
from cutienator.QtGui import QTextBlock, QTextListFormat  # NOQA
from cutienator.QtGui import QTextTableFormat  # NOQA
from cutienator.QtWidgets import QApplication, QComboBox  # NOQA
from cutienator.QtWidgets import QLabel, QListView  # NOQA
from cutienator.QtWidgets import QStyle, QStyledItemDelegate  # NOQA
from cutienator.QtWidgets import QStyleOptionButton, QStylePainter  # NOQA
from cutienator.QtWidgets import QStyleOptionViewItem, QTableView  # NOQA
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem  # NOQA
from cutienator.QtWidgets import qDrawBorderPixmap, qDrawPlainRect  # NOQA
from cutienator.QtWidgets import qDrawShadeLine, qDrawWinPanel  # NOQA
from cutienator.occult import Rituals  # NOQA


class TestPlainInPackages(TestCase):
  """What each says now, or does."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def _part(self, name: str) -> Any:
    """A part of Qt; the test is over where it is not here."""
    if name not in Rituals.getInstalledParts():
      self.skipTest('%s is not here' % name)
    return __import__('cutienator.%s' % name, fromlist=['x'])

  @staticmethod
  def _canvas() -> QImage:
    """An empty picture to paint on."""
    image = QImage(60, 60, QImage.Format.Format_ARGB32)
    image.fill(0)
    return image

  @staticmethod
  def _stamp() -> QPixmap:
    """A red picture, 8 by 8."""
    stamp = QPixmap(8, 8)
    stamp.fill(QColor('red'))
    return stamp

  def test_a_painter_that_paints_nothing(self) -> None:
    """It is refused: Qt reads what it paints on."""
    painter, palette, place = QPainter(), QPalette(), QRect(0, 0, 9, 9)
    for call in (
        lambda: qDrawShadeLine(painter, 0, 0, 9, 9, palette),
        lambda: qDrawWinPanel(painter, place, palette),
        lambda: qDrawPlainRect(painter, place, QColor('red')),
        lambda: qDrawBorderPixmap(
            painter, place, QMargins(2, 2, 2, 2), self._stamp())):
      self.assertRaises(RuntimeError, call)
    image = self._canvas()
    painter = QPainter(image)
    qDrawPlainRect(painter, place, QColor('red'))
    painter.end()
    self.assertEqual(image.pixelColor(0, 0).red(), 255)

  def test_parts_of_a_picture(self) -> None:
    """A part that is not in the picture is refused, and no memory read."""
    image, stamp = self._canvas(), self._stamp()
    painter, target = QPainter(image), QRect(0, 0, 50, 50)
    thin, wide = QMargins(2, 2, 2, 2), QMargins(10, 10, 10, 10)
    make = QPainter.PixmapFragment.create
    middle = QPointF(25, 25)
    for source in (QRectF(-300, -300, 8, 8), QRectF(1, 1, 8, 8)):
      with self.assertRaises(ValueError):
        painter.drawPixmapFragments([make(middle, source, 2, 2)], stamp)
    with self.assertRaises(ValueError):
      qDrawBorderPixmap(painter, target, wide, stamp)
    for part in (QRect(-20, -20, 8, 8), QRect(1, 2, 30, 40)):
      with self.assertRaises(ValueError):
        qDrawBorderPixmap(painter, target, thin, stamp, part, thin)
    self.assertEqual(image.pixelColor(25, 25).red(), 0)
    painter.drawPixmapFragments(
        [make(middle, QRectF(0, 0, 8, 8), 2, 2)], stamp)
    self.assertEqual(image.pixelColor(25, 25).red(), 255)
    qDrawBorderPixmap(painter, target, thin, stamp)
    qDrawBorderPixmap(
        painter, target, thin, stamp, QRect(1, 1, 6, 6), thin)
    painter.end()
    self.assertEqual(image.pixelColor(1, 1).red(), 255)

  def test_parts_that_do_fit(self) -> None:
    """The last of equal parts ends past the edge by rounding alone, and the
    sides of a frame may be wider together than its picture."""
    image = self._canvas()
    painter, pixmap = QPainter(image), QPixmap(100, 20)
    pixmap.fill(Qt.GlobalColor.red)
    for count in (6, 7, 11, 24):
      width = pixmap.width() / count
      painter.drawPixmapFragments([QPainter.PixmapFragment.create(
          QPointF(9.0, 9.0), QRectF(place * width, 0.0, width, 20.0))
          for place in range(count)], pixmap)
    small = QPixmap(15, 15)
    small.fill(Qt.GlobalColor.blue)
    qDrawBorderPixmap(
        painter, QRect(0, 0, 50, 50), QMargins(10, 10, 10, 10), small)
    with self.assertRaises(ValueError):
      qDrawBorderPixmap(
          painter, QRect(0, 0, 50, 50), QMargins(16, 10, 10, 10), small)
    painter.end()
    self.assertEqual(image.pixelColor(2, 2), QColor(Qt.GlobalColor.blue))

  def test_a_polar_chart_with_no_series(self) -> None:
    """The axis around it has no range yet, and no labels to read."""
    part = self._part('QtCharts')
    around = part.QPolarChart.PolarOrientation.PolarOrientationAngular
    out = part.QPolarChart.PolarOrientation.PolarOrientationRadial
    for kind in (part.QValueAxis, part.QDateTimeAxis, part.QLogValueAxis):
      with self.subTest(kind=kind.__name__):
        chart, axis = part.QPolarChart(), kind()
        chart.addAxis(axis, around)
        chart.addAxis(kind(), out)
        view = part.QChartView(chart)
        view.resize(300, 300)
        view.show()
        self.app.processEvents()
        view.grab()
        if kind is part.QValueAxis:
          axis.setRange(0, 360)
          self.assertTrue(axis.labelsVisible())
          view.grab()
          axis.setRange(5, 5)
          view.grab()
          axis.setLabelsVisible(False)
    chart, series = part.QPolarChart(), part.QLineSeries()
    series.append(1.0, 1.0)
    chart.addSeries(series)
    chart.createDefaultAxes()
    view = part.QChartView(chart)
    view.show()
    self.app.processEvents()
    view.grab()
    plain, axis = part.QChart(), part.QBarCategoryAxis()
    with self.assertRaises(ValueError):
      plain.addAxis(axis, Qt.AlignmentFlag.AlignCenter)
    plain.addAxis(axis, Qt.AlignmentFlag.AlignBottom)
    self.assertEqual(len(plain.axes()), 1)

  def test_a_pdf_view_that_is_emptied(self) -> None:
    """A document is shown, then none, then it is shown again."""
    part, widgets = self._part('QtPdf'), self._part('QtPdfWidgets')
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'x.pdf')
      writer = QPdfWriter(path)
      painter = QPainter(writer)
      painter.drawText(200, 200, 'text')
      painter.end()
      del painter, writer
      document, view = part.QPdfDocument(), widgets.QPdfView()
      document.load(path)
      heard = []
      view.documentChanged.connect(heard.append)
      view.setPageMode(widgets.QPdfView.PageMode.MultiPage)
      view.show()
      for _ in range(2):
        view.setDocument(document)
        self.app.processEvents()
        view.grab()
        self.assertGreater(view.verticalScrollBar().maximum(), 0)
        view.setDocument(None)
        self.assertIsNone(view.document())
        self.app.processEvents()
        view.grab()
        self.assertEqual(view.verticalScrollBar().maximum(), 0)
      self.assertEqual(heard, [document, None, document, None])
      view.setDocument(document)
      document.deleteLater()
      QCoreApplication.sendPostedEvents(
          None, QEvent.Type.DeferredDelete.value)
      self.assertIsNone(view.document())
      view.grab()
      another = part.QPdfDocument()
      another.load(path)
      view.setDocument(another)
      self.assertIs(view.document(), another)
      view.grab()
      another.close()

  def test_small_ones(self) -> None:
    """An attribute of no element, and a server that does not listen."""
    part = self._part('QtXml')
    document = part.QDomDocument()
    loose = document.createAttribute('a')
    self.assertTrue(loose.ownerElement().isNull())
    self.assertTrue(part.QDomAttr().ownerElement().isNull())
    element = document.createElement('b')
    element.setAttributeNode(loose)
    self.assertEqual(loose.ownerElement().tagName(), 'b')
    part = self._part('QtWebSockets')
    server = part.QWebSocketServer(
        'x', part.QWebSocketServer.SslMode.NonSecureMode)
    self.assertRaises(RuntimeError, server.pauseAccepting)
    self.assertRaises(RuntimeError, server.resumeAccepting)

  def test_dbus(self) -> None:
    """A name that cannot be is said to be wrong, and nothing is asked."""
    part = self._part('QtDBus')
    kinds = part.QDBusError.ErrorType
    for names, wrong in (
        (('a', '/x'), kinds.InvalidService),
        (('a.b', 'x'), kinds.InvalidObjectPath),
        (('a.b', '/x', 'bad'), kinds.InvalidInterface)):
      with self.subTest(names=names):
        interface = part.QDBusInterface(*names)
        self.assertFalse(interface.isValid())
        self.assertEqual(interface.lastError().type(), wrong)
    nowhere = part.QDBusAbstractInterface(
        '', '/x', 'a.b', part.QDBusConnection('no such bus'), None)
    said = nowhere.callWithArgumentList(part.QDBus.CallMode.Block, 'a', [])
    self.assertEqual(said.type(), part.QDBusMessage.MessageType.ErrorMessage)
    self.assertTrue(nowhere.asyncCallWithArgumentList('a', []).isError())
    with self.assertRaises(TypeError):
      part.QDBusAbstractAdaptor(None)
    self.assertIsNotNone(part.QDBusAbstractAdaptor(QObject()))
    with self.assertRaises(RuntimeError):
      part.QDBusPendingReplyBase().setMetaTypes(0, None)

  def test_nfc(self) -> None:
    """A record that holds nothing is one of no type."""
    part = self._part('QtNfc')
    kinds = part.QNdefRecord.TypeNameFormat
    for record in (part.QNdefRecord(), part.QNdefRecord(kinds.NfcRtd, b'T')):
      text = part.QNdefNfcTextRecord(record)
      self.assertEqual(text.typeNameFormat(), kinds.NfcRtd)
      copy = part.QNdefRecord(record, kinds.Mime)
      self.assertEqual(copy.typeNameFormat(), kinds.Mime)
    record = part.QNdefRecord(kinds.NfcRtd, b'T')
    part.QNdefNfcUriRecord(record)
    self.assertEqual(record.typeNameFormat(), kinds.NfcRtd)

  def test_wayland(self) -> None:
    """None where a compositor is read, and a surface that has none."""
    part = self._part('QtWaylandCompositor')
    for call in (
        lambda: part.QWaylandSeat(None), lambda: part.QWaylandKeyboard(None),
        lambda: part.QWaylandOutput(None, None),
        lambda: part.QWaylandSurface(None, None, 0, 0),
        lambda: part.QWaylandObject.addExtension(None)):
      with self.assertRaises(TypeError):
        call()
    item = part.QWaylandQuickItem()
    with self.assertRaises(RuntimeError):
      item.setSurface(part.QWaylandSurface())
    item.setSurface(None)
    buffer = part.QWaylandBufferRef()
    self.assertEqual(buffer.lockNativeBuffer(), 0)
    buffer.unlockNativeBuffer(5)
    with self.assertRaises(ValueError):
      part.QWaylandKeymap.countFunction(0)

  def test_web(self) -> None:
    """A view with no plugin, and a request of no page."""
    part = self._part('QtWebView')
    folders = [os.path.join(str(path), 'webview')
               for path in QApplication.libraryPaths()]
    if not any(map(os.path.isdir, folders)):
      with self.assertRaises(RuntimeError):
        part.QWebView()
    engine = self._part('QtWebEngineCore')
    request = engine.QWebEngineDesktopMediaRequest()
    index = QStandardItemModel(2, 2).index(0, 0)
    for call in (request.screensModel, request.cancel,
                 lambda: request.selectScreen(QModelIndex()),
                 lambda: request.selectWindow(index)):
      with self.assertRaises(RuntimeError):
        call()

  def test_xml(self) -> None:
    """There is nothing to parse in None."""
    part = self._part('QtCore5Compat')
    with self.assertRaises(TypeError):
      part.QXmlInputSource(None)
    reader, source = part.QXmlSimpleReader(), part.QXmlInputSource()
    with self.assertRaises(TypeError):
      reader.parse(None)
    source.setData('<a/>')
    self.assertTrue(reader.parse(source))

  def test_a_painter_with_no_room(self) -> None:
    """On a picture of no size nothing is drawn, as in Qt, by a delegate
    too that draws each cell into a picture of its own first."""
    palette, place = QPalette(), QRect(0, 0, 9, 9)
    for picture in (QPixmap(0, 0), QPixmap(30, 0), QImage()):
      painter = QPainter(picture)
      self.assertFalse(painter.isActive())
      qDrawPlainRect(painter, place, QColor('red'))
      qDrawShadeLine(painter, 0, 0, 9, 9, palette)
      QTextDocument('words').drawContents(painter)
      painter.end()
      #  It has ended: that is a mistake of the program.
      with self.assertRaises(RuntimeError):
        qDrawPlainRect(painter, place, QColor('red'))
      self.assertFalse(painter.begin(picture))
      qDrawPlainRect(painter, place, QColor('red'))
      image = self._canvas()
      self.assertTrue(painter.begin(image))
      qDrawPlainRect(painter, place, QColor('red'))
      painter.end()
      self.assertEqual(image.pixelColor(0, 0), QColor('red'))
    with QPainter(QPixmap()) as painter:
      qDrawPlainRect(painter, place, QColor('red'))
    label = QLabel('x')
    with self.assertRaises(RuntimeError):
      #  Nor may a widget be painted on outside of its 'paintEvent'.
      qDrawPlainRect(QPainter(label), place, QColor('red'))
    paints = []

    class Faded(QStyledItemDelegate):
      """Draws a cell into a picture first."""

      def paint(self, painter: Any, option: Any, index: Any) -> None:
        """Draws a cell."""
        buffer = QPixmap(option.rect.size())
        buffer.fill(QColor(0, 0, 0, 0))
        inner = QPainter(buffer)
        own = QStyleOptionViewItem(option)
        own.rect = QRect(QPoint(0, 0), option.rect.size())
        super().paint(inner, own, index)
        inner.end()
        painter.drawPixmap(option.rect.topLeft(), buffer)
        paints.append(option.rect.height())

    table = QTableView()
    model = QStandardItemModel(3, 2)
    table.setModel(model)
    table.setItemDelegate(Faded(table))
    table.verticalHeader().setMinimumSectionSize(0)
    table.setRowHeight(1, 1)
    table.resize(300, 200)
    table.show()
    table.grab()
    self.assertIn(0, paints)
    style = QStylePainter(QPixmap(), label)
    style.drawControl(QStyle.ControlElement.CE_PushButton,
                      QStyleOptionButton())
    self.assertFalse(style.begin(QImage(), label))
    style.drawItemText(place, 0, palette, True, 'x')

  def test_labels_of_a_polar_chart(self) -> None:
    """They are as the program wants them, before the range and after."""
    part = self._part('QtCharts')
    around = part.QPolarChart.PolarOrientation.PolarOrientationAngular
    for wish in (None, False, True):
      chart, axis = part.QPolarChart(), part.QValueAxis()
      chart.addAxis(axis, around)
      self.assertTrue(axis.labelsVisible())
      view = part.QChartView(chart)
      view.resize(300, 300)
      view.grab()
      if wish is not None:
        axis.setLabelsVisible(wish)
      view.grab()
      wanted = wish is not False
      self.assertIs(axis.labelsVisible(), wanted)
      axis.setRange(0, 360)
      self.assertIs(axis.labelsVisible(), wanted)
      view.grab()
      axis.setLabelsVisible(not wanted)
      self.assertIs(axis.labelsVisible(), not wanted)

  def test_a_box_of_no_rows(self) -> None:
    """A box looks for a text from the first row of its model."""
    box = QComboBox()
    box.setModel(QRangeModel([]))
    self.assertEqual(box.findText('a'), -1)
    box.setModel(QRangeModel(['a', 'b']))
    self.assertEqual(box.findText('b'), 1)

  def test_a_table_in_no_document(self) -> None:
    """One a program makes itself is not in the document it names."""
    page = QTextDocument('words')
    table, frame = QTextTable(page), QTextFrame(page)
    for call in (lambda: table.appendRows(1), lambda: table.resize(2, 2),
                 lambda: table.insertColumns(0, 1),
                 lambda: table.setFormat(QTextTableFormat()),
                 lambda: frame.setFrameFormat(QTextFrameFormat())):
      self.assertRaises(RuntimeError, call)
    self.assertEqual(table.rows(), 0)
    held = QTextCursor(page).insertTable(2, 2)
    held.appendRows(1)
    held.insertColumns(0, 1)
    held.mergeCells(0, 0, 1, 2)
    held.setFormat(QTextTableFormat())
    self.assertEqual((held.rows(), held.columns()), (3, 3))
    page.rootFrame().setFrameFormat(QTextFrameFormat())
    page, other = QTextDocument('one\ntwo'), QTextDocument('others')
    items = QTextCursor(page).createList(QTextListFormat.Style.ListDisc)
    for block in (QTextBlock(), other.firstBlock()):
      self.assertRaises(ValueError, items.add, block)
      self.assertRaises(ValueError, items.remove, block)
    items.add(page.lastBlock())
    self.assertEqual(items.count(), 2)
    items.remove(page.lastBlock())
    self.assertEqual(items.count(), 1)
    self.assertRaises(TypeError, QIcon, None)

  def test_a_file_of_no_name(self) -> None:
    """A QFileDevice alone is no file: nothing is read or written there."""
    image, device = self._canvas(), QFileDevice()
    self.assertFalse(QImage().load(device, None))
    self.assertFalse(image.save(device, 'PNG'))
    self.assertFalse(self._stamp().save(device, 'PNG'))
    self.assertFalse(device.isOpen())

  def test_the_model_of_a_tree_widget(self) -> None:
    """Qt made it, and it reads what is inside of an index."""
    tree, other = QTreeWidget(), QStandardItemModel(5, 2)
    tree.setColumnCount(2)
    QTreeWidgetItem(tree, ['a', 'b'])
    model, far = tree.model(), other.index(3, 1)
    for call in (model.data, model.itemData, model.flags, model.rowCount,
                 model.hasChildren, model.parent,
                 lambda index: model.index(0, 0, index),
                 lambda index: model.sibling(0, 0, index),
                 lambda index: model.mimeData([index]),
                 lambda index: model.removeRows(0, 1, index)):
      self.assertRaises(ValueError, call, far)
    chosen = tree.selectionModel()
    flag = QItemSelectionModel.SelectionFlag.Select
    self.assertRaises(ValueError, chosen.select, far, flag)
    self.assertRaises(ValueError, chosen.setCurrentIndex, far, flag)
    near = model.index(0, 1)
    chosen.setCurrentIndex(near, flag)
    self.assertEqual(model.data(near).value(), 'b')
    self.assertEqual(tree.currentItem().text(1), 'b')
    self.assertEqual(model.rowCount(QModelIndex()), 1)

  def test_the_place_of_another_model(self) -> None:
    """A model that finds out itself says that nothing is there."""
    source, view = QStringListModel(['a', 'b']), QListView()
    proxy = QSortFilterProxyModel()
    proxy.setSourceModel(source)
    view.setModel(proxy)
    view.setCurrentIndex(proxy.index(1, 0))
    for model in (source, QStandardItemModel(2, 2)):
      view.setCurrentIndex(model.index(0, 0))
      self.assertEqual(view.currentIndex().row(), 1)

    class Own(QStringListModel):
      """Says of any place that it can be chosen."""

      def flags(self, index: QModelIndex) -> Any:
        """All can be chosen."""
        flag = Qt.ItemFlag
        return flag.ItemIsEnabled | flag.ItemIsSelectable

    view.setModel(Own(['c']))
    with self.assertRaises(ValueError):
      view.setCurrentIndex(source.index(0, 0))
