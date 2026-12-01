//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphssurface_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/qquickgraphssurface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtCore/qpoint.h>

//  QQuickGraphsSurface::SurfaceVertex::SurfaceVertex()
extern "C" Q_DECL_EXPORT
QQuickGraphsSurface::SurfaceVertex *ritual_ZN19QQuickGraphsSurface13SurfaceVertexC1Ev() {
  return new QQuickGraphsSurface::SurfaceVertex();
}

//  reads the data member QVector3D
//      QQuickGraphsSurface::SurfaceVertex::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QQuickGraphsSurface13SurfaceVertex8position(
    QQuickGraphsSurface::SurfaceVertex *self) {
  return &self->position;
}

//  writes the data member QVector3D
//      QQuickGraphsSurface::SurfaceVertex::position
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface13SurfaceVertex8position(
    QQuickGraphsSurface::SurfaceVertex *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member QVector2D QQuickGraphsSurface::SurfaceVertex::uv
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_19QQuickGraphsSurface13SurfaceVertex2uv(
    QQuickGraphsSurface::SurfaceVertex *self) {
  return &self->uv;
}

//  writes the data member QVector2D QQuickGraphsSurface::SurfaceVertex::uv
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface13SurfaceVertex2uv(
    QQuickGraphsSurface::SurfaceVertex *self,
    const QVector2D *value) {
  self->uv = *value;
}

//  reads the data member QPoint QQuickGraphsSurface::SurfaceVertex::coord
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_19QQuickGraphsSurface13SurfaceVertex5coord(
    QQuickGraphsSurface::SurfaceVertex *self) {
  return &self->coord;
}

//  writes the data member QPoint QQuickGraphsSurface::SurfaceVertex::coord
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsSurface13SurfaceVertex5coord(
    QQuickGraphsSurface::SurfaceVertex *self,
    const QPoint *value) {
  self->coord = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
