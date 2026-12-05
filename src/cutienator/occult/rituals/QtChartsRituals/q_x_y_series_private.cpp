//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qxyseries_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/qxyseries.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qxyseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCharts/qlegendmarker.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <QtCore/QPair>
#include <QtCore/QList>
#include <QtCharts/QXYSeries>
#include <QtCore/QVariant>

//  const QMetaObject *QXYSeriesPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QXYSeriesPrivate10metaObjectEv(
    const QXYSeriesPrivate *self) {
  return self->metaObject();
}

//  void *QXYSeriesPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QXYSeriesPrivate11qt_metacastEPKc(
    QXYSeriesPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QXYSeriesPrivate::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QXYSeriesPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QXYSeriesPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QXYSeriesPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QXYSeriesPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QXYSeriesPrivate::tr(s, c, n));
}

//  void QXYSeriesPrivate::initializeDomain()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXYSeriesPrivate16initializeDomainEv(
    QXYSeriesPrivate *self) {
  self->initializeDomain();
}

//  void QXYSeriesPrivate::initializeAxes()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXYSeriesPrivate14initializeAxesEv(QXYSeriesPrivate *self) {
  self->initializeAxes();
}

//  void QXYSeriesPrivate::initializeAnimations(QChart::AnimationOptions
//      options, int duration, QEasingCurve &curve)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXYSeriesPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve(
    QXYSeriesPrivate *self,
    int options,
    int duration,
    QEasingCurve *curve) {
  self->initializeAnimations(
      QFlags<QChart::AnimationOption>::fromInt(options),
      duration,
      *curve);
}

//  QList<QLegendMarker *> QXYSeriesPrivate::createLegendMarkers(QLegend
//      *legend)
extern "C" Q_DECL_EXPORT
QList<QLegendMarker *> *ritual_ZN16QXYSeriesPrivate19createLegendMarkersEP7QLegend(
    QXYSeriesPrivate *self,
    QLegend *legend) {
  return new QList<QLegendMarker *>(self->createLegendMarkers(legend));
}

//  QAbstractAxis::AxisType QXYSeriesPrivate::defaultAxisType(Qt::Orientation
//      orientation) const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_ZNK16QXYSeriesPrivate15defaultAxisTypeEN2Qt11OrientationE(
    const QXYSeriesPrivate *self,
    Qt::Orientation orientation) {
  return self->defaultAxisType(orientation);
}

//  QAbstractAxis *QXYSeriesPrivate::createDefaultAxis(Qt::Orientation
//      orientation) const
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZNK16QXYSeriesPrivate17createDefaultAxisEN2Qt11OrientationE(
    const QXYSeriesPrivate *self,
    Qt::Orientation orientation) {
  return self->createDefaultAxis(orientation);
}

//  void QXYSeriesPrivate::drawPointLabels(QPainter *painter, const
//      QList<QPointF> &allPoints, const int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXYSeriesPrivate15drawPointLabelsEP8QPainterRK5QListI7QPointFEi(
    QXYSeriesPrivate *self,
    QPainter *painter,
    const QList<QPointF> *allPoints,
    int offset) {
  self->drawPointLabels(painter, *allPoints, offset);
}

//  void QXYSeriesPrivate::drawSeriesPointLabels(QPainter *painter, const
//      QList<QPointF> &points, const int offset, const QHash<int, int>
//      &offsets, const QList<int> &indexesToSkip, const QHash<int, QString>
//      &customLabels)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXYSeriesPrivate21drawSeriesPointLabelsEP8QPainterRK5QListI7QPointFEiRK5QHashIiiERKS2_IiERKS7_Ii7QStringE(
    QXYSeriesPrivate *self,
    QPainter *painter,
    const QList<QPointF> *points,
    int offset,
    const QHash<int, int> *offsets,
    const QList<int> *indexesToSkip,
    const QHash<int, QString> *customLabels) {
  self->drawSeriesPointLabels(
      painter,
      *points,
      offset,
      *offsets,
      *indexesToSkip,
      *customLabels);
}

//  void QXYSeriesPrivate::drawBestFitLine(QPainter *painter, const QRectF
//      &clipRect)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXYSeriesPrivate15drawBestFitLineEP8QPainterRK6QRectF(
    QXYSeriesPrivate *self,
    QPainter *painter,
    const QRectF *clipRect) {
  self->drawBestFitLine(painter, *clipRect);
}

//  QPair<qreal, qreal> QXYSeriesPrivate::bestFitLineEquation(bool &ok) const
extern "C" Q_DECL_EXPORT
QPair<qreal, qreal> *ritual_ZNK16QXYSeriesPrivate19bestFitLineEquationERb(
    const QXYSeriesPrivate *self,
    bool *ok) {
  return new QPair<qreal, qreal>(self->bestFitLineEquation(*ok));
}

//  void QXYSeriesPrivate::setPointSelected(int index, bool selected, bool
//      &callSignal)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXYSeriesPrivate16setPointSelectedEibRb(
    QXYSeriesPrivate *self,
    int index,
    bool selected,
    bool *callSignal) {
  self->setPointSelected(index, selected, *callSignal);
}

//  bool QXYSeriesPrivate::isPointSelected(int index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QXYSeriesPrivate15isPointSelectedEi(
    QXYSeriesPrivate *self,
    int index) {
  return self->isPointSelected(index);
}

//  bool QXYSeriesPrivate::isMarkerSizeDefault()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QXYSeriesPrivate19isMarkerSizeDefaultEv(
    QXYSeriesPrivate *self) {
  return self->isMarkerSizeDefault();
}

//  void QXYSeriesPrivate::setMarkerSize(qreal markerSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXYSeriesPrivate13setMarkerSizeEd(
    QXYSeriesPrivate *self,
    qreal markerSize) {
  self->setMarkerSize(markerSize);
}

//  QList<qreal> QXYSeriesPrivate::colorByData() const
extern "C" Q_DECL_EXPORT
QList<qreal> *ritual_ZNK16QXYSeriesPrivate11colorByDataEv(
    const QXYSeriesPrivate *self) {
  return new QList<qreal>(self->colorByData());
}

//  bool QXYSeriesPrivate::setPointConfiguration(const int index, const
//      QXYSeries::PointConfiguration key, const QVariant &value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QXYSeriesPrivate21setPointConfigurationEiN9QXYSeries18PointConfigurationERK8QVariant(
    QXYSeriesPrivate *self,
    int index,
    const QXYSeries::PointConfiguration *key,
    const QVariant *value) {
  return self->setPointConfiguration(index, *key, *value);
}

//  void QXYSeriesPrivate::seriesUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXYSeriesPrivate13seriesUpdatedEv(QXYSeriesPrivate *self) {
  self->seriesUpdated();
}

//  QXYSeries *QXYSeriesPrivate::q_func()
extern "C" Q_DECL_EXPORT
QXYSeries *ritual_ZN16QXYSeriesPrivate6q_funcEv(QXYSeriesPrivate *self) {
  return self->q_func();
}

//  const QXYSeries *QXYSeriesPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QXYSeries *ritual_ZNK16QXYSeriesPrivate6q_funcEv(
    const QXYSeriesPrivate *self) {
  return self->q_func();
}

//  void QXYSeriesPrivate::initializeDomain()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QXYSeriesPrivate16initializeDomainEv(
    QXYSeriesPrivate *self) {
  self->QXYSeriesPrivate::initializeDomain();
}

//  void QXYSeriesPrivate::initializeAxes()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QXYSeriesPrivate14initializeAxesEv(
    QXYSeriesPrivate *self) {
  self->QXYSeriesPrivate::initializeAxes();
}

//  QAbstractAxis::AxisType QXYSeriesPrivate::defaultAxisType(Qt::Orientation
//      orientation) const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_own_ZNK16QXYSeriesPrivate15defaultAxisTypeEN2Qt11OrientationE(
    const QXYSeriesPrivate *self,
    Qt::Orientation orientation) {
  return self->QXYSeriesPrivate::defaultAxisType(orientation);
}

//  QAbstractAxis *QXYSeriesPrivate::createDefaultAxis(Qt::Orientation
//      orientation) const
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_own_ZNK16QXYSeriesPrivate17createDefaultAxisEN2Qt11OrientationE(
    const QXYSeriesPrivate *self,
    Qt::Orientation orientation) {
  return self->QXYSeriesPrivate::createDefaultAxis(orientation);
}

//  a QPair<qreal, qreal> a ritual of QXYSeriesPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QXYSeriesPrivate__QPair_qreal_qreal(
    QPair<qreal, qreal> *self) {
  delete self;
}

//  a QList<qreal> a ritual of QXYSeriesPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QXYSeriesPrivate__QList_qreal(QList<qreal> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qpen.h>
#include <QtGui/qcolor.h>
#include <QtGui/qbrush.h>
#include <QtGui/qfont.h>
#include <QtGui/qimage.h>

//  reads the data member QList<QPointF> QXYSeriesPrivate::m_points
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_get_16QXYSeriesPrivate8m_points(
    QXYSeriesPrivate *self) {
  return &self->m_points;
}

//  writes the data member QList<QPointF> QXYSeriesPrivate::m_points
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate8m_points(
    QXYSeriesPrivate *self,
    const QList<QPointF> *value) {
  self->m_points = *value;
}

//  reads the data member QPen QXYSeriesPrivate::m_pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_16QXYSeriesPrivate5m_pen(QXYSeriesPrivate *self) {
  return &self->m_pen;
}

//  writes the data member QPen QXYSeriesPrivate::m_pen
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate5m_pen(
    QXYSeriesPrivate *self,
    const QPen *value) {
  self->m_pen = *value;
}

//  reads the data member QColor QXYSeriesPrivate::m_selectedColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_16QXYSeriesPrivate15m_selectedColor(
    QXYSeriesPrivate *self) {
  return &self->m_selectedColor;
}

//  writes the data member QColor QXYSeriesPrivate::m_selectedColor
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate15m_selectedColor(
    QXYSeriesPrivate *self,
    const QColor *value) {
  self->m_selectedColor = *value;
}

//  reads the data member QBrush QXYSeriesPrivate::m_brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_16QXYSeriesPrivate7m_brush(QXYSeriesPrivate *self) {
  return &self->m_brush;
}

//  writes the data member QBrush QXYSeriesPrivate::m_brush
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate7m_brush(
    QXYSeriesPrivate *self,
    const QBrush *value) {
  self->m_brush = *value;
}

//  reads the data member bool QXYSeriesPrivate::m_pointsVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_16QXYSeriesPrivate15m_pointsVisible(QXYSeriesPrivate *self) {
  return self->m_pointsVisible;
}

//  writes the data member bool QXYSeriesPrivate::m_pointsVisible
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate15m_pointsVisible(
    QXYSeriesPrivate *self,
    bool value) {
  self->m_pointsVisible = value;
}

//  reads the data member QString QXYSeriesPrivate::m_pointLabelsFormat
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QXYSeriesPrivate19m_pointLabelsFormat(
    QXYSeriesPrivate *self) {
  return new QString(self->m_pointLabelsFormat);
}

//  writes the data member QString QXYSeriesPrivate::m_pointLabelsFormat
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate19m_pointLabelsFormat(
    QXYSeriesPrivate *self,
    const QString *value) {
  self->m_pointLabelsFormat = *value;
}

//  reads the data member bool QXYSeriesPrivate::m_pointLabelsVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_16QXYSeriesPrivate20m_pointLabelsVisible(
    QXYSeriesPrivate *self) {
  return self->m_pointLabelsVisible;
}

//  writes the data member bool QXYSeriesPrivate::m_pointLabelsVisible
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate20m_pointLabelsVisible(
    QXYSeriesPrivate *self,
    bool value) {
  self->m_pointLabelsVisible = value;
}

//  reads the data member QFont QXYSeriesPrivate::m_pointLabelsFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_16QXYSeriesPrivate17m_pointLabelsFont(
    QXYSeriesPrivate *self) {
  return &self->m_pointLabelsFont;
}

//  writes the data member QFont QXYSeriesPrivate::m_pointLabelsFont
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate17m_pointLabelsFont(
    QXYSeriesPrivate *self,
    const QFont *value) {
  self->m_pointLabelsFont = *value;
}

//  reads the data member QColor QXYSeriesPrivate::m_pointLabelsColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_16QXYSeriesPrivate18m_pointLabelsColor(
    QXYSeriesPrivate *self) {
  return &self->m_pointLabelsColor;
}

//  writes the data member QColor QXYSeriesPrivate::m_pointLabelsColor
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate18m_pointLabelsColor(
    QXYSeriesPrivate *self,
    const QColor *value) {
  self->m_pointLabelsColor = *value;
}

//  reads the data member bool QXYSeriesPrivate::m_pointLabelsClipping
extern "C" Q_DECL_EXPORT
bool ritual_get_16QXYSeriesPrivate21m_pointLabelsClipping(
    QXYSeriesPrivate *self) {
  return self->m_pointLabelsClipping;
}

//  writes the data member bool QXYSeriesPrivate::m_pointLabelsClipping
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate21m_pointLabelsClipping(
    QXYSeriesPrivate *self,
    bool value) {
  self->m_pointLabelsClipping = value;
}

//  reads the data member QImage QXYSeriesPrivate::m_lightMarker
extern "C" Q_DECL_EXPORT
QImage *ritual_get_16QXYSeriesPrivate13m_lightMarker(
    QXYSeriesPrivate *self) {
  return &self->m_lightMarker;
}

//  writes the data member QImage QXYSeriesPrivate::m_lightMarker
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate13m_lightMarker(
    QXYSeriesPrivate *self,
    const QImage *value) {
  self->m_lightMarker = *value;
}

//  reads the data member QImage QXYSeriesPrivate::m_selectedLightMarker
extern "C" Q_DECL_EXPORT
QImage *ritual_get_16QXYSeriesPrivate21m_selectedLightMarker(
    QXYSeriesPrivate *self) {
  return &self->m_selectedLightMarker;
}

//  writes the data member QImage QXYSeriesPrivate::m_selectedLightMarker
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate21m_selectedLightMarker(
    QXYSeriesPrivate *self,
    const QImage *value) {
  self->m_selectedLightMarker = *value;
}

//  reads the data member QPen QXYSeriesPrivate::m_bestFitLinePen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_16QXYSeriesPrivate16m_bestFitLinePen(
    QXYSeriesPrivate *self) {
  return &self->m_bestFitLinePen;
}

//  writes the data member QPen QXYSeriesPrivate::m_bestFitLinePen
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate16m_bestFitLinePen(
    QXYSeriesPrivate *self,
    const QPen *value) {
  self->m_bestFitLinePen = *value;
}

//  reads the data member bool QXYSeriesPrivate::m_bestFitLineVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_16QXYSeriesPrivate20m_bestFitLineVisible(
    QXYSeriesPrivate *self) {
  return self->m_bestFitLineVisible;
}

//  writes the data member bool QXYSeriesPrivate::m_bestFitLineVisible
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate20m_bestFitLineVisible(
    QXYSeriesPrivate *self,
    bool value) {
  self->m_bestFitLineVisible = value;
}

//  reads the data member qreal QXYSeriesPrivate::m_markerSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QXYSeriesPrivate12m_markerSize(QXYSeriesPrivate *self) {
  return self->m_markerSize;
}

//  writes the data member qreal QXYSeriesPrivate::m_markerSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate12m_markerSize(
    QXYSeriesPrivate *self,
    qreal value) {
  self->m_markerSize = value;
}

//  reads the data member bool QXYSeriesPrivate::m_markerSizeDefault
extern "C" Q_DECL_EXPORT
bool ritual_get_16QXYSeriesPrivate19m_markerSizeDefault(
    QXYSeriesPrivate *self) {
  return self->m_markerSizeDefault;
}

//  writes the data member bool QXYSeriesPrivate::m_markerSizeDefault
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate19m_markerSizeDefault(
    QXYSeriesPrivate *self,
    bool value) {
  self->m_markerSizeDefault = value;
}

//  reads the data member QList<qreal> QXYSeriesPrivate::m_colorByData
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_16QXYSeriesPrivate13m_colorByData(
    QXYSeriesPrivate *self) {
  return &self->m_colorByData;
}

//  writes the data member QList<qreal> QXYSeriesPrivate::m_colorByData
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate13m_colorByData(
    QXYSeriesPrivate *self,
    const QList<double> *value) {
  self->m_colorByData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSet<int> QXYSeriesPrivate::m_selectedPoints
extern "C" Q_DECL_EXPORT
QSet<int> *ritual_get_16QXYSeriesPrivate16m_selectedPoints(
    QXYSeriesPrivate *self) {
  return &self->m_selectedPoints;
}

//  writes the data member QSet<int> QXYSeriesPrivate::m_selectedPoints
extern "C" Q_DECL_EXPORT
void ritual_set_16QXYSeriesPrivate16m_selectedPoints(
    QXYSeriesPrivate *self,
    const QSet<int> *value) {
  self->m_selectedPoints = *value;
}
