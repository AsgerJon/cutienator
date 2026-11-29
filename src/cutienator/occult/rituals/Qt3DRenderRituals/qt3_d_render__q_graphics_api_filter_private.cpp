//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qgraphicsapifilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qgraphicsapifilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QGraphicsApiFilterPrivate::QGraphicsApiFilterPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QGraphicsApiFilterPrivate *ritual_ZN10Qt3DRender25QGraphicsApiFilterPrivateC1Ev() {
  return new Qt3DRender::QGraphicsApiFilterPrivate();
}

//  QGraphicsApiFilterPrivate
//      *Qt3DRender::QGraphicsApiFilterPrivate::get(QGraphicsApiFilter *q)
extern "C" Q_DECL_EXPORT
Qt3DRender::QGraphicsApiFilterPrivate *ritual_ZN10Qt3DRender25QGraphicsApiFilterPrivate3getEPNS_18QGraphicsApiFilterE(
    Qt3DRender::QGraphicsApiFilter *q) {
  return Qt3DRender::QGraphicsApiFilterPrivate::get(q);
}

//  const QGraphicsApiFilterPrivate
//      *Qt3DRender::QGraphicsApiFilterPrivate::get(const QGraphicsApiFilter
//      *q)
extern "C" Q_DECL_EXPORT
const Qt3DRender::QGraphicsApiFilterPrivate *ritual_ZN10Qt3DRender25QGraphicsApiFilterPrivate3getEPKNS_18QGraphicsApiFilterE(
    const Qt3DRender::QGraphicsApiFilter *q) {
  return Qt3DRender::QGraphicsApiFilterPrivate::get(q);
}

//  QGraphicsApiFilter *Qt3DRender::QGraphicsApiFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QGraphicsApiFilter *ritual_ZN10Qt3DRender25QGraphicsApiFilterPrivate6q_funcEv(
    Qt3DRender::QGraphicsApiFilterPrivate *self) {
  return self->q_func();
}

//  const QGraphicsApiFilter *Qt3DRender::QGraphicsApiFilterPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QGraphicsApiFilter *ritual_ZNK10Qt3DRender25QGraphicsApiFilterPrivate6q_funcEv(
    const Qt3DRender::QGraphicsApiFilterPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member GraphicsApiFilterData
//      Qt3DRender::QGraphicsApiFilterPrivate::m_data
extern "C" Q_DECL_EXPORT
Qt3DRender::GraphicsApiFilterData *ritual_get_10Qt3DRender25QGraphicsApiFilterPrivate6m_data(
    Qt3DRender::QGraphicsApiFilterPrivate *self) {
  return &self->m_data;
}

//  writes the data member GraphicsApiFilterData
//      Qt3DRender::QGraphicsApiFilterPrivate::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QGraphicsApiFilterPrivate6m_data(
    Qt3DRender::QGraphicsApiFilterPrivate *self,
    const Qt3DRender::GraphicsApiFilterData *value) {
  self->m_data = *value;
}
