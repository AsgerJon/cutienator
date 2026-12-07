//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsscatter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qquickgraphsscatter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>

//  QQuickGraphsScatter::SplineVertex::SplineVertex()
extern "C" Q_DECL_EXPORT
QQuickGraphsScatter::SplineVertex *ritual_ZN19QQuickGraphsScatter12SplineVertexC1Ev() {
  return new QQuickGraphsScatter::SplineVertex();
}

//  reads the data member QVector3D
//      QQuickGraphsScatter::SplineVertex::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QQuickGraphsScatter12SplineVertex8position(
    QQuickGraphsScatter::SplineVertex *self) {
  return &self->position;
}

//  writes the data member QVector3D
//      QQuickGraphsScatter::SplineVertex::position
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12SplineVertex8position(
    QQuickGraphsScatter::SplineVertex *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member QVector2D QQuickGraphsScatter::SplineVertex::uv
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_19QQuickGraphsScatter12SplineVertex2uv(
    QQuickGraphsScatter::SplineVertex *self) {
  return &self->uv;
}

//  writes the data member QVector2D QQuickGraphsScatter::SplineVertex::uv
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12SplineVertex2uv(
    QQuickGraphsScatter::SplineVertex *self,
    const QVector2D *value) {
  self->uv = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  QQuickGraphsScatter::SplineVertex::~SplineVertex()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter12SplineVertexD1Ev(
    QQuickGraphsScatter::SplineVertex *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  the QMetaType of QQuickGraphsScatter::SplineVertex, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGraphsScatter_SplineVertex() {
  return new QMetaType(QMetaType::fromType<QQuickGraphsScatter::SplineVertex>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
