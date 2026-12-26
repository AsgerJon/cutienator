"""
TestQPdfView asks each function of QPdfView what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMargins, QPoint, QPointF, QRect, QSize
from cutienator.QtCore import Qt
from cutienator.QtGui import QMouseEvent, QPaintEvent, QResizeEvent
from cutienator.QtGui import QWheelEvent
from cutienator.QtPdf import QPdfDocument, QPdfPageNavigator, QPdfSearchModel
from cutienator.QtPdfWidgets import QPdfView
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQPdfView(CharonTest):
  """The functions of QPdfView."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPdfView()
    self.other = QPdfView()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPdfView::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPdfView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QPdfView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPdfView.tr('Hello World'), 'Hello World')
    self.assertAnswer(QPdfView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPdfView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_document(self) -> None:
    """What 'document' answers."""
    one, other = self.one, self.other
    #  QPdfDocument *QPdfView::document() const
    self.assertIsNone(one.document())
    self.assertIsNone(other.document())

  def test_search_model(self) -> None:
    """What 'searchModel' answers."""
    one, other = self.one, self.other
    #  QPdfSearchModel *QPdfView::searchModel() const
    self.assertIsNone(one.searchModel())
    self.assertIsNone(other.searchModel())

  def test_current_search_result_index(self) -> None:
    """What 'currentSearchResultIndex' answers."""
    one, other = self.one, self.other
    #  int QPdfView::currentSearchResultIndex() const
    self.assertAnswer(one.currentSearchResultIndex(), -1)
    self.assertAnswer(other.currentSearchResultIndex(), -1)

  def test_page_navigator(self) -> None:
    """What 'pageNavigator' answers."""
    one, other = self.one, self.other
    #  QPdfPageNavigator *QPdfView::pageNavigator() const
    self.assertIs(type(one.pageNavigator()), QPdfPageNavigator)
    self.assertIs(type(other.pageNavigator()), QPdfPageNavigator)

  def test_page_mode(self) -> None:
    """What 'pageMode' answers."""
    one, other = self.one, self.other
    #  PageMode QPdfView::pageMode() const
    self.assertAnswer(one.pageMode(), QPdfView.PageMode.SinglePage)
    self.assertAnswer(other.pageMode(), QPdfView.PageMode.SinglePage)

  def test_zoom_mode(self) -> None:
    """What 'zoomMode' answers."""
    one, other = self.one, self.other
    #  ZoomMode QPdfView::zoomMode() const
    self.assertAnswer(one.zoomMode(), QPdfView.ZoomMode.Custom)
    self.assertAnswer(other.zoomMode(), QPdfView.ZoomMode.Custom)

  def test_zoom_factor(self) -> None:
    """What 'zoomFactor' answers."""
    one, other = self.one, self.other
    #  qreal QPdfView::zoomFactor() const
    self.assertAnswer(one.zoomFactor(), 1.0)
    self.assertAnswer(other.zoomFactor(), 1.0)

  def test_page_spacing(self) -> None:
    """What 'pageSpacing' answers."""
    one, other = self.one, self.other
    #  int QPdfView::pageSpacing() const
    self.assertAnswer(one.pageSpacing(), 3)
    self.assertAnswer(other.pageSpacing(), 3)

  def test_document_margins(self) -> None:
    """What 'documentMargins' answers."""
    one, other = self.one, self.other
    #  QMargins QPdfView::documentMargins() const
    self.assertAnswer(one.documentMargins(), QMargins(6, 6, 6, 6))
    self.assertAnswer(other.documentMargins(), QMargins(6, 6, 6, 6))

  def test_set_document(self) -> None:
    """What 'setDocument' answers."""
    one, other = self.one, self.other
    #  void QPdfView::setDocument(QPdfDocument *document)
    document = QPdfDocument()
    one.setDocument(document)
    document2 = QPdfDocument()
    other.setDocument(document2)

  def test_set_search_model(self) -> None:
    """What 'setSearchModel' answers."""
    one, other = self.one, self.other
    #  void QPdfView::setSearchModel(QPdfSearchModel *searchModel)
    searchModel = QPdfSearchModel()
    one.setSearchModel(searchModel)
    searchModel2 = QPdfSearchModel()
    other.setSearchModel(searchModel2)

  def test_set_page_spacing(self) -> None:
    """What 'setPageSpacing' answers."""
    one, other = self.one, self.other
    #  void QPdfView::setPageSpacing(int spacing)
    one.setPageSpacing(2)
    self.assertAnswer(one.pageSpacing(), 2)
    other.setPageSpacing(3)

  def test_set_document_margins(self) -> None:
    """What 'setDocumentMargins' answers."""
    one, other = self.one, self.other
    #  void QPdfView::setDocumentMargins(QMargins margins)
    one.setDocumentMargins(QMargins(1, 2, 3, 4))
    self.assertAnswer(one.documentMargins(), QMargins(1, 2, 3, 4))
    other.setDocumentMargins(QMargins(9, 7, 5, 6))
    self.assertAnswer(other.documentMargins(), QMargins(9, 7, 5, 6))

  def test_set_page_mode(self) -> None:
    """What 'setPageMode' answers."""
    one, other = self.one, self.other
    #  void QPdfView::setPageMode(QPdfView::PageMode mode)
    one.setPageMode(QPdfView.PageMode.MultiPage)
    self.assertAnswer(one.pageMode(), QPdfView.PageMode.MultiPage)
    other.setPageMode(QPdfView.PageMode.MultiPage)
    self.assertAnswer(other.pageMode(), QPdfView.PageMode.MultiPage)

  def test_set_zoom_mode(self) -> None:
    """What 'setZoomMode' answers."""
    one, other = self.one, self.other
    #  void QPdfView::setZoomMode(QPdfView::ZoomMode mode)
    one.setZoomMode(QPdfView.ZoomMode.FitToWidth)
    self.assertAnswer(one.zoomMode(), QPdfView.ZoomMode.FitToWidth)
    other.setZoomMode(QPdfView.ZoomMode.FitInView)
    self.assertAnswer(other.zoomMode(), QPdfView.ZoomMode.FitInView)

  def test_set_zoom_factor(self) -> None:
    """What 'setZoomFactor' answers."""
    one, other = self.one, self.other
    #  void QPdfView::setZoomFactor(qreal factor)
    one.setZoomFactor(1.5)
    self.assertAnswer(one.zoomFactor(), 1.5)
    other.setZoomFactor(0.25)
    self.assertAnswer(other.zoomFactor(), 0.25)

  def test_set_current_search_result_index(self) -> None:
    """What 'setCurrentSearchResultIndex' answers."""
    one, other = self.one, self.other
    #  void QPdfView::setCurrentSearchResultIndex(int currentResult)
    one.setCurrentSearchResultIndex(2)
    self.assertAnswer(one.currentSearchResultIndex(), 2)
    other.setCurrentSearchResultIndex(3)
    self.assertAnswer(other.currentSearchResultIndex(), 3)

  def test_made(self) -> None:
    """What a new QPdfView answers."""
    #  QPdfView::QPdfView()
    made = QPdfView()
    #  QPdfView::QPdfView(QWidget *parent)
    parent3 = QWidget()
    made = QPdfView(parent3)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent4 = QWidget()
    made = QPdfView(parent4)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)

  def test_document_changed(self) -> None:
    """What 'documentChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfView::documentChanged(QPdfDocument *document)
    document = QPdfDocument()
    self.assertEmits(one.documentChanged, (document,), (document,))
    document2 = QPdfDocument()
    self.assertEmits(other.documentChanged, (document2,), (document2,))

  def test_page_mode_changed(self) -> None:
    """What 'pageModeChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfView::pageModeChanged(QPdfView::PageMode pageMode)
    self.assertEmits(
        one.pageModeChanged,
        (QPdfView.PageMode.MultiPage,),
        (QPdfView.PageMode.MultiPage,))
    self.assertEmits(
        other.pageModeChanged,
        (QPdfView.PageMode.MultiPage,),
        (QPdfView.PageMode.MultiPage,))

  def test_zoom_mode_changed(self) -> None:
    """What 'zoomModeChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfView::zoomModeChanged(QPdfView::ZoomMode zoomMode)
    self.assertEmits(
        one.zoomModeChanged,
        (QPdfView.ZoomMode.FitToWidth,),
        (QPdfView.ZoomMode.FitToWidth,))
    self.assertEmits(
        other.zoomModeChanged,
        (QPdfView.ZoomMode.FitInView,),
        (QPdfView.ZoomMode.FitInView,))

  def test_zoom_factor_changed(self) -> None:
    """What 'zoomFactorChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfView::zoomFactorChanged(qreal zoomFactor)
    self.assertEmits(one.zoomFactorChanged, (1.5,), (1.5,))
    self.assertEmits(other.zoomFactorChanged, (0.25,), (0.25,))

  def test_page_spacing_changed(self) -> None:
    """What 'pageSpacingChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfView::pageSpacingChanged(int pageSpacing)
    self.assertEmits(one.pageSpacingChanged, (2,), (2,))
    self.assertEmits(other.pageSpacingChanged, (3,), (3,))

  def test_document_margins_changed(self) -> None:
    """What 'documentMarginsChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfView::documentMarginsChanged(QMargins documentMargins)
    self.assertEmits(
        one.documentMarginsChanged,
        (QMargins(1, 2, 3, 4),),
        (QMargins(1, 2, 3, 4),))
    self.assertEmits(
        other.documentMarginsChanged,
        (QMargins(9, 7, 5, 6),),
        (QMargins(9, 7, 5, 6),))

  def test_search_model_changed(self) -> None:
    """What 'searchModelChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfView::searchModelChanged(QPdfSearchModel *searchModel)
    searchModel = QPdfSearchModel()
    self.assertEmits(one.searchModelChanged, (searchModel,), (searchModel,))
    searchModel2 = QPdfSearchModel()
    self.assertEmits(
        other.searchModelChanged, (searchModel2,), (searchModel2,))

  def test_current_search_result_index_changed(self) -> None:
    """What 'currentSearchResultIndexChanged' answers."""
    one, other = self.one, self.other
    #  void QPdfView::currentSearchResultIndexChanged(int currentResult)
    self.assertEmits(one.currentSearchResultIndexChanged, (2,), (2,))
    self.assertEmits(other.currentSearchResultIndexChanged, (3,), (3,))

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QPdfView::paintEvent(QPaintEvent *event)
    event = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(event)
    event = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(event)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QPdfView::resizeEvent(QResizeEvent *event)
    event = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(event)
    event = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(event)

  def test_scroll_contents_by(self) -> None:
    """What 'scrollContentsBy' answers."""
    one, other = self.one, self.other
    #  void QPdfView::scrollContentsBy(int dx, int dy)
    one.scrollContentsBy(2, 3)
    other.scrollContentsBy(3, 5)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QPdfView::mousePressEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(event)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QPdfView::mouseMoveEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(event)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QPdfView::mouseReleaseEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(event)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QPdfView::wheelEvent(QWheelEvent *event)
    event = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(event)
    event = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(event)

class TestQPdfViewOfQt(TestQPdfView):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
