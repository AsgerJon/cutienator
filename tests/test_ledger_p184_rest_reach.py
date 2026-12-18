"""
TestLedgerP184RestReach tests the functions of the packages beside QtCore,
QtGui and QtWidgets that took a number Qt reads as a place or a count
without a look: a point, a bar, a row, a header or an attribute there is
none at is refused with IndexError, as is a place below 0 where Qt would
write or read before its list; a row of the largest int, which Qt counts
one more past in an int, with OverflowError; a data proxy of a graph of
three dimensions that is in no series, and a RenderState Python made, with
ValueError. And the base of every reader of a whole number of QtCore, which
Qt's reading of digits asks to be 0 or from 2 to 36. Cured by hand on
2026-12-18 (the ledger's P184).
What each test expects was first seen with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys

from worktoy.work_test import BaseTest

from cutienator.QtCore import QByteArray, QByteArrayView, QCoreApplication
from cutienator.QtCore import QLatin1String, QPointF, QString, QStringView
from cutienator.QtCore import QTextStream
from cutienator.QtGui import QVector3D
from cutienator.QtWidgets import QApplication

#  The largest int, where Qt's count of one more overflows.
F = 2 ** 31 - 1
#  More bytes than any system has, for MemoryError.
HUGE = 2 ** 47


class TestLedgerP184RestReach(BaseTest):
  """Tests of places, counts and bases Qt reads without a look."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _line(module: object) -> object:
    """A line of two points of a package of charts or graphs."""
    series = module.QLineSeries()
    series.append(0.0, 0.0)
    series.append(1.0, 1.0)
    return series

  @staticmethod
  def _database() -> object:
    """A database of SQLite in memory with a table 't' of two rows."""
    from cutienator.QtSql import QSqlDatabase, QSqlQuery
    name = 'p184-reach'
    if QSqlDatabase.contains(name):
      return QSqlDatabase.database(name)
    base = QSqlDatabase.addDatabase('QSQLITE', name)
    base.setDatabaseName(':memory:')
    base.open()
    query = QSqlQuery(base)
    query.exec('create table t (a integer primary key, b text)')
    query.exec("insert into t values (1, 'x')")
    query.exec("insert into t values (2, 'y')")
    return base

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CHARTS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_chart_points(self) -> None:
    """A point a series of a chart has not is refused, not read."""
    from cutienator.QtCharts import QChart
    from cutienator import QtCharts
    series = self._line(QtCharts)
    chart = QChart()
    chart.addSeries(series)
    for place in (2, -1, F):
      with self.assertRaises(IndexError):
        series.at(place)
      with self.assertRaises(IndexError):
        series.replace(place, QPointF(3, 3))
      with self.assertRaises(IndexError):
        series.replace(place, 3.0, 3.0)
      with self.assertRaises(IndexError):
        series.remove(place)
    with self.assertRaises(IndexError):
      series.removePoints(1, 2)
    series.removePoints(1, 0)
    series.replace(1, QPointF(2, 2))
    self.assertEqual(series.at(1), QPointF(2, 2))
    series.remove(0)
    self.assertEqual(series.count(), 1)

  def test_chart_bars(self) -> None:
    """A bar or a set put where there is no place is refused."""
    from cutienator.QtCharts import QBarSeries, QBarSet, QBoxSet
    from cutienator.QtCharts import QBarCategoryAxis, QBoxPlotSeries
    from cutienator.QtCharts import QCandlestickSeries, QCandlestickSet
    bars = QBarSet('a')
    bars.append(1.0)
    bars.append(2.0)
    series = QBarSeries()
    for place in (-1, 1, F):
      with self.assertRaises(IndexError):
        series.insert(place, QBarSet('b'))
      with self.assertRaises(IndexError):
        QBoxPlotSeries().insert(place, QBoxSet('c', None))
      with self.assertRaises(IndexError):
        QCandlestickSeries().insert(place, QCandlestickSet(1.0, None))
    self.assertTrue(series.insert(0, bars))
    for place in (-1, 3, F):
      with self.assertRaises(IndexError):
        bars.insert(place, 5.0)
    bars.insert(2, 3.0)
    self.assertEqual(bars.count(), 3)
    bars.remove(F, 1)
    self.assertEqual(bars.count(), 3)
    bars.remove(1, F)
    self.assertEqual(bars.count(), 1)
    box = QBoxSet(1.0, 2.0, 3.0, 4.0, 5.0, 'd', None)
    with self.assertRaises(IndexError):
      box.setValue(-1, 9.0)
    box.setValue(7, 9.0)
    box.setValue(4, 9.0)
    self.assertEqual(box.at(4), 9.0)
    axis = QBarCategoryAxis()
    axis.append('a')
    with self.assertRaises(IndexError):
      axis.at(1)
    with self.assertRaises(IndexError):
      axis.insert(-1, 'b')
    axis.insert(1, 'b')
    self.assertEqual(axis.at(1), 'b')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GRAPHS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_graph_lists(self) -> None:
    """A point, bar or category of a graph there is none at is refused."""
    from cutienator import QtGraphs
    from cutienator.QtGraphs import QBarCategoryAxis, QBarSet, QValue3DAxis
    series = self._line(QtGraphs)
    with self.assertRaises(IndexError):
      series.at(2)
    self.assertEqual(series.at(1), QPointF(1, 1))
    bars = QBarSet('a')
    bars.append(1.0)
    with self.assertRaises(IndexError):
      bars.insert(-1, 2.0)
    with self.assertRaises(IndexError):
      bars.insert(2, 2.0)
    bars.insert(1, 2.0)
    self.assertEqual(bars.count(), 2)
    axis = QBarCategoryAxis()
    axis.append('a')
    with self.assertRaises(IndexError):
      axis.at(-1)
    with self.assertRaises(IndexError):
      axis.insert(F, 'b')
    axis.insert(0, 'b')
    self.assertEqual(axis.at(0), 'b')
    value = QValue3DAxis()
    for name in ('labelPositionAt', 'gridPositionAt', 'subGridPositionAt'):
      with self.assertRaises(IndexError):
        getattr(value, name)(0)

  def test_proxies_without_series(self) -> None:
    """A data proxy in no series is refused where Qt reads the series."""
    from cutienator.QtGraphs import QBarDataItem, QBarDataProxy
    from cutienator.QtGraphs import QScatterDataItem, QScatterDataProxy
    from cutienator.QtGraphs import QSurfaceDataProxy
    from cutienator.QtCore import QList
    with self.assertRaises(ValueError):
      QBarDataProxy().addRow(QList[QBarDataItem]([QBarDataItem(1.0)]))
    with self.assertRaises(ValueError):
      QBarDataProxy().resetArray()
    with self.assertRaises(ValueError):
      QScatterDataProxy().addItem(QScatterDataItem(QVector3D(1, 2, 3)))
    with self.assertRaises(ValueError):
      QScatterDataProxy().itemAt(0)
    with self.assertRaises(ValueError):
      QSurfaceDataProxy().resetArray()
    self.assertEqual(QBarDataProxy().rowCount(), 0)

  def test_proxy_places(self) -> None:
    """A row, item or place a proxy in a series has not is refused."""
    from cutienator.QtCore import QList, QPoint
    from cutienator.QtGraphs import QBar3DSeries, QBarDataItem
    from cutienator.QtGraphs import QScatter3DSeries, QScatterDataItem
    from cutienator.QtGraphs import QSurface3DSeries, QSurfaceDataItem
    series = QBar3DSeries()
    proxy = series.dataProxy()
    row = QList[QBarDataItem]([QBarDataItem(1.0), QBarDataItem(2.0)])
    proxy.addRow(row)
    for place in (1, -1, F):
      with self.assertRaises(IndexError):
        proxy.rowAt(place)
      with self.assertRaises(IndexError):
        proxy.setRow(place, row)
      with self.assertRaises(IndexError):
        series.clearRow(place)
    with self.assertRaises(IndexError):
      proxy.itemAt(0, 2)
    with self.assertRaises(IndexError):
      proxy.itemAt(QPoint(0, 2))
    with self.assertRaises(IndexError):
      proxy.setItem(0, -1, QBarDataItem(3.0))
    with self.assertRaises(IndexError):
      proxy.insertRow(2, row)
    with self.assertRaises(IndexError):
      proxy.removeRows(-1, 1)
    proxy.removeRows(5, 1)
    proxy.insertRow(1, row)
    self.assertEqual(proxy.rowCount(), 2)
    self.assertEqual(proxy.itemAt(1, 1).value(), 2.0)
    scatter = QScatter3DSeries()
    points = scatter.dataProxy()
    points.addItem(QScatterDataItem(QVector3D(1, 2, 3)))
    for place in (1, -1, F):
      with self.assertRaises(IndexError):
        points.itemAt(place)
      with self.assertRaises(IndexError):
        points.setItem(place, QScatterDataItem(QVector3D(0, 0, 0)))
    with self.assertRaises(IndexError):
      points.scaleAt(-1)
    with self.assertRaises(IndexError):
      points.insertItem(2, QScatterDataItem(QVector3D(0, 0, 0)))
    with self.assertRaises(IndexError):
      points.removeItems(-1, 1)
    with self.assertRaises(ValueError):
      points.removeItems(0, -1)
    points.removeItems(0, F)
    self.assertEqual(points.itemCount(), 0)
    surface = QSurface3DSeries()
    grid = surface.dataProxy()
    line = QList[QSurfaceDataItem]([QSurfaceDataItem(QVector3D(0, 0, 0))])
    grid.addRow(line)
    with self.assertRaises(IndexError):
      grid.itemAt(0, 1)
    with self.assertRaises(IndexError):
      grid.setRow(1, line)
    with self.assertRaises(IndexError):
      grid.insertRow(-1, line)
    with self.assertRaises(IndexError):
      surface.clearRow(1)
    self.assertEqual(grid.rowCount(), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NETWORK, XML AND THE REST  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_http_headers(self) -> None:
    """A header there is none at is refused; room is looked for."""
    from cutienator.QtNetwork import QHttpHeaders
    headers = QHttpHeaders()
    headers.append('a', '1')
    headers.append('b', '2')
    for place in (2, -1, 2 ** 40):
      with self.assertRaises(IndexError):
        headers.valueAt(place)
      with self.assertRaises(IndexError):
        headers.nameAt(place)
      with self.assertRaises(IndexError):
        headers.intValueAt(place)
      with self.assertRaises(IndexError):
        headers.replace(place, 'c', '3')
      with self.assertRaises(IndexError):
        headers.removeAt(place)
    with self.assertRaises(IndexError):
      headers.insert(3, 'c', '3')
    with self.assertRaises(MemoryError):
      headers.reserve(HUGE)
    self.assertTrue(headers.insert(2, 'c', '3'))
    self.assertEqual(headers.nameAt(2), 'c')

  def test_ssl_socket_never_connected(self) -> None:
    """Data of a socket that never connected is not skipped."""
    from cutienator.QtNetwork import QSslSocket
    if not QSslSocket.supportsSsl():
      return
    with self.assertRaises(ValueError):
      QSslSocket().skipData(1)

  def test_xml(self) -> None:
    """Attributes and steps of XML there are none at are refused."""
    from cutienator.QtCore5Compat import QXmlAttributes
    from cutienator.QtXml import QDomDocument
    attributes = QXmlAttributes()
    attributes.append('a', '', 'a', '1')
    for name in ('localName', 'qName', 'uri', 'value'):
      for place in (1, -1, F):
        with self.assertRaises(IndexError):
          getattr(attributes, name)(place)
    self.assertEqual(attributes.value(0), '1')
    document = QDomDocument()
    text = document.createTextNode('abcd')
    with self.assertRaises(MemoryError):
      text.insertData(HUGE, 'x')
    text.insertData(2, 'x')
    self.assertEqual(text.data(), 'abxcd')
    element = document.createElement('e')
    element.appendChild(document.createElement('c'))
    element.appendChild(document.createElement('d'))
    nodes = element.childNodes()
    first = nodes.begin()
    with self.assertRaises(IndexError):
      first + 3
    with self.assertRaises(IndexError):
      first[F]
    self.assertTrue(first + 2 == nodes.end())

  def test_places_of_other_packages(self) -> None:
    """Records, holes, attributes and items there are none at are refused."""
    from cutienator.QtNfc import QNdefFilter
    from cutienator.QtPositioning import QGeoCoordinate, QGeoPolygon
    from cutienator.QtQuick3D import QQuick3DGeometry
    from cutienator.QtCore import QList
    with self.assertRaises(IndexError):
      QNdefFilter().recordAt(0)
    points = [QGeoCoordinate(0.0, 0.0), QGeoCoordinate(1.0, 1.0),
              QGeoCoordinate(0.0, 1.0)]
    polygon = QGeoPolygon(QList[QGeoCoordinate](points))
    for place in (0, -1):
      with self.assertRaises(IndexError):
        polygon.hole(place)
      with self.assertRaises(IndexError):
        polygon.holePath(place)
    with self.assertRaises(IndexError):
      polygon.length(-1, -1)
    self.assertGreater(polygon.length(0, -1), 0.0)
    geometry = QQuick3DGeometry()
    with self.assertRaises(IndexError):
      geometry.attribute(0)
    with self.assertRaises(IndexError):
      geometry.targetAttribute(0)
    for name in ('setVertexData', 'setIndexData', 'setTargetData'):
      with self.assertRaises(IndexError):
        getattr(geometry, name)(-1, QByteArray(b'ab'))
    geometry.setVertexData(QByteArray(b'abcd'))
    geometry.setVertexData(2, QByteArray(b'xy'))
    self.assertEqual(bytes(geometry.vertexData()), b'abxy')

  def test_render_state_made_by_python(self) -> None:
    """A RenderState Python made is refused where Qt reads a frame."""
    from cutienator.QtQuick import QSGMaterialShader
    made = QSGMaterialShader.RenderState()
    copied = QSGMaterialShader.RenderState(made)
    for state in (made, copied):
      with self.assertRaises(ValueError):
        state.opacity()
      with self.assertRaises(ValueError):
        state.combinedMatrix(0)
      with self.assertRaises(ValueError):
        state.uniformData()

  def test_line_edit_far_steps(self) -> None:
    """Far steps of a cursor land at the end of the text, and quickly."""
    from cutienator.QtWidgets import QLineEdit
    edit = QLineEdit('abc')
    edit.setCursorPosition(1)
    edit.cursorForward(False, F)
    self.assertEqual(edit.cursorPosition(), 3)
    edit.cursorBackward(True, F)
    self.assertEqual(edit.cursorPosition(), 0)
    self.assertEqual(edit.selectedText(), 'abc')
    edit.cursorForward(False, -F)
    self.assertEqual(edit.cursorPosition(), 0)
    edit.cursorForward(False, 2)
    self.assertEqual(edit.cursorPosition(), 2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SQL  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_sql_rows(self) -> None:
    """A row of the largest int is refused where Qt counts one more."""
    from cutienator.QtSql import QSqlQuery, QSqlQueryModel, QSqlTableModel
    base = self._database()
    query = QSqlQuery(base)
    query.exec('select a, b from t')
    with self.assertRaises(OverflowError):
      query.seek(F)
    self.assertTrue(query.seek(1))
    self.assertEqual(query.value(0), 2)
    model = QSqlQueryModel()
    model.setQuery('select a, b from t', base)
    with self.assertRaises(OverflowError):
      model.record(F)
    self.assertEqual(model.record(1).value(0), 2)
    table = QSqlTableModel(None, base)
    table.setTable('t')
    table.select()
    for name in ('record', 'primaryValues', 'deleteRowFromTable'):
      with self.assertRaises(OverflowError):
        getattr(table, name)(F)
    self.assertFalse(table.removeRows(F, 1))
    self.assertFalse(table.removeColumns(1, F))
    self.assertEqual(table.rowCount(), 2)

  def test_sql_places(self) -> None:
    """Bound values, fields and relations at no place are refused."""
    from cutienator.QtSql import QSqlField, QSqlQuery, QSqlQueryModel
    from cutienator.QtSql import QSqlRelation, QSqlRelationalTableModel
    base = self._database()
    query = QSqlQuery(base)
    query.prepare('select a from t where a = ?')
    with self.assertRaises(IndexError):
      query.bindValue(-1, 1)
    with self.assertRaises(OverflowError):
      query.bindValue(F, 1)
    with self.assertRaises(IndexError):
      query.boundValueName(-1)
    query.bindValue(0, 2)
    self.assertTrue(query.exec())
    record = base.record('t')
    for place in (-1, 3, F):
      with self.assertRaises(IndexError):
        record.insert(place, QSqlField('c'))
    record.insert(2, QSqlField('c'))
    self.assertEqual(record.count(), 3)
    model = QSqlQueryModel()
    model.setQuery('select a, b from t', base)
    with self.assertRaises(OverflowError):
      model.insertColumns(0, F)
    relational = QSqlRelationalTableModel(None, base)
    relational.setTable('t')
    with self.assertRaises(OverflowError):
      relational.setRelation(F, QSqlRelation('t', 'a', 'b'))
    self.assertFalse(relational.removeColumns(1, F))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  BASES OF NUMBERS # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_number_bases(self) -> None:
    """A base other than 0 or 2 to 36 is refused; the others read."""
    from cutienator.QtCore5Compat import QStringRef
    held = QString('11')
    texts = (held, QByteArray(b'11'), QByteArrayView(b'11'),
             QLatin1String('11'), QStringView('11'), QStringRef(held))
    for text in texts:
      for name in ('toInt', 'toUInt', 'toLongLong', 'toULongLong',
                   'toShort', 'toUShort', 'toLong', 'toULong'):
        for base in (-1, 1, 37, F):
          with self.assertRaises(ValueError):
            getattr(text, name)(base)
        self.assertEqual(getattr(text, name)(2), (3, True))
        self.assertEqual(getattr(text, name)(0), (11, True))
    stream = QTextStream(QByteArray())
    with self.assertRaises(ValueError):
      stream.setIntegerBase(1)
    stream.setIntegerBase(16)
    self.assertEqual(stream.integerBase(), 16)
