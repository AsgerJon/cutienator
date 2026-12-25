"""
TestQSpline3DSeries asks each function of QSpline3DSeries what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGraphs import QScatterDataProxy, QSpline3DSeries
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQSpline3DSeries(CharonTest):
  """The functions of QSpline3DSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSpline3DSeries()
    self.other = QSpline3DSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSpline3DSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSpline3DSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSpline3DSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSpline3DSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSpline3DSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSpline3DSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_spline_visible(self) -> None:
    """What 'isSplineVisible' answers."""
    one, other = self.one, self.other
    #  bool QSpline3DSeries::isSplineVisible() const
    self.assertAnswer(one.isSplineVisible(), True)
    self.assertAnswer(other.isSplineVisible(), True)

  def test_spline_tension(self) -> None:
    """What 'splineTension' answers."""
    one, other = self.one, self.other
    #  qreal QSpline3DSeries::splineTension() const
    self.assertAnswer(one.splineTension(), 0.0)
    self.assertAnswer(other.splineTension(), 0.0)

  def test_spline_knotting(self) -> None:
    """What 'splineKnotting' answers."""
    one, other = self.one, self.other
    #  qreal QSpline3DSeries::splineKnotting() const
    self.assertAnswer(one.splineKnotting(), 0.5)
    self.assertAnswer(other.splineKnotting(), 0.5)

  def test_is_spline_looping(self) -> None:
    """What 'isSplineLooping' answers."""
    one, other = self.one, self.other
    #  bool QSpline3DSeries::isSplineLooping() const
    self.assertAnswer(one.isSplineLooping(), False)
    self.assertAnswer(other.isSplineLooping(), False)

  def test_spline_color(self) -> None:
    """What 'splineColor' answers."""
    one, other = self.one, self.other
    #  QColor QSpline3DSeries::splineColor() const
    self.assertAnswer(one.splineColor(), QColor(255, 0, 0, 255))
    self.assertAnswer(other.splineColor(), QColor(255, 0, 0, 255))

  def test_spline_resolution(self) -> None:
    """What 'splineResolution' answers."""
    one, other = self.one, self.other
    #  int QSpline3DSeries::splineResolution() const
    self.assertAnswer(one.splineResolution(), 10)
    self.assertAnswer(other.splineResolution(), 10)

  def test_set_spline_visible(self) -> None:
    """What 'setSplineVisible' answers."""
    one, other = self.one, self.other
    #  void QSpline3DSeries::setSplineVisible(bool draw)
    one.setSplineVisible(True)
    other.setSplineVisible(False)
    self.assertAnswer(other.isSplineVisible(), False)

  def test_set_spline_tension(self) -> None:
    """What 'setSplineTension' answers."""
    one, other = self.one, self.other
    #  void QSpline3DSeries::setSplineTension(qreal tension)
    one.setSplineTension(1.5)
    other.setSplineTension(0.25)
    self.assertAnswer(other.splineTension(), 0.25)

  def test_set_spline_knotting(self) -> None:
    """What 'setSplineKnotting' answers."""
    one, other = self.one, self.other
    #  void QSpline3DSeries::setSplineKnotting(qreal knotting)
    one.setSplineKnotting(1.5)
    other.setSplineKnotting(0.25)
    self.assertAnswer(other.splineKnotting(), 0.25)

  def test_set_spline_looping(self) -> None:
    """What 'setSplineLooping' answers."""
    one, other = self.one, self.other
    #  void QSpline3DSeries::setSplineLooping(bool looping)
    one.setSplineLooping(True)
    self.assertAnswer(one.isSplineLooping(), True)
    other.setSplineLooping(False)

  def test_set_spline_color(self) -> None:
    """What 'setSplineColor' answers."""
    one, other = self.one, self.other
    #  void QSpline3DSeries::setSplineColor(QColor color)
    one.setSplineColor(QColor(12, 34, 56))
    self.assertAnswer(one.splineColor(), QColor(12, 34, 56, 255))
    other.setSplineColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.splineColor(), QColor(200, 100, 50, 128))

  def test_set_spline_resolution(self) -> None:
    """What 'setSplineResolution' answers."""
    one, other = self.one, self.other
    #  void QSpline3DSeries::setSplineResolution(int resolution)
    one.setSplineResolution(2)
    self.assertAnswer(one.splineResolution(), 2)
    other.setSplineResolution(3)
    self.assertAnswer(other.splineResolution(), 3)

  def test_made(self) -> None:
    """What a new QSpline3DSeries answers."""
    #  QSpline3DSeries::QSpline3DSeries(QScatterDataProxy *dataProxy, QObject
    #      *parent)
    dataProxy3 = QScatterDataProxy()
    parent = QObject()
    made = QSpline3DSeries(dataProxy3, parent)
    dataProxy4 = QScatterDataProxy()
    parent2 = QObject()
    made = QSpline3DSeries(dataProxy4, parent2)
    dataProxy5 = QScatterDataProxy()
    made = QSpline3DSeries(dataProxy5)
    #  QSpline3DSeries::QSpline3DSeries(QObject *parent)
    parent3 = QObject()
    made = QSpline3DSeries(parent3)
    parent4 = QObject()
    made = QSpline3DSeries(parent4)
    made = QSpline3DSeries()

  def test_spline_visibility_changed(self) -> None:
    """What 'splineVisibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QSpline3DSeries::splineVisibilityChanged(bool visible)
    self.assertEmits(one.splineVisibilityChanged, (True,), (True,))
    self.assertEmits(other.splineVisibilityChanged, (False,), (False,))

  def test_spline_tension_changed(self) -> None:
    """What 'splineTensionChanged' answers."""
    one, other = self.one, self.other
    #  void QSpline3DSeries::splineTensionChanged(qreal tension)
    self.assertEmits(one.splineTensionChanged, (1.5,), (1.5,))
    self.assertEmits(other.splineTensionChanged, (0.25,), (0.25,))

  def test_spline_knotting_changed(self) -> None:
    """What 'splineKnottingChanged' answers."""
    one, other = self.one, self.other
    #  void QSpline3DSeries::splineKnottingChanged(qreal knotting)
    self.assertEmits(one.splineKnottingChanged, (1.5,), (1.5,))
    self.assertEmits(other.splineKnottingChanged, (0.25,), (0.25,))

  def test_spline_looping_changed(self) -> None:
    """What 'splineLoopingChanged' answers."""
    one, other = self.one, self.other
    #  void QSpline3DSeries::splineLoopingChanged(bool looping)
    self.assertEmits(one.splineLoopingChanged, (True,), (True,))
    self.assertEmits(other.splineLoopingChanged, (False,), (False,))

  def test_spline_color_changed(self) -> None:
    """What 'splineColorChanged' answers."""
    one, other = self.one, self.other
    #  void QSpline3DSeries::splineColorChanged(QColor color)
    self.assertEmits(
        one.splineColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.splineColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_spline_resolution_changed(self) -> None:
    """What 'splineResolutionChanged' answers."""
    one, other = self.one, self.other
    #  void QSpline3DSeries::splineResolutionChanged(int resolution)
    self.assertEmits(one.splineResolutionChanged, (2,), (2,))
    self.assertEmits(other.splineResolutionChanged, (3,), (3,))
