//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qraycastingservice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qraycastingservice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::~Query()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10RayCasting25QRayCastingServicePrivate5QueryD1Ev(
    Qt3DRender::RayCasting::QRayCastingServicePrivate::Query *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/qray3d_p.h>

//  Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::Query()
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRayCastingServicePrivate::Query *ritual_ZN10Qt3DRender10RayCasting25QRayCastingServicePrivate5QueryC1Ev() {
  return new Qt3DRender::RayCasting::QRayCastingServicePrivate::Query();
}

//  Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::Query(const
//      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRayCastingServicePrivate::Query *ritual_ZN10Qt3DRender10RayCasting25QRayCastingServicePrivate5QueryC1ERKS2_(
    const Qt3DRender::RayCasting::QRayCastingServicePrivate::Query *other) {
  return new Qt3DRender::RayCasting::QRayCastingServicePrivate::Query(
      *other);
}

//  reads the data member QQueryHandle
//      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::handle
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QQueryHandle ritual_get_10Qt3DRender10RayCasting25QRayCastingServicePrivate5Query6handle(
    Qt3DRender::RayCasting::QRayCastingServicePrivate::Query *self) {
  return self->handle;
}

//  writes the data member QQueryHandle
//      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::handle
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting25QRayCastingServicePrivate5Query6handle(
    Qt3DRender::RayCasting::QRayCastingServicePrivate::Query *self,
    Qt3DRender::RayCasting::QQueryHandle value) {
  self->handle = value;
}

//  reads the data member QRay3D
//      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::ray
extern "C" Q_DECL_EXPORT
Qt3DRender::RayCasting::QRay3D *ritual_get_10Qt3DRender10RayCasting25QRayCastingServicePrivate5Query3ray(
    Qt3DRender::RayCasting::QRayCastingServicePrivate::Query *self) {
  return &self->ray;
}

//  writes the data member QRay3D
//      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query::ray
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10RayCasting25QRayCastingServicePrivate5Query3ray(
    Qt3DRender::RayCasting::QRayCastingServicePrivate::Query *self,
    const Qt3DRender::RayCasting::QRay3D *value) {
  self->ray = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      Qt3DRender::RayCasting::QRayCastingServicePrivate::Query, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_RayCasting_QRayCastingServicePrivate_Query() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::RayCasting::QRayCastingServicePrivate::Query>());
}
