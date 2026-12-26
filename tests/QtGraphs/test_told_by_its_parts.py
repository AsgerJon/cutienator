"""
TestToldByItsParts has the parts of a theme and of a pie tell whom they
belong to that they have changed, and looks what that makes of it; and has a
series fill the item that stands for its data. By hand: Qt reads through the
one that tells, and Charon has none.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any
from unittest import SkipTest

from cutienator.cute import Slot
from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QMap, Qt, QUrl, QVariant
from cutienator.QtGui import QColor, QGradient, QLinearGradient
from cutienator.QtGui import QStandardItem, QStandardItemModel
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest
from tests.kept_test import KeptTest

for part in ('QtGraphs', 'QtQml', 'QtQuick'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.QtGraphs import QCustomSeries, QGraphsTheme, QPieModelMapper
from cutienator.QtGraphs import QPieSeries
from cutienator.QtQml import QQmlComponent, QQmlEngine

RED, GREEN, BLUE, GRAY = (
    QColor(255, 0, 0), QColor(0, 255, 0), QColor(0, 0, 255),
    QColor(128, 128, 128))


class Theme(QGraphsTheme):
  """A theme of a program that is told of its colors a second time."""

  @Slot()
  def takeColor(self) -> None:
    """Forgets the colors, and has Qt look who tells."""
    self.setSeriesColors([GRAY, GRAY])
    QGraphsTheme.handleBaseColorUpdate(self)
    self.found = [*self.seriesColors()]

  @Slot()
  def takeGradient(self) -> None:
    """The same with its gradients."""
    self.setSeriesGradients([passing(GRAY), passing(GRAY)])
    QGraphsTheme.handleBaseGradientUpdate(self)
    self.found = [colorOf(each) for each in self.seriesGradients()]


class Mapper(QPieModelMapper):
  """A mapper of a program that is told of its slices a second time."""

  @Slot()
  def takeLabel(self) -> None:
    """Has Qt write the name of who tells into the model once more."""
    self.empty()
    QPieModelMapper.onSliceLabelChanged(self)

  @Slot()
  def takeValue(self) -> None:
    """The same with how large it is."""
    self.empty()
    QPieModelMapper.onSliceValueChanged(self)

  def empty(self) -> None:
    """Writes other words into the model, without a word to anybody."""
    model = self.model()
    model.blockSignals(True)
    for row in range(model.rowCount()):
      for column in range(2):
        model.setData(model.index(row, column), QVariant('-'))
    model.blockSignals(False)


def passing(color: QColor) -> QLinearGradient:
  """Gives a gradient that is of one color all the way."""
  one = QLinearGradient()
  one.setStops([(0., color), (1., color)])
  return one


def colorOf(one: QGradient) -> str:
  """Gives the color a gradient begins with."""
  return [*one.stops()][0][1].name()


class TestToldByItsParts(KeptTest, CharonTest):
  """QGraphsTheme, QPieModelMapper and QCustomSeries."""

  @classmethod
  def setUpClass(cls) -> None:
    """Items need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def made(self, text: str, theme: Any = None) -> Any:
    """Gives what QML makes of a text, which knows the theme."""
    self.engine = QQmlEngine()
    self.engine.rootContext().setContextProperty('theme', theme)
    component = QQmlComponent(self.engine)
    component.setData(QByteArray((
        'import QtQuick\nimport QtGraphs\n' + text).encode()), QUrl())
    if component.isError() and 'not installed' in component.errorString():
      self.skipTest('QML does not find QtGraphs here')
    self.assertFalse(component.isError(), component.errorString())
    one = component.create()
    self.addCleanup(lambda: (one, component))
    return one

  def test_color(self) -> None:
    """The color that has changed goes to its place, and the others stay as
    they were set."""
    one = Theme()
    item = self.made("""Item {
          property Color first: Color { color: "red" }
          property Color second: Color { color: "lime" }
          Component.onCompleted: theme.baseColors = [first, second]
        }""", one)
    self.assertEqual([each.name() for each in one.seriesColors()],
                     [RED.name(), GREEN.name()])
    second = item.property('second').value()
    second.colorChanged.connect(one.takeColor)
    second.setProperty('color', BLUE)
    self.assertEqual(
        [each.name() for each in one.found], [GRAY.name(), BLUE.name()])

  def test_gradient(self) -> None:
    """The same with a gradient, whose stops have changed."""
    one = Theme()
    item = self.made("""Item {
          property Gradient first: Gradient {
            GradientStop { position: 0; color: "red" } }
          property Gradient second: Gradient {
            GradientStop { position: 0; color: "lime" } }
          property var stop: second.stops[0]
          Component.onCompleted: theme.baseGradients = [first, second]
        }""", one)
    self.assertEqual([colorOf(each) for each in one.seriesGradients()],
                     [RED.name(), GREEN.name()])
    second = item.property('second').value()
    second.updated.connect(one.takeGradient)
    item.property('stop').value().setProperty('color', BLUE)
    self.assertEqual(one.found, [GRAY.name(), BLUE.name()])

  def test_slices(self) -> None:
    """The name and the size of the slice that has changed go to its row of
    the model."""
    model, series, one = QStandardItemModel(), QPieSeries(), Mapper()
    for name, size in (('hay', 1.), ('needle', 2.)):
      value = QStandardItem()
      value.setData(QVariant(size), Qt.ItemDataRole.DisplayRole.value)
      model.appendRow([QStandardItem(name), value])
    one.setLabelsSection(0)
    one.setValuesSection(1)
    one.setSeries(series)
    one.setModel(model)
    first, second = [*series.slices()]
    self.assertEqual((second.label(), second.value()), ('needle', 2.))

    def rows() -> Any:
      """Gives what the model holds."""
      return [[model.data(model.index(row, column)).toString()
               for column in range(2)] for row in range(2)]

    second.labelChanged.connect(one.takeLabel)
    second.setLabel('pin')
    self.assertEqual(rows(), [['-', '-'], ['pin', '-']])
    first.valueChanged.connect(one.takeValue)
    first.setValue(5.)
    self.assertEqual(rows(), [['-', '5'], ['-', '-']])

  def test_nobody_tells(self) -> None:
    """Called by nobody they would read through nothing, and say so."""
    theme, mapper = Theme(), Mapper()
    for call in (theme.handleBaseColorUpdate, mapper.onSliceLabelChanged,
                 theme.handleBaseGradientUpdate,
                 mapper.onSliceValueChanged):
      with self.assertRaises(RuntimeError):
        call()

  def test_data_for_an_item(self) -> None:
    """The item that stands for some data is handed it, with its place."""
    one = QCustomSeries()
    self.takeForQts(one)
    for word in ('hay', 'needle'):
      one.append(QMap[str, QVariant]({'word': QVariant(word)}))
    item = self.made('Item { property var data }')
    for place, word in ((1, 'needle'), (0, 'hay')):
      one.updateDelegate(item, place)
      found = item.property('data').toMap()
      self.assertEqual(
          (found['word'].toString(), found['index'].toInt()[0]),
          (word, place))
    with self.assertRaises(IndexError):
      one.updateDelegate(item, 2)
