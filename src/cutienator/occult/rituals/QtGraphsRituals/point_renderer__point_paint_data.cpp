//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/pointrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
#if QT_CONFIG(graphs_2d_high_performance_backend)
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/pointrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  PointRenderer::PointPaintData::~PointPaintData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13PointRenderer14PointPaintDataD1Ev(
    PointRenderer::PointPaintData *self) {
  delete self;
}

#endif  // QT_CONFIG(graphs_2d_high_performance_backend)
#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
#if QT_CONFIG(graphs_2d_high_performance_backend)
#include <QtGui/qpainterpath.h>
#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>

//  PointRenderer::PointPaintData::PointPaintData()
extern "C" Q_DECL_EXPORT
PointRenderer::PointPaintData *ritual_ZN13PointRenderer14PointPaintDataC1Ev() {
  return new PointRenderer::PointPaintData();
}

//  PointRenderer::PointPaintData::PointPaintData(const
//      PointRenderer::PointPaintData &other)
extern "C" Q_DECL_EXPORT
PointRenderer::PointPaintData *ritual_ZN13PointRenderer14PointPaintDataC1ERKS0_(
    const PointRenderer::PointPaintData *other) {
  return new PointRenderer::PointPaintData(*other);
}

//  reads the data member QPainterPath
//      PointRenderer::PointPaintData::painterPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_13PointRenderer14PointPaintData11painterPath(
    PointRenderer::PointPaintData *self) {
  return &self->painterPath;
}

//  writes the data member QPainterPath
//      PointRenderer::PointPaintData::painterPath
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer14PointPaintData11painterPath(
    PointRenderer::PointPaintData *self,
    const QPainterPath *value) {
  self->painterPath = *value;
}

//  reads the data member QColor PointRenderer::PointPaintData::strokeColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_13PointRenderer14PointPaintData11strokeColor(
    PointRenderer::PointPaintData *self) {
  return &self->strokeColor;
}

//  writes the data member QColor PointRenderer::PointPaintData::strokeColor
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer14PointPaintData11strokeColor(
    PointRenderer::PointPaintData *self,
    const QColor *value) {
  self->strokeColor = *value;
}

//  reads the data member qreal PointRenderer::PointPaintData::lineWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_13PointRenderer14PointPaintData9lineWidth(
    PointRenderer::PointPaintData *self) {
  return self->lineWidth;
}

//  writes the data member qreal PointRenderer::PointPaintData::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer14PointPaintData9lineWidth(
    PointRenderer::PointPaintData *self,
    qreal value) {
  self->lineWidth = value;
}

//  reads the data member QCanvasPainter::LineCap
//      PointRenderer::PointPaintData::lineCap
extern "C" Q_DECL_EXPORT
QCanvasPainter::LineCap ritual_get_13PointRenderer14PointPaintData7lineCap(
    PointRenderer::PointPaintData *self) {
  return self->lineCap;
}

//  writes the data member QCanvasPainter::LineCap
//      PointRenderer::PointPaintData::lineCap
extern "C" Q_DECL_EXPORT
void ritual_set_13PointRenderer14PointPaintData7lineCap(
    PointRenderer::PointPaintData *self,
    QCanvasPainter::LineCap value) {
  self->lineCap = value;
}

//  QList<PointRenderer::PointPaintData>::QList()
extern "C" Q_DECL_EXPORT
QList<PointRenderer::PointPaintData> *ritual_list_make_PointRenderer__PointPaintData() {
  return new QList<PointRenderer::PointPaintData>();
}

//  void QList<PointRenderer::PointPaintData>::append(const
//      PointRenderer::PointPaintData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_PointRenderer__PointPaintData(
    QList<PointRenderer::PointPaintData> *self,
    const PointRenderer::PointPaintData *element) {
  self->append(*element);
}

//  qsizetype QList<PointRenderer::PointPaintData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_PointRenderer__PointPaintData(
    const QList<PointRenderer::PointPaintData> *self) {
  return self->size();
}

//  const PointRenderer::PointPaintData
//      &QList<PointRenderer::PointPaintData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
PointRenderer::PointPaintData *ritual_list_at_PointRenderer__PointPaintData(
    const QList<PointRenderer::PointPaintData> *self,
    long long index) {
  return new PointRenderer::PointPaintData(self->at(index));
}

//  QList<PointRenderer::PointPaintData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_PointRenderer__PointPaintData(
    QList<PointRenderer::PointPaintData> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphs_2d_high_performance_backend)
#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
#if QT_CONFIG(graphs_2d_high_performance_backend)

//  the QMetaType of PointRenderer::PointPaintData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_PointRenderer_PointPaintData() {
  return new QMetaType(QMetaType::fromType<PointRenderer::PointPaintData>());
}

//  the QMetaType of QList<PointRenderer::PointPaintData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_PointRenderer__PointPaintData() {
  return new QMetaType(QMetaType::fromType<QList<PointRenderer::PointPaintData>>());
}

//  the QMetaSequence of QList<PointRenderer::PointPaintData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_PointRenderer__PointPaintData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<PointRenderer::PointPaintData>>());
}

#endif  // QT_CONFIG(graphs_2d_high_performance_backend)
#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
