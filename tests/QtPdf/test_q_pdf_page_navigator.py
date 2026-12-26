"""
TestQPdfPageNavigator asks each function of QPdfPageNavigator what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF
from cutienator.QtGui import QGuiApplication
from cutienator.QtPdf import QPdfLink, QPdfPageNavigator

from tests.charon_test import CharonTest


class TestQPdfPageNavigator(CharonTest):
  """The functions of QPdfPageNavigator."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPdfPageNavigator()
    self.other = QPdfPageNavigator()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPdfPageNavigator::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPdfPageNavigator.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPdfPageNavigator.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPdfPageNavigator.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPdfPageNavigator.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPdfPageNavigator::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_current_page(self) -> None:
    """What 'currentPage' answers."""
    one, other = self.one, self.other
    #  int QPdfPageNavigator::currentPage() const
    self.assertAnswer(one.currentPage(), 0)
    self.assertAnswer(other.currentPage(), 0)

  def test_current_location(self) -> None:
    """What 'currentLocation' answers."""
    one, other = self.one, self.other
    #  QPointF QPdfPageNavigator::currentLocation() const
    self.assertAnswer(one.currentLocation(), QPointF(0.0, 0.0))
    self.assertAnswer(other.currentLocation(), QPointF(0.0, 0.0))

  def test_current_zoom(self) -> None:
    """What 'currentZoom' answers."""
    one, other = self.one, self.other
    #  qreal QPdfPageNavigator::currentZoom() const
    self.assertAnswer(one.currentZoom(), 1.0)
    self.assertAnswer(other.currentZoom(), 1.0)

  def test_back_available(self) -> None:
    """What 'backAvailable' answers."""
    one, other = self.one, self.other
    #  bool QPdfPageNavigator::backAvailable() const
    self.assertAnswer(one.backAvailable(), False)
    self.assertAnswer(other.backAvailable(), False)

  def test_forward_available(self) -> None:
    """What 'forwardAvailable' answers."""
    one, other = self.one, self.other
    #  bool QPdfPageNavigator::forwardAvailable() const
    self.assertAnswer(one.forwardAvailable(), False)
    self.assertAnswer(other.forwardAvailable(), False)

  def test_current_link(self) -> None:
    """What 'currentLink' answers."""
    one, other = self.one, self.other
    #  QPdfLink QPdfPageNavigator::currentLink() const
    given = one.currentLink()
    self.assertIs(type(given), QPdfLink)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.page(), 0)
    given = other.currentLink()
    self.assertIs(type(given), QPdfLink)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.page(), 0)

  def test_made(self) -> None:
    """What a new QPdfPageNavigator answers."""
    #  QPdfPageNavigator::QPdfPageNavigator()
    made = QPdfPageNavigator()
    #  QPdfPageNavigator::QPdfPageNavigator(QObject *parent)
    parent3 = QObject()
    made = QPdfPageNavigator(parent3)
    parent4 = QObject()
    made = QPdfPageNavigator(parent4)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPdfPageNavigator::clear()
    one.clear()
    other.clear()

  def test_jump(self) -> None:
    """What 'jump' answers."""
    one, other = self.one, self.other
    #  void QPdfPageNavigator::jump(QPdfLink destination)
    one.jump(QPdfLink())
    self.assertAnswer(one.currentPage(), -1)
    self.assertAnswer(one.backAvailable(), True)
    other.jump(QPdfLink())
    self.assertAnswer(other.currentPage(), -1)
    self.assertAnswer(other.backAvailable(), True)
    #  void QPdfPageNavigator::jump(int page, const QPointF &location, qreal
    #      zoom)
    one.jump(2, QPointF(1.5, -2.0), 1.5)
    self.assertAnswer(one.currentPage(), 2)
    self.assertAnswer(one.currentLocation(), QPointF(1.5, -2.0))
    self.assertAnswer(one.currentZoom(), 1.5)
    other.jump(3, QPointF(-0.75, 3.25), 0.25)
    self.assertAnswer(other.currentPage(), 3)
    self.assertAnswer(other.currentLocation(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.currentZoom(), 0.25)
    one.jump(2, QPointF(1.5, -2.0))

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QPdfPageNavigator::update(int page, const QPointF &location,
    #      qreal zoom)
    one.update(2, QPointF(1.5, -2.0), 1.5)
    self.assertAnswer(one.currentPage(), 2)
    self.assertAnswer(one.currentLocation(), QPointF(1.5, -2.0))
    self.assertAnswer(one.currentZoom(), 1.5)
    other.update(3, QPointF(-0.75, 3.25), 0.25)
    self.assertAnswer(other.currentPage(), 3)
    self.assertAnswer(other.currentLocation(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.currentZoom(), 0.25)

  def test_forward(self) -> None:
    """What 'forward' answers."""
    one, other = self.one, self.other
    #  void QPdfPageNavigator::forward()
    one.forward()
    other.forward()

  def test_back(self) -> None:
    """What 'back' answers."""
    one, other = self.one, self.other
    #  void QPdfPageNavigator::back()
    one.back()
    other.back()

  def test_current_page_changed(self) -> None:
    """What 'currentPageChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfPageNavigator::currentPageChanged(int page)
    self.assertEmits(one.currentPageChanged, (2,), (2,))
    self.assertEmits(other.currentPageChanged, (3,), (3,))

  def test_current_location_changed(self) -> None:
    """What 'currentLocationChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfPageNavigator::currentLocationChanged(QPointF location)
    self.assertEmits(
        one.currentLocationChanged,
        (QPointF(1.5, -2.0),),
        (QPointF(1.5, -2.0),))
    self.assertEmits(
        other.currentLocationChanged,
        (QPointF(-0.75, 3.25),),
        (QPointF(-0.75, 3.25),))

  def test_current_zoom_changed(self) -> None:
    """What 'currentZoomChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfPageNavigator::currentZoomChanged(qreal zoom)
    self.assertEmits(one.currentZoomChanged, (1.5,), (1.5,))
    self.assertEmits(other.currentZoomChanged, (0.25,), (0.25,))

  def test_back_available_changed(self) -> None:
    """What 'backAvailableChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfPageNavigator::backAvailableChanged(bool available)
    self.assertEmits(one.backAvailableChanged, (True,), (True,))
    self.assertEmits(other.backAvailableChanged, (False,), (False,))

  def test_forward_available_changed(self) -> None:
    """What 'forwardAvailableChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfPageNavigator::forwardAvailableChanged(bool available)
    self.assertEmits(one.forwardAvailableChanged, (True,), (True,))
    self.assertEmits(other.forwardAvailableChanged, (False,), (False,))
