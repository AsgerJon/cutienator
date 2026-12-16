//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QGraphsView in
//  QtGraphs/private/qgraphsview_p.h. The public QAbstractSeries::graph hands
//  its objects to a program, and QML makes them, as 'GraphsView': an
//  eldritch class. Each ritual is on a public function of the class alone.
#include <QtGraphs/qgraphsglobal.h>
#if QT_CONFIG(graphs_2d)
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qgraphsview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qhash.h>
#include <QtCore/qlist.h>
#include <QtCore/qpoint.h>
#include <QtCore/qpointer.h>
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtGraphs/qabstractaxis.h>
#include <QtGraphs/qabstractseries.h>
#include <QtGraphs/qgraphstheme.h>
#if QT_CONFIG(graphs_2d_donut_pie)
#include <QtGraphs/qpieseries.h>
#include <QtGraphs/qpieslice.h>
#endif  // QT_CONFIG(graphs_2d_donut_pie)
#include <QtGui/qcolor.h>
#include <QtQml/qqmlcomponent.h>
#include <QtQml/qqmllist.h>

//  Takes a series out of its graph; written by hand in
//  q_abstract_series.cpp.
void cuteLeaveGraph(QAbstractSeries *series);

#if QT_CONFIG(graphs_2d_donut_pie)
//  The pie or the slice whose 'replace' runs; see q_pie_series.cpp.
extern QObject *cuteReplacing;
#endif  // QT_CONFIG(graphs_2d_donut_pie)

//  Which graph has what that it goes on reading: a theme, an axis, or the
//  component of the box a drag draws. Qt does not tell a graph that its
//  theme or that component is gone, nor two graphs that have one axis
//  between them. So as one goes, each graph that has it lets go of it.
class CuteGraphUsers : public QObject {
public:
  QMultiHash<QObject *, QPointer<QGraphsView>> users;

  void note(QGraphsView *graph, QObject *held) {
    if (!held || users.contains(held, QPointer<QGraphsView>(graph)))
      return;
    users.insert(held, QPointer<QGraphsView>(graph));
    connect(
        held, &QObject::destroyed, this, &CuteGraphUsers::forget,
        static_cast<Qt::ConnectionType>(
            Qt::DirectConnection | Qt::UniqueConnection));
  }

  void forget(QObject *gone) {
    const QList<QPointer<QGraphsView>> found = users.values(gone);
    users.remove(gone);
    for (const QPointer<QGraphsView> &graph : found) {
      if (graph && static_cast<QObject *>(graph->theme()) == gone)
        graph->setTheme(nullptr);
      if (graph && static_cast<QObject *>(graph->axisX()) == gone)
        graph->removeAxis(graph->axisX(), true);
      if (graph && static_cast<QObject *>(graph->axisY()) == gone)
        graph->removeAxis(graph->axisY(), true);
      if (graph && static_cast<QObject *>(graph->zoomAreaDelegate()) == gone)
        graph->setZoomAreaDelegate(nullptr);
    }
  }

#if QT_CONFIG(graphs_2d_donut_pie)
  //  As a pie leaves a graph, or the graph is gone, Qt removes the slices of
  //  the pie and leaves the pie with them. So each slice is taken out of its
  //  pie as it goes. A pie that is itself going is no QPieSeries any more.
  void noteSlices(const QList<QPieSlice *> &slices) {
    for (QPieSlice *slice : slices)
      connect(
          slice, &QObject::destroyed, this, &CuteGraphUsers::forgetSlice,
          static_cast<Qt::ConnectionType>(
              Qt::DirectConnection | Qt::UniqueConnection));
  }

  void forgetSlice(QObject *gone) {
    QPieSeries *pie = qobject_cast<QPieSeries *>(gone->parent());
    QPieSlice *slice = static_cast<QPieSlice *>(gone);
    if (pie && pie != cuteReplacing && pie->slices().contains(slice))
      pie->take(slice);
  }
#endif  // QT_CONFIG(graphs_2d_donut_pie)

  //  A series is about to be put into a graph.
  void noteSeries(QObject *series) {
#if QT_CONFIG(graphs_2d_donut_pie)
    if (QPieSeries *pie = qobject_cast<QPieSeries *>(series)) {
      connect(
          pie, &QPieSeries::added, this, &CuteGraphUsers::noteSlices,
          static_cast<Qt::ConnectionType>(
              Qt::DirectConnection | Qt::UniqueConnection));
      noteSlices(pie->slices());
    }
#else
    Q_UNUSED(series);
#endif  // QT_CONFIG(graphs_2d_donut_pie)
  }

  //  Never removed: Qt may remove a theme as the program ends.
  static CuteGraphUsers *all() {
    static CuteGraphUsers *one = new CuteGraphUsers();
    return one;
  }
};

//  void QGraphsView::addSeries(QObject *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QGraphsView9addSeriesEP7QObject(
    QGraphsView *self,
    QObject *series) {
  CuteGraphUsers::all()->noteSeries(series);
  self->addSeries(series);
}

//  void QGraphsView::insertSeries(qsizetype index, QObject *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QGraphsView12insertSeriesExP7QObject(
    QGraphsView *self,
    long long index,
    QObject *series) {
  CuteGraphUsers::all()->noteSeries(series);
  self->insertSeries(index, series);
}

//  void QGraphsView::removeSeries(QObject *series), by 'cuteLeaveGraph'
//  where the series is in this graph.
extern "C" Q_DECL_EXPORT
void ritual_ZN11QGraphsView12removeSeriesEP7QObject(
    QGraphsView *self,
    QObject *series) {
  QAbstractSeries *one = qobject_cast<QAbstractSeries *>(series);
  if (one && one->graph() == self)
    cuteLeaveGraph(one);
  else
    self->removeSeries(series);
}

//  bool QGraphsView::hasSeries(QObject *series)
extern "C" Q_DECL_EXPORT
bool ritual_cute_graphs_view_has_series(QGraphsView *self, QObject *series) {
  return self->hasSeries(series);
}

//  QList<QObject *> QGraphsView::getSeriesList() const
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_cute_graphs_view_get_series_list(
    const QGraphsView *self) {
  return new QList<QObject *>(self->getSeriesList());
}

//  QQmlListProperty<QObject> QGraphsView::seriesList()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_cute_graphs_view_series_list(
    QGraphsView *self) {
  return new QQmlListProperty<QObject>(self->seriesList());
}

//  Removes a copy 'ritual_cute_graphs_view_series_list' made.
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_drop_series_list(
    QQmlListProperty<QObject> *list) {
  delete list;
}

//  Whether the graph has had an axis: what Qt draws the axes by, which
//  it makes with the first one, is an item inside of the graph. The three
//  functions after this one read it without looking whether it is there.
extern "C" Q_DECL_EXPORT
bool ritual_cute_graphs_view_has_axes(const QGraphsView *self) {
  for (QQuickItem *child : self->childItems()) {
    if (child->inherits("AxisRenderer"))
      return true;
  }
  return false;
}

//  QPointF QGraphsView::getDataPointCoordinates(QAbstractSeries *series,
//      qreal x, qreal y)
extern "C" Q_DECL_EXPORT
QPointF *ritual_cute_graphs_view_get_data_point_coordinates(
    QGraphsView *self,
    QAbstractSeries *series,
    qreal x,
    qreal y) {
  return new QPointF(self->getDataPointCoordinates(series, x, y));
}

#if QT_CONFIG(graphs_2d_custom)

//  qreal QGraphsView::mapX(QCustomSeries *series, qreal x)
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_map_x(
    QGraphsView *self,
    QCustomSeries *series,
    qreal x) {
  return self->mapX(series, x);
}

//  qreal QGraphsView::mapY(QCustomSeries *series, qreal y)
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_map_y(
    QGraphsView *self,
    QCustomSeries *series,
    qreal y) {
  return self->mapY(series, y);
}

#endif  // QT_CONFIG(graphs_2d_custom)

//  QGraphsTheme *QGraphsView::theme() const,
//  watched from here on
extern "C" Q_DECL_EXPORT
QGraphsTheme *ritual_cute_graphs_view_theme(QGraphsView *self) {
  QGraphsTheme *held = self->theme();
  CuteGraphUsers::all()->note(self, held);
  return held;
}

//  void QGraphsView::setTheme(QGraphsTheme *value),
//  watched from here on
extern "C" Q_DECL_EXPORT
void ritual_ZN11QGraphsView8setThemeEP12QGraphsTheme(
    QGraphsView *self,
    QGraphsTheme *value) {
  CuteGraphUsers::all()->note(self, value);
  self->setTheme(value);
}

//  The theme the graph has of its own, which Qt makes with it and goes
//  back to: the first theme among the children of the graph.
extern "C" Q_DECL_EXPORT
QGraphsTheme *ritual_cute_graphs_view_own_theme(const QGraphsView *self) {
  for (QObject *child : self->children()) {
    if (QGraphsTheme *own = qobject_cast<QGraphsTheme *>(child))
      return own;
  }
  return nullptr;
}

//  QAbstractAxis *QGraphsView::axisX() const,
//  watched from here on
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_cute_graphs_view_axis_x(QGraphsView *self) {
  QAbstractAxis *held = self->axisX();
  CuteGraphUsers::all()->note(self, held);
  return held;
}

//  void QGraphsView::setAxisX(QAbstractAxis *value),
//  watched from here on
extern "C" Q_DECL_EXPORT
void ritual_ZN11QGraphsView8setAxisXEP13QAbstractAxis(
    QGraphsView *self,
    QAbstractAxis *value) {
  CuteGraphUsers::all()->note(self, value);
  self->setAxisX(value);
}

//  QAbstractAxis *QGraphsView::axisY() const,
//  watched from here on
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_cute_graphs_view_axis_y(QGraphsView *self) {
  QAbstractAxis *held = self->axisY();
  CuteGraphUsers::all()->note(self, held);
  return held;
}

//  void QGraphsView::setAxisY(QAbstractAxis *value),
//  watched from here on
extern "C" Q_DECL_EXPORT
void ritual_ZN11QGraphsView8setAxisYEP13QAbstractAxis(
    QGraphsView *self,
    QAbstractAxis *value) {
  CuteGraphUsers::all()->note(self, value);
  self->setAxisY(value);
}

//  QQmlComponent *QGraphsView::zoomAreaDelegate() const,
//  watched from here on
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_cute_graphs_view_zoom_area_delegate(
    QGraphsView *self) {
  QQmlComponent *held = self->zoomAreaDelegate();
  CuteGraphUsers::all()->note(self, held);
  return held;
}

//  void QGraphsView::setZoomAreaDelegate(QQmlComponent *value),
//  watched from here on
extern "C" Q_DECL_EXPORT
void ritual_ZN11QGraphsView19setZoomAreaDelegateEP13QQmlComponent(
    QGraphsView *self,
    QQmlComponent *value) {
  CuteGraphUsers::all()->note(self, value);
  self->setZoomAreaDelegate(value);
}

//  Whether a component makes an item: one is made and removed. Qt reads
//  what the component of the box makes without looking.
extern "C" Q_DECL_EXPORT
bool ritual_cute_graphs_view_makes_item(QQmlComponent *component) {
  if (!component->isReady())
    return false;
  QObject *made = component->create(component->creationContext());
  const bool item = qobject_cast<QQuickItem *>(made);
  delete made;
  return item;
}

//  qreal QGraphsView::marginTop() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_margin_top(const QGraphsView *self) {
  return self->marginTop();
}

//  void QGraphsView::setMarginTop(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_margin_top(QGraphsView *self, qreal value) {
  self->setMarginTop(value);
}

//  qreal QGraphsView::marginBottom() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_margin_bottom(const QGraphsView *self) {
  return self->marginBottom();
}

//  void QGraphsView::setMarginBottom(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_margin_bottom(
    QGraphsView *self,
    qreal value) {
  self->setMarginBottom(value);
}

//  qreal QGraphsView::marginLeft() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_margin_left(const QGraphsView *self) {
  return self->marginLeft();
}

//  void QGraphsView::setMarginLeft(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_margin_left(
    QGraphsView *self,
    qreal value) {
  self->setMarginLeft(value);
}

//  qreal QGraphsView::marginRight() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_margin_right(const QGraphsView *self) {
  return self->marginRight();
}

//  void QGraphsView::setMarginRight(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_margin_right(
    QGraphsView *self,
    qreal value) {
  self->setMarginRight(value);
}

//  bool QGraphsView::clipPlotArea() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_graphs_view_clip_plot_area(const QGraphsView *self) {
  return self->clipPlotArea();
}

//  void QGraphsView::setClipPlotArea(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_clip_plot_area(
    QGraphsView *self,
    bool value) {
  self->setClipPlotArea(value);
}

//  qreal QGraphsView::axisXSmoothing() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_axis_x_smoothing(const QGraphsView *self) {
  return self->axisXSmoothing();
}

//  void QGraphsView::setAxisXSmoothing(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_axis_x_smoothing(
    QGraphsView *self,
    qreal value) {
  self->setAxisXSmoothing(value);
}

//  qreal QGraphsView::axisYSmoothing() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_axis_y_smoothing(const QGraphsView *self) {
  return self->axisYSmoothing();
}

//  void QGraphsView::setAxisYSmoothing(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_axis_y_smoothing(
    QGraphsView *self,
    qreal value) {
  self->setAxisYSmoothing(value);
}

//  qreal QGraphsView::gridSmoothing() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_grid_smoothing(const QGraphsView *self) {
  return self->gridSmoothing();
}

//  void QGraphsView::setGridSmoothing(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_grid_smoothing(
    QGraphsView *self,
    qreal value) {
  self->setGridSmoothing(value);
}

//  bool QGraphsView::isShadowVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_graphs_view_shadow_visible(const QGraphsView *self) {
  return self->isShadowVisible();
}

//  void QGraphsView::setShadowVisible(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_shadow_visible(
    QGraphsView *self,
    bool value) {
  self->setShadowVisible(value);
}

//  qreal QGraphsView::shadowBarWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_shadow_bar_width(const QGraphsView *self) {
  return self->shadowBarWidth();
}

//  void QGraphsView::setShadowBarWidth(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_shadow_bar_width(
    QGraphsView *self,
    qreal value) {
  self->setShadowBarWidth(value);
}

//  qreal QGraphsView::shadowXOffset() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_shadow_x_offset(const QGraphsView *self) {
  return self->shadowXOffset();
}

//  void QGraphsView::setShadowXOffset(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_shadow_x_offset(
    QGraphsView *self,
    qreal value) {
  self->setShadowXOffset(value);
}

//  qreal QGraphsView::shadowYOffset() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_shadow_y_offset(const QGraphsView *self) {
  return self->shadowYOffset();
}

//  void QGraphsView::setShadowYOffset(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_shadow_y_offset(
    QGraphsView *self,
    qreal value) {
  self->setShadowYOffset(value);
}

//  qreal QGraphsView::shadowSmoothing() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_shadow_smoothing(const QGraphsView *self) {
  return self->shadowSmoothing();
}

//  void QGraphsView::setShadowSmoothing(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_shadow_smoothing(
    QGraphsView *self,
    qreal value) {
  self->setShadowSmoothing(value);
}

//  bool QGraphsView::zoomAreaEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_graphs_view_zoom_area_enabled(const QGraphsView *self) {
  return self->zoomAreaEnabled();
}

//  void QGraphsView::setZoomAreaEnabled(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_zoom_area_enabled(
    QGraphsView *self,
    bool value) {
  self->setZoomAreaEnabled(value);
}

//  qreal QGraphsView::zoomSensitivity() const
extern "C" Q_DECL_EXPORT
qreal ritual_cute_graphs_view_zoom_sensitivity(const QGraphsView *self) {
  return self->zoomSensitivity();
}

//  void QGraphsView::setZoomSensitivity(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_zoom_sensitivity(
    QGraphsView *self,
    qreal value) {
  self->setZoomSensitivity(value);
}

//  bool QGraphsView::useCanvasPainter() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_graphs_view_use_canvas_painter(const QGraphsView *self) {
  return self->useCanvasPainter();
}

//  void QGraphsView::setUseCanvasPainter(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_use_canvas_painter(
    QGraphsView *self,
    bool value) {
  self->setUseCanvasPainter(value);
}

//  bool QGraphsView::dynamicLabelMargins() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_graphs_view_dynamic_label_margins(const QGraphsView *self) {
  return self->dynamicLabelMargins();
}

//  void QGraphsView::setDynamicLabelMargins(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_dynamic_label_margins(
    QGraphsView *self,
    bool value) {
  self->setDynamicLabelMargins(value);
}

//  QRectF QGraphsView::plotArea() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_cute_graphs_view_plot_area(const QGraphsView *self) {
  return new QRectF(self->plotArea());
}

//  QColor QGraphsView::shadowColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_cute_graphs_view_shadow_color(const QGraphsView *self) {
  return new QColor(self->shadowColor());
}

//  void QGraphsView::setShadowColor(QColor value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_shadow_color(
    QGraphsView *self,
    const QColor *value) {
  self->setShadowColor(*value);
}

//  Qt::Orientation QGraphsView::orientation() const
extern "C" Q_DECL_EXPORT
int ritual_cute_graphs_view_orientation(const QGraphsView *self) {
  return static_cast<int>(self->orientation());
}

//  void QGraphsView::setOrientation(Qt::Orientation value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_orientation(QGraphsView *self, int value) {
  self->setOrientation(static_cast<Qt::Orientation>(value));
}

//  QGraphsView::ZoomStyle QGraphsView::zoomStyle() const
extern "C" Q_DECL_EXPORT
int ritual_cute_graphs_view_zoom_style(const QGraphsView *self) {
  return static_cast<int>(self->zoomStyle());
}

//  void QGraphsView::setZoomStyle(QGraphsView::ZoomStyle value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_zoom_style(QGraphsView *self, int value) {
  self->setZoomStyle(static_cast<QGraphsView::ZoomStyle>(value));
}

//  QGraphsView::PanStyle QGraphsView::panStyle() const
extern "C" Q_DECL_EXPORT
int ritual_cute_graphs_view_pan_style(const QGraphsView *self) {
  return static_cast<int>(self->panStyle());
}

//  void QGraphsView::setPanStyle(QGraphsView::PanStyle value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_set_pan_style(QGraphsView *self, int value) {
  self->setPanStyle(static_cast<QGraphsView::PanStyle>(value));
}

//  void QGraphsView::themeChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_theme_changed(QGraphsView *self) {
  self->themeChanged();
}

//  void QGraphsView::marginTopChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_margin_top_changed(QGraphsView *self) {
  self->marginTopChanged();
}

//  void QGraphsView::marginBottomChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_margin_bottom_changed(QGraphsView *self) {
  self->marginBottomChanged();
}

//  void QGraphsView::marginLeftChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_margin_left_changed(QGraphsView *self) {
  self->marginLeftChanged();
}

//  void QGraphsView::marginRightChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_margin_right_changed(QGraphsView *self) {
  self->marginRightChanged();
}

//  void QGraphsView::clipPlotAreaChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_clip_plot_area_changed(QGraphsView *self) {
  self->clipPlotAreaChanged();
}

//  void QGraphsView::plotAreaChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_plot_area_changed(QGraphsView *self) {
  self->plotAreaChanged();
}

//  void QGraphsView::hoverEnter(const QString &seriesName, QPointF position,
//      QPointF value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_hover_enter(
    QGraphsView *self,
    const QString *seriesName,
    const QPointF *position,
    const QPointF *value) {
  self->hoverEnter(*seriesName, *position, *value);
}

//  void QGraphsView::hoverExit(const QString &seriesName, QPointF position)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_hover_exit(
    QGraphsView *self,
    const QString *seriesName,
    const QPointF *position) {
  self->hoverExit(*seriesName, *position);
}

//  void QGraphsView::hover(const QString &seriesName, QPointF position,
//      QPointF value)
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_hover(
    QGraphsView *self,
    const QString *seriesName,
    const QPointF *position,
    const QPointF *value) {
  self->hover(*seriesName, *position, *value);
}

//  void QGraphsView::axisXSmoothingChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_axis_x_smoothing_changed(QGraphsView *self) {
  self->axisXSmoothingChanged();
}

//  void QGraphsView::axisYSmoothingChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_axis_y_smoothing_changed(QGraphsView *self) {
  self->axisYSmoothingChanged();
}

//  void QGraphsView::gridSmoothingChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_grid_smoothing_changed(QGraphsView *self) {
  self->gridSmoothingChanged();
}

//  void QGraphsView::shadowVisibleChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_shadow_visible_changed(QGraphsView *self) {
  self->shadowVisibleChanged();
}

//  void QGraphsView::shadowColorChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_shadow_color_changed(QGraphsView *self) {
  self->shadowColorChanged();
}

//  void QGraphsView::shadowBarWidthChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_shadow_bar_width_changed(QGraphsView *self) {
  self->shadowBarWidthChanged();
}

//  void QGraphsView::shadowXOffsetChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_shadow_x_offset_changed(QGraphsView *self) {
  self->shadowXOffsetChanged();
}

//  void QGraphsView::shadowYOffsetChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_shadow_y_offset_changed(QGraphsView *self) {
  self->shadowYOffsetChanged();
}

//  void QGraphsView::shadowSmoothingChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_shadow_smoothing_changed(QGraphsView *self) {
  self->shadowSmoothingChanged();
}

//  void QGraphsView::axisXChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_axis_x_changed(QGraphsView *self) {
  self->axisXChanged();
}

//  void QGraphsView::axisYChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_axis_y_changed(QGraphsView *self) {
  self->axisYChanged();
}

//  void QGraphsView::orientationChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_orientation_changed(QGraphsView *self) {
  self->orientationChanged();
}

//  void QGraphsView::zoomStyleChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_zoom_style_changed(QGraphsView *self) {
  self->zoomStyleChanged();
}

//  void QGraphsView::panStyleChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_pan_style_changed(QGraphsView *self) {
  self->panStyleChanged();
}

//  void QGraphsView::zoomAreaEnabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_zoom_area_enabled_changed(QGraphsView *self) {
  self->zoomAreaEnabledChanged();
}

//  void QGraphsView::zoomAreaDelegateChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_zoom_area_delegate_changed(QGraphsView *self) {
  self->zoomAreaDelegateChanged();
}

//  void QGraphsView::zoomSensitivityChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_zoom_sensitivity_changed(QGraphsView *self) {
  self->zoomSensitivityChanged();
}

//  void QGraphsView::useCanvasPainterChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_use_canvas_painter_changed(QGraphsView *self) {
  self->useCanvasPainterChanged();
}

//  void QGraphsView::dynamicLabelMarginsChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_graphs_view_dynamic_label_margins_changed(
    QGraphsView *self) {
  self->dynamicLabelMarginsChanged();
}

#endif  // QT_CONFIG(graphs_2d)
