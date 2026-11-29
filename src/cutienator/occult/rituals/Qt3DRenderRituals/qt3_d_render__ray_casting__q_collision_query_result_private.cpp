//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qcollisionqueryresult_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qcollisionqueryresult_p.h>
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
