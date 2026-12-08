//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qcollisionqueryresult_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qcollisionqueryresult_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::RayCasting::QCollisionQueryResultPrivate::~QCollisionQueryRes
//      ultPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10RayCasting28QCollisionQueryResultPrivateD1Ev(
    Qt3DRender::RayCasting::QCollisionQueryResultPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQueryHandle
//      Qt3DRender::RayCasting::QCollisionQueryResultPrivate::m_handle
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QQueryHandle ritual_get_10Qt3DRender10RayCasting28QCollisionQueryResultPrivate8m_handle(
    Qt3DRender::RayCasting::QCollisionQueryResultPrivate *self) {
  return self->m_handle;
}

//  writes the data member QQueryHandle
//      Qt3DRender::RayCasting::QCollisionQueryResultPrivate::m_handle
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting28QCollisionQueryResultPrivate8m_handle(
    Qt3DRender::RayCasting::QCollisionQueryResultPrivate *self,
    Qt3DRender::RayCasting::QQueryHandle value) {
  self->m_handle = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <Qt3DCore/qnodeid.h>
#include <QtGui/qvectornd.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qcollisionqueryresult_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/raycasting/qcollisionqueryresult.cpp, line 11, as _ZN10Qt3DRender10RayCasting28QCollisionQueryResultPrivateC1Ev
namespace Qt3DRender::RayCasting {
inline QCollisionQueryResultPrivate::QCollisionQueryResultPrivate()
    : QSharedData()
    , m_handle(0)
{
}
}  // namespace Qt3DRender::RayCasting

//  from ../qt3d/src/render/raycasting/qcollisionqueryresult.cpp, line 17, as _ZN10Qt3DRender10RayCasting28QCollisionQueryResultPrivateC1ERKS1_
namespace Qt3DRender::RayCasting {
inline QCollisionQueryResultPrivate::QCollisionQueryResultPrivate(const QCollisionQueryResultPrivate &copy)
    : QSharedData(copy)
    , m_handle(copy.m_handle)
    , m_hits(copy.m_hits)
{
}
}  // namespace Qt3DRender::RayCasting

//  from ../qt3d/src/render/raycasting/qcollisionqueryresult.cpp, line 30, as _ZN10Qt3DRender10RayCasting28QCollisionQueryResultPrivate9setHandleERKi
namespace Qt3DRender::RayCasting {
inline void QCollisionQueryResultPrivate::setHandle(const QQueryHandle &handle)
{
    m_handle = handle;
}
}  // namespace Qt3DRender::RayCasting

//  from ../qt3d/src/render/raycasting/qcollisionqueryresult.cpp, line 24, as _ZN10Qt3DRender10RayCasting28QCollisionQueryResultPrivate12addEntityHitEN8Qt3DCore7QNodeIdERK9QVector3DfS6_
namespace Qt3DRender::RayCasting {
inline void QCollisionQueryResultPrivate::addEntityHit(Qt3DCore::QNodeId entity, const Vector3D& intersection,
                                                float distance, const Vector3D& uvw)
{
    m_hits.emplace_back(entity, intersection, distance, uvw);
}
}  // namespace Qt3DRender::RayCasting

//  -----------------------------------------------------------------------

//  Qt3DRender::RayCasting::QCollisionQueryResultPrivate::QCollisionQueryResu
//      ltPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QCollisionQueryResultPrivate *ritual_ZN10Qt3DRender10RayCasting28QCollisionQueryResultPrivateC1Ev() {
  return new Qt3DRender::RayCasting::QCollisionQueryResultPrivate();
}

//  Qt3DRender::RayCasting::QCollisionQueryResultPrivate::QCollisionQueryResu
//      ltPrivate(const QCollisionQueryResultPrivate &copy)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QCollisionQueryResultPrivate *ritual_ZN10Qt3DRender10RayCasting28QCollisionQueryResultPrivateC1ERKS1_(
    const Qt3DRender::RayCasting::QCollisionQueryResultPrivate *copy) {
  return new Qt3DRender::RayCasting::QCollisionQueryResultPrivate(*copy);
}

//  void
//      Qt3DRender::RayCasting::QCollisionQueryResultPrivate::setHandle(const
//      QQueryHandle &handle)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10RayCasting28QCollisionQueryResultPrivate9setHandleERKi(
    Qt3DRender::RayCasting::QCollisionQueryResultPrivate *self,
    Qt3DRender::RayCasting::QQueryHandle handle) {
  self->setHandle(handle);
}

//  void Qt3DRender::RayCasting::QCollisionQueryResultPrivate::addEntityHit(Q
//      t3DCore::QNodeId entity, const Vector3D &intersection, float
//      distance, const Vector3D &uvw)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10RayCasting28QCollisionQueryResultPrivate12addEntityHitEN8Qt3DCore7QNodeIdERK9QVector3DfS6_(
    Qt3DRender::RayCasting::QCollisionQueryResultPrivate *self,
    const Qt3DCore::QNodeId *entity,
    const QVector3D *intersection,
    float distance,
    const QVector3D *uvw) {
  self->addEntityHit(*entity, Vector3D(*intersection), distance, Vector3D(*uvw));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::RayCasting::QCollisionQueryResultPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_RayCasting_QCollisionQueryResultPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::RayCasting::QCollisionQueryResultPrivate>());
}
