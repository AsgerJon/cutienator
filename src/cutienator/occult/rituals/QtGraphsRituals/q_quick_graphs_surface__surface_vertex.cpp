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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  QList<QQuickGraphsSurface::SurfaceVertex>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsSurface::SurfaceVertex> *ritual_list_make_QQuickGraphsSurface__SurfaceVertex() {
  return new QList<QQuickGraphsSurface::SurfaceVertex>();
}

//  void QList<QQuickGraphsSurface::SurfaceVertex>::append(const
//      QQuickGraphsSurface::SurfaceVertex &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickGraphsSurface__SurfaceVertex(
    QList<QQuickGraphsSurface::SurfaceVertex> *self,
    const QQuickGraphsSurface::SurfaceVertex *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickGraphsSurface::SurfaceVertex>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickGraphsSurface__SurfaceVertex(
    const QList<QQuickGraphsSurface::SurfaceVertex> *self) {
  return self->size();
}

//  const QQuickGraphsSurface::SurfaceVertex
//      &QList<QQuickGraphsSurface::SurfaceVertex>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickGraphsSurface::SurfaceVertex *ritual_list_at_QQuickGraphsSurface__SurfaceVertex(
    const QList<QQuickGraphsSurface::SurfaceVertex> *self,
    long long index) {
  return new QQuickGraphsSurface::SurfaceVertex(self->at(index));
}

//  QList<QQuickGraphsSurface::SurfaceVertex>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickGraphsSurface__SurfaceVertex(
    QList<QQuickGraphsSurface::SurfaceVertex> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  QQuickGraphsSurface::SurfaceVertex::~SurfaceVertex()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsSurface13SurfaceVertexD1Ev(
    QQuickGraphsSurface::SurfaceVertex *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
