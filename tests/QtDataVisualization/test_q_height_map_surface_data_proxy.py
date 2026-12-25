"""
TestQHeightMapSurfaceDataProxy asks each function of
QHeightMapSurfaceDataProxy what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject
from cutienator.QtDataVisualization import QHeightMapSurfaceDataProxy
from cutienator.QtGui import QGuiApplication, QImage

from tests.charon_test import CharonTest


class TestQHeightMapSurfaceDataProxy(CharonTest):
  """The functions of QHeightMapSurfaceDataProxy."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHeightMapSurfaceDataProxy()
    self.other = QHeightMapSurfaceDataProxy()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHeightMapSurfaceDataProxy::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QHeightMapSurfaceDataProxy.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QHeightMapSurfaceDataProxy.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QHeightMapSurfaceDataProxy.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHeightMapSurfaceDataProxy.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHeightMapSurfaceDataProxy::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_height_map(self) -> None:
    """What 'heightMap' answers."""
    one, other = self.one, self.other
    #  QImage QHeightMapSurfaceDataProxy::heightMap() const
    self.assertAnswer(one.heightMap(), QImage())
    self.assertAnswer(other.heightMap(), QImage())

  def test_height_map_file(self) -> None:
    """What 'heightMapFile' answers."""
    one, other = self.one, self.other
    #  QString QHeightMapSurfaceDataProxy::heightMapFile() const
    self.assertAnswer(one.heightMapFile(), '')
    self.assertAnswer(other.heightMapFile(), '')

  def test_min_xvalue(self) -> None:
    """What 'minXValue' answers."""
    one, other = self.one, self.other
    #  float QHeightMapSurfaceDataProxy::minXValue() const
    self.assertAnswer(one.minXValue(), 0.0)
    self.assertAnswer(other.minXValue(), 0.0)

  def test_max_xvalue(self) -> None:
    """What 'maxXValue' answers."""
    one, other = self.one, self.other
    #  float QHeightMapSurfaceDataProxy::maxXValue() const
    self.assertAnswer(one.maxXValue(), 10.0)
    self.assertAnswer(other.maxXValue(), 10.0)

  def test_min_zvalue(self) -> None:
    """What 'minZValue' answers."""
    one, other = self.one, self.other
    #  float QHeightMapSurfaceDataProxy::minZValue() const
    self.assertAnswer(one.minZValue(), 0.0)
    self.assertAnswer(other.minZValue(), 0.0)

  def test_max_zvalue(self) -> None:
    """What 'maxZValue' answers."""
    one, other = self.one, self.other
    #  float QHeightMapSurfaceDataProxy::maxZValue() const
    self.assertAnswer(one.maxZValue(), 10.0)
    self.assertAnswer(other.maxZValue(), 10.0)

  def test_min_yvalue(self) -> None:
    """What 'minYValue' answers."""
    one, other = self.one, self.other
    #  float QHeightMapSurfaceDataProxy::minYValue() const
    self.assertAnswer(one.minYValue(), 0.0)
    self.assertAnswer(other.minYValue(), 0.0)

  def test_max_yvalue(self) -> None:
    """What 'maxYValue' answers."""
    one, other = self.one, self.other
    #  float QHeightMapSurfaceDataProxy::maxYValue() const
    self.assertAnswer(one.maxYValue(), 10.0)
    self.assertAnswer(other.maxYValue(), 10.0)

  def test_auto_scale_y(self) -> None:
    """What 'autoScaleY' answers."""
    one, other = self.one, self.other
    #  bool QHeightMapSurfaceDataProxy::autoScaleY() const
    self.assertAnswer(one.autoScaleY(), False)
    self.assertAnswer(other.autoScaleY(), False)

  def test_set_height_map(self) -> None:
    """What 'setHeightMap' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::setHeightMap(const QImage &image)
    one.setHeightMap(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        one.heightMap(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setHeightMap(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(
        other.heightMap(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_height_map_file(self) -> None:
    """What 'setHeightMapFile' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::setHeightMapFile(const QString
    #      &filename)
    one.setHeightMapFile('Hello World')
    self.assertAnswer(one.heightMapFile(), 'Hello World')
    other.setHeightMapFile('abcdefgh')
    self.assertAnswer(other.heightMapFile(), 'abcdefgh')

  def test_set_value_ranges(self) -> None:
    """What 'setValueRanges' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::setValueRanges(float minX, float
    #      maxX, float minZ, float maxZ)
    one.setValueRanges(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.minXValue(), 1.5)
    self.assertAnswer(one.maxXValue(), 2.5)
    self.assertAnswer(one.minZValue(), 3.0)
    self.assertAnswer(one.maxZValue(), 4.0)
    other.setValueRanges(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.minXValue(), 0.25)
    self.assertAnswer(other.maxXValue(), 3.0)
    self.assertAnswer(other.minZValue(), -2.5)
    self.assertAnswer(other.maxZValue(), 1.5)

  def test_set_min_xvalue(self) -> None:
    """What 'setMinXValue' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::setMinXValue(float min)
    one.setMinXValue(1.5)
    self.assertAnswer(one.minXValue(), 1.5)
    other.setMinXValue(0.25)
    self.assertAnswer(other.minXValue(), 0.25)

  def test_set_max_xvalue(self) -> None:
    """What 'setMaxXValue' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::setMaxXValue(float max)
    one.setMaxXValue(1.5)
    self.assertAnswer(one.maxXValue(), 1.5)
    other.setMaxXValue(0.25)
    self.assertAnswer(other.maxXValue(), 0.25)

  def test_set_min_zvalue(self) -> None:
    """What 'setMinZValue' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::setMinZValue(float min)
    one.setMinZValue(1.5)
    self.assertAnswer(one.minZValue(), 1.5)
    other.setMinZValue(0.25)
    self.assertAnswer(other.minZValue(), 0.25)

  def test_set_max_zvalue(self) -> None:
    """What 'setMaxZValue' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::setMaxZValue(float max)
    one.setMaxZValue(1.5)
    self.assertAnswer(one.maxZValue(), 1.5)
    other.setMaxZValue(0.25)
    self.assertAnswer(other.maxZValue(), 0.25)

  def test_set_min_yvalue(self) -> None:
    """What 'setMinYValue' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::setMinYValue(float min)
    one.setMinYValue(1.5)
    self.assertAnswer(one.minYValue(), 1.5)
    other.setMinYValue(0.25)
    self.assertAnswer(other.minYValue(), 0.25)

  def test_set_max_yvalue(self) -> None:
    """What 'setMaxYValue' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::setMaxYValue(float max)
    one.setMaxYValue(1.5)
    self.assertAnswer(one.maxYValue(), 1.5)
    other.setMaxYValue(0.25)
    self.assertAnswer(other.maxYValue(), 0.25)

  def test_set_auto_scale_y(self) -> None:
    """What 'setAutoScaleY' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::setAutoScaleY(bool enabled)
    one.setAutoScaleY(True)
    self.assertAnswer(one.autoScaleY(), True)
    other.setAutoScaleY(False)

  def test_made(self) -> None:
    """What a new QHeightMapSurfaceDataProxy answers."""
    #  QHeightMapSurfaceDataProxy::QHeightMapSurfaceDataProxy(QObject
    #      *parent)
    parent = QObject()
    made = QHeightMapSurfaceDataProxy(parent)
    parent2 = QObject()
    made = QHeightMapSurfaceDataProxy(parent2)
    made = QHeightMapSurfaceDataProxy()
    #  QHeightMapSurfaceDataProxy::QHeightMapSurfaceDataProxy(const QImage
    #      &image, QObject *parent)
    parent3 = QObject()
    made = QHeightMapSurfaceDataProxy(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        parent3)
    self.assertAnswer(
        made.heightMap(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    parent4 = QObject()
    made = QHeightMapSurfaceDataProxy(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),
        parent4)
    self.assertAnswer(
        made.heightMap(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    made = QHeightMapSurfaceDataProxy(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        made.heightMap(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    #  QHeightMapSurfaceDataProxy::QHeightMapSurfaceDataProxy(const QString
    #      &filename, QObject *parent)
    parent5 = QObject()
    made = QHeightMapSurfaceDataProxy('Hello World', parent5)
    self.assertAnswer(made.heightMapFile(), 'Hello World')
    parent6 = QObject()
    made = QHeightMapSurfaceDataProxy('abcdefgh', parent6)
    self.assertAnswer(made.heightMapFile(), 'abcdefgh')
    made = QHeightMapSurfaceDataProxy('Hello World')
    self.assertAnswer(made.heightMapFile(), 'Hello World')

  def test_height_map_changed(self) -> None:
    """What 'heightMapChanged' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::heightMapChanged(const QImage &image)
    self.assertEmits(
        one.heightMapChanged,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),))
    self.assertEmits(
        other.heightMapChanged,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),))

  def test_height_map_file_changed(self) -> None:
    """What 'heightMapFileChanged' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::heightMapFileChanged(const QString
    #      &filename)
    self.assertEmits(
        one.heightMapFileChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.heightMapFileChanged, ('abcdefgh',), ('abcdefgh',))

  def test_min_xvalue_changed(self) -> None:
    """What 'minXValueChanged' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::minXValueChanged(float value)
    self.assertEmits(one.minXValueChanged, (1.5,), (1.5,))
    self.assertEmits(other.minXValueChanged, (0.25,), (0.25,))

  def test_max_xvalue_changed(self) -> None:
    """What 'maxXValueChanged' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::maxXValueChanged(float value)
    self.assertEmits(one.maxXValueChanged, (1.5,), (1.5,))
    self.assertEmits(other.maxXValueChanged, (0.25,), (0.25,))

  def test_min_zvalue_changed(self) -> None:
    """What 'minZValueChanged' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::minZValueChanged(float value)
    self.assertEmits(one.minZValueChanged, (1.5,), (1.5,))
    self.assertEmits(other.minZValueChanged, (0.25,), (0.25,))

  def test_max_zvalue_changed(self) -> None:
    """What 'maxZValueChanged' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::maxZValueChanged(float value)
    self.assertEmits(one.maxZValueChanged, (1.5,), (1.5,))
    self.assertEmits(other.maxZValueChanged, (0.25,), (0.25,))

  def test_min_yvalue_changed(self) -> None:
    """What 'minYValueChanged' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::minYValueChanged(float value)
    self.assertEmits(one.minYValueChanged, (1.5,), (1.5,))
    self.assertEmits(other.minYValueChanged, (0.25,), (0.25,))

  def test_max_yvalue_changed(self) -> None:
    """What 'maxYValueChanged' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::maxYValueChanged(float value)
    self.assertEmits(one.maxYValueChanged, (1.5,), (1.5,))
    self.assertEmits(other.maxYValueChanged, (0.25,), (0.25,))

  def test_auto_scale_ychanged(self) -> None:
    """What 'autoScaleYChanged' answers."""
    one, other = self.one, self.other
    #  void QHeightMapSurfaceDataProxy::autoScaleYChanged(bool enabled)
    self.assertEmits(one.autoScaleYChanged, (True,), (True,))
    self.assertEmits(other.autoScaleYChanged, (False,), (False,))
