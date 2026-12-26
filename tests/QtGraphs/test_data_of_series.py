"""
TestDataOfSeries changes what the series of QtGraphs show: bars, points and
surfaces in three dimensions, bars and slices of a pie in two, and hears of
each change. By hand: Charon had no series behind its data, and without one
Qt ends the program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QList, QPoint, QStringList, Qt
from cutienator.QtGui import QColor, QGuiApplication, QImage
from cutienator.QtGui import QLinearGradient, QStandardItem
from cutienator.QtGui import QStandardItemModel, QVector3D

from tests.handed_on import HandedOn
from tests.heard_test import HeardTest


class TestDataOfSeries(HeardTest):
  """The data proxies, the formatters, the pie, the bars, the theme."""

  @classmethod
  def setUpClass(cls) -> None:
    """Colors and signals need an application."""
    super().setUpClass()
    if 'QtGraphs' not in Rituals.getInstalledParts():
      raise SkipTest('QtGraphs is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  @staticmethod
  def row(*values: float) -> Any:
    """Gives a row of bars."""
    from cutienator.QtGraphs import QBarDataItem
    return QList[QBarDataItem]([QBarDataItem(each) for each in values])

  @classmethod
  def rows(cls, *rows: tuple) -> Any:
    """Gives rows of bars."""
    from cutienator.QtGraphs import QBarDataItem
    return QList[QList[QBarDataItem]]([cls.row(*each) for each in rows])

  @staticmethod
  def values(proxy: Any) -> List[List[float]]:
    """Gives what the rows hold."""
    return [[each.value() for each in proxy.rowAt(at)]
            for at in range(proxy.rowCount())]

  def test_bars(self) -> None:
    """Rows come, go and change, with their names and without."""
    from cutienator.QtGraphs import QBar3DSeries, QBarDataItem
    series = QBar3DSeries()
    one, names = series.dataProxy(), QStringList
    heard = {name: self.listen(getattr(one, name)) for name in (
        'rowsAdded', 'rowsInserted', 'rowsChanged', 'itemChanged')}
    self.assertEqual(one.addRow(self.row(1., 2.), 'one'), 0)
    self.assertEqual(one.addRows(self.rows((3., 4.), (5., 6.))), 1)
    self.assertEqual(
        one.addRows(self.rows((7., 8.)), names(['four'])), 3)
    self.assertEqual(self.values(one), [[1., 2.], [3., 4.], [5., 6.],
                                        [7., 8.]])
    self.assertEqual([*series.rowLabels()], ['one', '', '', 'four'])
    self.assertEqual(heard['rowsAdded'][0], (0, 1))
    one.insertRow(1, self.row(9., 9.5), 'new')
    self.assertEqual([*series.rowLabels()], ['one', 'new', '', '', 'four'])
    one.insertRows(0, self.rows((10., 11.)))
    one.insertRows(1, self.rows((12., 13.), (14., 15.)), names(['a', 'b']))
    self.assertEqual(
        [each[0] for each in self.values(one)],
        [10., 12., 14., 1., 9., 3., 5., 7.])
    self.assertEqual([*series.rowLabels()],
                     ['', 'a', 'b', 'one', 'new', '', '', 'four'])
    self.assertEqual([each[0] for each in heard['rowsInserted']], [1, 0, 1])
    one.setRow(0, self.row(20., 21.))
    one.setRow(1, self.row(22., 23.), 'c')
    one.setRows(2, self.rows((24., 25.), (26., 27.)))
    one.setRows(4, self.rows((28., 29.)), names(['d']))
    self.assertEqual(self.values(one)[:6], [
        [20., 21.], [22., 23.], [24., 25.], [26., 27.], [28., 29.],
        [3., 4.]])
    #  Qt's words say that a name stays where a row comes without one, and
    #  its code takes it away.
    self.assertEqual([*series.rowLabels()][1:5], ['c', '', '', 'd'])
    self.assertEqual([each[0] for each in heard['rowsChanged']],
                     [0, 1, 2, 4])
    one.setItem(5, 1, QBarDataItem(30.))
    one.setItem(QPoint(6, 0), QBarDataItem(31.))
    self.assertEqual(self.values(one)[5:7], [[3., 30.], [31., 6.]])
    self.assertEqual(one.itemAt(QPoint(5, 1)).value(), 30.)
    self.assertEqual(one.itemAt(QPoint(6, 0)).value(), 31.)
    self.assertEqual(heard['itemChanged'], [(5, 1), (6, 0)])
    series.clearRow(5)
    self.assertEqual(self.values(one)[5], [])
    self.assertEqual(one.rowCount(), 8)

  def test_arrays_told(self) -> None:
    """A series tells of new data, and hands it over."""
    from cutienator.QtGraphs import QBar3DSeries, QScatter3DSeries
    from cutienator.QtGraphs import QScatterDataItem, QSurface3DSeries
    from cutienator.QtGraphs import QSurfaceDataItem
    series, told = QBar3DSeries(), []  # type: Any, List[Any]
    series.dataArrayChanged.connect(lambda rows: told.append(
        [[each.value() for each in row] for row in rows]))
    series.dataProxy().addRow(self.row(1., 2.))
    #  Of new rows of bars Qt itself tells the proxy alone.
    self.assertEqual(told, [])
    series.dataArrayChanged.emit(self.rows((3., 4.), (5.,)))
    self.assertEqual(told[-1], [[3., 4.], [5.]])
    series, told = QScatter3DSeries(), []
    series.dataArrayChanged.connect(
        lambda items: told.append([each.position() for each in items]))
    places = [QVector3D(1., 2., 3.), QVector3D(4., 5., 6.)]
    series.dataProxy().addItem(QScatterDataItem(places[0]))
    self.assertEqual(told[-1], places[:1])
    series.dataArrayChanged.emit(QList[QScatterDataItem](
        [QScatterDataItem(each) for each in places]))
    self.assertEqual(told[-1], places)
    series, told = QSurface3DSeries(), []
    series.dataArrayChanged.connect(lambda rows: told.append(
        [[each.position() for each in row] for row in rows]))
    row = QList[QSurfaceDataItem]([QSurfaceDataItem(each)
                                   for each in places])
    series.dataProxy().addRow(row)
    self.assertEqual(told[-1], [places])
    series.dataArrayChanged.emit(
        QList[QList[QSurfaceDataItem]]([row, row]))
    self.assertEqual(told[-1], [places, places])

  def test_points(self) -> None:
    """Points come, go and change, and how large each is."""
    from cutienator.QtGraphs import QScatter3DSeries, QScatterDataItem
    series = QScatter3DSeries()
    one = series.dataProxy()

    def point(x: float) -> Any:
      """Gives a point."""
      return QScatterDataItem(QVector3D(x, 0., 0.))

    def points(*places: float) -> Any:
      """Gives points."""
      return QList[QScatterDataItem]([point(each) for each in places])

    def places() -> List[float]:
      """Where they are."""
      return [one.itemAt(at).x() for at in range(one.itemCount())]

    heard = {name: self.listen(getattr(one, name)) for name in (
        'itemsAdded', 'itemsInserted', 'itemsChanged', 'arrayReset')}
    self.assertEqual(one.addItems(points(1., 2., 3.)), 0)
    self.assertEqual(one.addItems(points(4.)), 3)
    one.insertItem(1, point(5.))
    one.insertItems(0, points(6., 7.))
    self.assertEqual(places(), [6., 7., 1., 5., 2., 3., 4.])
    one.setItem(2, point(8.))
    one.setItems(3, points(9., 10.))
    self.assertEqual(places(), [6., 7., 8., 9., 10., 3., 4.])
    self.assertEqual(heard['itemsAdded'], [(0, 3), (3, 1)])
    self.assertEqual([each[0] for each in heard['itemsInserted']], [1, 0])
    self.assertEqual([each[0] for each in heard['itemsChanged']], [2, 3])
    self.assertEqual(one.scaleAt(1), QVector3D(1., 1., 1.))
    one.resetScaleArray(QList[QVector3D](
        [QVector3D(1., 2., 3.), QVector3D(4., 5., 6.)]))
    self.assertEqual(one.scaleAt(1), QVector3D(4., 5., 6.))
    #  Of a point with no size of its own Qt says that it is as it is.
    self.assertEqual(one.scaleAt(5), QVector3D(1., 1., 1.))
    one.resetArray()
    self.assertEqual(one.itemCount(), 0)
    self.assertEqual(heard['arrayReset'], [()])

  def test_surface(self) -> None:
    """One point of a surface is moved, a row is emptied, all goes."""
    from cutienator.QtGraphs import QSurface3DSeries, QSurfaceDataItem
    series = QSurface3DSeries()
    one, changed = series.dataProxy(), []  # type: Any, List[Any]
    for z in (0., 1.):
      one.addRow(QList[QSurfaceDataItem]([
          QSurfaceDataItem(QVector3D(x, 0., z)) for x in (0., 1.)]))
    changed = self.listen(one.itemChanged)
    one.setItem(1, 0, QSurfaceDataItem(QVector3D(0., 5., 1.)))
    one.setItem(QPoint(0, 1), QSurfaceDataItem(QVector3D(1., 6., 0.)))
    self.assertEqual(changed, [(1, 0), (0, 1)])
    self.assertEqual(one.itemAt(QPoint(1, 0)).position(),
                     QVector3D(0., 5., 1.))
    self.assertEqual(one.itemAt(QPoint(0, 1)).position(),
                     QVector3D(1., 6., 0.))
    self.assertEqual(one.itemAt(QPoint(0, 0)).position(), QVector3D())
    series.clearRow(1)
    self.assertEqual([len(row) for row in series.dataArray()], [2, 0])
    gone = self.listen(one.arrayReset)
    one.resetArray()
    self.assertEqual((one.rowCount(), len(series.dataArray())), (0, 0))
    self.assertEqual(gone, [()])

  def test_heights_of_a_picture(self) -> None:
    """A picture is read at once, where a program asks for it."""
    from cutienator.QtGraphs import QHeightMapSurfaceDataProxy
    from cutienator.QtGraphs import QSurface3DSeries
    image = QImage(3, 2, QImage.Format.Format_RGB32)
    image.fill(QColor(10, 10, 10))
    image.setPixelColor(0, 0, QColor(200, 200, 200))
    one = QHeightMapSurfaceDataProxy(image)
    series = QSurface3DSeries(one)
    told = self.listen(one.heightMapChanged)
    self.assertEqual(one.rowCount(), 0)
    one.handlePendingResolve()
    self.assertEqual((one.rowCount(), one.columnCount()), (2, 3))
    self.assertEqual(len(told), 1)
    self.assertEqual(told[0][0].size(), image.size())
    #  The last line of the picture is the first row.
    self.assertEqual([[each.y() for each in row]
                      for row in series.dataArray()],
                     [[10., 10., 10.], [200., 10., 10.]])

  def test_places_on_an_axis(self) -> None:
    """Where the lines and the words of an axis are."""
    from cutienator.QtGraphs import QValue3DAxis
    one = QValue3DAxis()
    one.setRange(0., 8.)
    one.setSegmentCount(4)
    one.setSubSegmentCount(2)
    one.recalculate()
    self.assertEqual([one.gridPositionAt(at) for at in range(5)],
                     [0., .25, .5, .75, 1.])
    self.assertEqual([one.labelPositionAt(at) for at in range(5)],
                     [0., .25, .5, .75, 1.])
    self.assertEqual([one.subGridPositionAt(at) for at in range(4)],
                     [.125, .375, .625, .875])

  def test_formatters(self) -> None:
    """A program's class of a formatter hands on what Qt asks of it, and
    reckons the same."""
    from cutienator.QtGraphs import QLogValue3DAxisFormatter, QValue3DAxis
    from cutienator.QtGraphs import QValue3DAxisFormatter
    for base in (QValue3DAxisFormatter, QLogValue3DAxisFormatter):
      with self.subTest(base=base.__name__):
        found = []  # type: List[Any]
        own = HandedOn.handingOn(base, 'recalculate', 'populateCopy')
        for make in (base, own):
          axis, one = QValue3DAxis(), make()
          axis.setFormatter(one)
          axis.setRange(1., 100.)
          axis.setSegmentCount(3)
          axis.recalculate()
          copy = base()
          one.populateCopy(copy)
          self.assertEqual([*copy.gridPositions()], [*one.gridPositions()])
          self.assertEqual([*copy.subGridPositions()],
                           [*one.subGridPositions()])
          self.assertEqual(copy.positionAt(10.), one.positionAt(10.))
          found.append(([*one.gridPositions()], one.positionAt(10.)))
          #  An axis that has a range takes no other formatter with it.
          self.assertIs(axis.formatter(), one)
        self.assertEqual(found[0], found[1])
        self.assertGreater(len(found[0][0]), 1)
        self.assertEqual({*own.taken}, {'recalculate', 'populateCopy'})
    self.assertEqual(found[0][0], [0., .5, 1.])

  def test_colors_told(self) -> None:
    """Gradients come as they were sent."""
    from cutienator.QtGraphs import QBar3DSeries, QGraphsTheme
    red, blue = QLinearGradient(0., 0., 1., 2.), QLinearGradient()
    #  A series adds the colors of both ends where they are missing.
    for at in (0., .5, 1.):
      red.setColorAt(at, QColor(255, 0, 0))
      blue.setColorAt(at, QColor(0, int(255 * at), 255))
    one, series = QGraphsTheme(), QBar3DSeries()
    for held, names in (
        (one, ('singleHighlightGradient', 'multiHighlightGradient')),
        (series, ('baseGradient', 'singleHighlightGradient',
                  'multiHighlightGradient'))):
      for name in names:
        self.assertKept(held, name, red, blue)
        self.assertHeard(held, name + 'Changed', red, blue)
    self.assertHeard(one, 'seriesGradientsChanged',
                     QList[QLinearGradient]([red, blue]))
    one.setSeriesGradients(QList[QLinearGradient]([blue, red]))
    self.assertEqual([*one.seriesGradients()], [blue, red])

  def test_bars_side_by_side(self) -> None:
    """Sets of bars come and go."""
    from cutienator.QtGraphs import QBarCategoryAxis, QBarSeries, QBarSet
    one, sets = QBarSeries(), [QBarSet(each) for each in 'abc']
    told = []  # type: List[Any]
    for name in ('barsetsAdded', 'barsetsReplaced', 'barsetsRemoved'):
      getattr(one, name).connect(lambda given, name=name: told.append(
          (name[7:], [each.label() for each in given])))
    self.assertTrue(one.append(QList[QBarSet](sets[:2])))
    self.assertTrue(one.append(sets[2]))
    self.assertTrue(one.take(sets[0]))
    self.assertTrue(one.remove(0))
    self.assertEqual(told, [
        ('Added', ['a', 'b']), ('Added', ['c']), ('Removed', ['a']),
        ('Removed', ['b'])])
    del told[:]
    for name in ('Added', 'Removed', 'Replaced'):
      getattr(one, 'barsets' + name).emit(
          QList[QBarSet]([sets[2], sets[0]]))
    self.assertEqual(told, [
        (name, ['c', 'a']) for name in ('Added', 'Removed', 'Replaced')])
    sets[2].append(QList[float]([1.5, 2.5]))
    self.assertEqual([sets[2][0], sets[2][1]], [1.5, 2.5])
    axis = QBarCategoryAxis()
    axis.append(QStringList(['a', 'b', 'c']))
    axis.remove('b')
    axis.remove('none')
    self.assertEqual([*axis.categories()], ['a', 'c'])

  def test_pie(self) -> None:
    """Slices, and slices of a slice, come, go and are exchanged."""
    from cutienator.QtGraphs import QPieSeries, QPieSlice
    for make, before, words in (
        (QPieSeries, '', ('added', 'removed', 'replaced')),
        (QPieSlice, 'sub',
         ('subSlicesAdded', 'subSlicesRemoved', 'subSlicesReplaced'))):
      with self.subTest(make=make.__name__):
        one, told = make(), []  # type: Any, List[Any]
        parts = [QPieSlice(each, 1. + at) for at, each in enumerate('abcd')]
        for word in words:
          getattr(one, word).connect(lambda given, word=word: told.append(
              (word, [each.label() for each in given])))
        self.assertTrue(one.append(QList[QPieSlice](parts[:2])))
        self.assertTrue(one.append(parts[2]))
        self.assertTrue(one.take(parts[0]))
        self.assertTrue(one.replace(0, parts[3]))
        self.assertEqual(told, [
            (words[0], ['a', 'b']), (words[0], ['c']), (words[1], ['a']),
            (words[1], ['b']), (words[2], ['d'])])
        del told[:]
        given = QList[QPieSlice]([parts[2], parts[0]])
        for word in words:
          getattr(one, word).emit(given)
        self.assertEqual(told, [(word, ['c', 'a']) for word in words])

  def test_pie_of_a_table(self) -> None:
    """A slice that changes changes the table it was read from."""
    from cutienator.QtGraphs import QPieModelMapper, QPieSeries
    table = QStandardItemModel(2, 2)
    for row, (word, value) in enumerate((('a', 1.), ('b', 2.))):
      table.setItem(row, 0, QStandardItem(word))
      item = QStandardItem()
      item.setData(value, Qt.ItemDataRole.DisplayRole)
      table.setItem(row, 1, item)
    one, pie = QPieModelMapper(), QPieSeries()
    one.setOrientation(Qt.Orientation.Vertical)
    one.setLabelsSection(0)
    one.setValuesSection(1)
    one.setModel(table)
    one.setSeries(pie)
    self.assertEqual([each.label() for each in pie.slices()], ['a', 'b'])
    pie.at(1).setLabel('new')
    pie.at(0).setValue(7.)
    self.assertEqual(table.item(1, 0).text(), 'new')
    self.assertEqual(table.index(0, 1).data().toDouble()[0], 7.)

  def test_zone(self) -> None:
    """A time zone by its name."""
    from cutienator.QtGraphs import QDateTimeAxis
    one = QDateTimeAxis()
    zone = one.timeZoneFromString('UTC')
    self.assertTrue(zone.isValid())
    self.assertEqual(bytes(zone.id()), b'UTC')
    self.assertFalse(one.timeZoneFromString('No/Where').isValid())

  def test_formatters_of_qt(self) -> None:
    """Those Qt made itself: the one an axis has at first, and one more of
    a kind."""
    from cutienator.QtGraphs import QLogValue3DAxisFormatter, QValue3DAxis
    for first in (QValue3DAxis().formatter(), QLogValue3DAxisFormatter()):
      with self.subTest(first=type(first).__name__):
        axis, one = QValue3DAxis(), first.createNewInstance()
        self.assertIs(type(one), type(first))
        axis.setRange(1., 100.)
        axis.setSegmentCount(2)
        axis.setFormatter(one)
        axis.recalculate()
        self.assertEqual([*one.gridPositions()], [0., .5, 1.])
        #  The logarithmic one goes by its base, from 1 to 100 in one step.
        if 'Log' in type(one).__name__:
          one.setBase(100.)
        axis.setSegmentCount(1)
        self.assertEqual([*one.gridPositions()], [0., .5, 1.])
        one.recalculate()
        wanted = [0., 1.]
        self.assertEqual([*one.gridPositions()], wanted)
        copy = first.createNewInstance()
        one.populateCopy(copy)
        self.assertEqual([*copy.gridPositions()], wanted)
        self.assertEqual(copy.positionAt(10.), one.positionAt(10.))

  def test_words_of_an_axis(self) -> None:
    """Only an axis of words takes words; any other leaves them."""
    from cutienator.QtGraphs import QAbstract3DAxis, QCategory3DAxis
    from cutienator.QtGraphs import QValue3DAxis
    words = QStringList(['a', 'b'])
    one, other = QCategory3DAxis(), QValue3DAxis()
    before = [*other.labels()]
    for axis in (one, other):
      QAbstract3DAxis.setLabels(axis, words)
    self.assertEqual([*other.labels()], before)
    one.setLabels(words)
    self.assertEqual([*one.labels()], ['a', 'b'])
