//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/triangleboundingvolume_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/triangleboundingvolume_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::TriangleBoundingVolume::~TriangleBoundingVolume()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render22TriangleBoundingVolumeD1Ev(
    Qt3DRender::Render::TriangleBoundingVolume *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtGui/qvectornd.h>

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::TriangleBoundingVolume::m_id
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render22TriangleBoundingVolume4m_id(
    Qt3DRender::Render::TriangleBoundingVolume *self) {
  return &self->m_id;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::TriangleBoundingVolume::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render22TriangleBoundingVolume4m_id(
    Qt3DRender::Render::TriangleBoundingVolume *self,
    const Qt3DCore::QNodeId *value) {
  self->m_id = *value;
}

//  reads the data member Vector3D
//      Qt3DRender::Render::TriangleBoundingVolume::m_a
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender6Render22TriangleBoundingVolume3m_a(
    Qt3DRender::Render::TriangleBoundingVolume *self) {
  return &self->m_a;
}

//  writes the data member Vector3D
//      Qt3DRender::Render::TriangleBoundingVolume::m_a
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render22TriangleBoundingVolume3m_a(
    Qt3DRender::Render::TriangleBoundingVolume *self,
    const QVector3D *value) {
  self->m_a = *value;
}

//  reads the data member Vector3D
//      Qt3DRender::Render::TriangleBoundingVolume::m_b
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender6Render22TriangleBoundingVolume3m_b(
    Qt3DRender::Render::TriangleBoundingVolume *self) {
  return &self->m_b;
}

//  writes the data member Vector3D
//      Qt3DRender::Render::TriangleBoundingVolume::m_b
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render22TriangleBoundingVolume3m_b(
    Qt3DRender::Render::TriangleBoundingVolume *self,
    const QVector3D *value) {
  self->m_b = *value;
}

//  reads the data member Vector3D
//      Qt3DRender::Render::TriangleBoundingVolume::m_c
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender6Render22TriangleBoundingVolume3m_c(
    Qt3DRender::Render::TriangleBoundingVolume *self) {
  return &self->m_c;
}

//  writes the data member Vector3D
//      Qt3DRender::Render::TriangleBoundingVolume::m_c
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render22TriangleBoundingVolume3m_c(
    Qt3DRender::Render::TriangleBoundingVolume *self,
    const QVector3D *value) {
  self->m_c = *value;
}
