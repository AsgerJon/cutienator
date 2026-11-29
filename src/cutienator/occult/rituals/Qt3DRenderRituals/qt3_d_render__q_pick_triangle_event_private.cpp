//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qpicktriangleevent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qpicktriangleevent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QPickTriangleEventPrivate::QPickTriangleEventPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickTriangleEventPrivate *ritual_ZN10Qt3DRender25QPickTriangleEventPrivateC1Ev() {
  return new Qt3DRender::QPickTriangleEventPrivate();
}

//  const QPickTriangleEventPrivate
//      *Qt3DRender::QPickTriangleEventPrivate::get(const QPickTriangleEvent
//      *ev)
extern "C" Q_DECL_EXPORT
const Qt3DRender::QPickTriangleEventPrivate *ritual_ZN10Qt3DRender25QPickTriangleEventPrivate3getEPKNS_18QPickTriangleEventE(
    const Qt3DRender::QPickTriangleEvent *ev) {
  return Qt3DRender::QPickTriangleEventPrivate::get(ev);
}

//  QPickTriangleEvent *Qt3DRender::QPickTriangleEventPrivate::clone() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickTriangleEvent *ritual_ZNK10Qt3DRender25QPickTriangleEventPrivate5cloneEv(
    const Qt3DRender::QPickTriangleEventPrivate *self) {
  return self->clone();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  reads the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_triangleIndex
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender25QPickTriangleEventPrivate15m_triangleIndex(
    Qt3DRender::QPickTriangleEventPrivate *self) {
  return self->m_triangleIndex;
}

//  writes the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_triangleIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QPickTriangleEventPrivate15m_triangleIndex(
    Qt3DRender::QPickTriangleEventPrivate *self,
    uint value) {
  self->m_triangleIndex = value;
}

//  reads the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_vertex1Index
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender25QPickTriangleEventPrivate14m_vertex1Index(
    Qt3DRender::QPickTriangleEventPrivate *self) {
  return self->m_vertex1Index;
}

//  writes the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_vertex1Index
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QPickTriangleEventPrivate14m_vertex1Index(
    Qt3DRender::QPickTriangleEventPrivate *self,
    uint value) {
  self->m_vertex1Index = value;
}

//  reads the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_vertex2Index
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender25QPickTriangleEventPrivate14m_vertex2Index(
    Qt3DRender::QPickTriangleEventPrivate *self) {
  return self->m_vertex2Index;
}

//  writes the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_vertex2Index
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QPickTriangleEventPrivate14m_vertex2Index(
    Qt3DRender::QPickTriangleEventPrivate *self,
    uint value) {
  self->m_vertex2Index = value;
}

//  reads the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_vertex3Index
extern "C" Q_DECL_EXPORT
uint ritual_get_10Qt3DRender25QPickTriangleEventPrivate14m_vertex3Index(
    Qt3DRender::QPickTriangleEventPrivate *self) {
  return self->m_vertex3Index;
}

//  writes the data member uint
//      Qt3DRender::QPickTriangleEventPrivate::m_vertex3Index
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QPickTriangleEventPrivate14m_vertex3Index(
    Qt3DRender::QPickTriangleEventPrivate *self,
    uint value) {
  self->m_vertex3Index = value;
}

//  reads the data member QVector3D
//      Qt3DRender::QPickTriangleEventPrivate::m_uvw
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender25QPickTriangleEventPrivate5m_uvw(
    Qt3DRender::QPickTriangleEventPrivate *self) {
  return &self->m_uvw;
}

//  writes the data member QVector3D
//      Qt3DRender::QPickTriangleEventPrivate::m_uvw
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QPickTriangleEventPrivate5m_uvw(
    Qt3DRender::QPickTriangleEventPrivate *self,
    const QVector3D *value) {
  self->m_uvw = *value;
}
