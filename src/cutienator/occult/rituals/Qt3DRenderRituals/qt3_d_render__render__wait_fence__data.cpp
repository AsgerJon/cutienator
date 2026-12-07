//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/waitfence_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/waitfence_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::WaitFence::Data::~Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render9WaitFence4DataD1Ev(
    Qt3DRender::Render::WaitFence::Data *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>

//  Qt3DRender::Render::WaitFence::Data::Data()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::WaitFence::Data *ritual_ZN10Qt3DRender6Render9WaitFence4DataC1Ev() {
  return new Qt3DRender::Render::WaitFence::Data();
}

//  Qt3DRender::Render::WaitFence::Data::Data(const
//      Qt3DRender::Render::WaitFence::Data &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::WaitFence::Data *ritual_ZN10Qt3DRender6Render9WaitFence4DataC1ERKS2_(
    const Qt3DRender::Render::WaitFence::Data *other) {
  return new Qt3DRender::Render::WaitFence::Data(*other);
}

//  reads the data member QWaitFence::HandleType
//      Qt3DRender::Render::WaitFence::Data::handleType
extern "C" Q_DECL_EXPORT
Qt3DRender::QWaitFence::HandleType ritual_get_10Qt3DRender6Render9WaitFence4Data10handleType(
    Qt3DRender::Render::WaitFence::Data *self) {
  return self->handleType;
}

//  writes the data member QWaitFence::HandleType
//      Qt3DRender::Render::WaitFence::Data::handleType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9WaitFence4Data10handleType(
    Qt3DRender::Render::WaitFence::Data *self,
    Qt3DRender::QWaitFence::HandleType value) {
  self->handleType = value;
}

//  reads the data member QVariant
//      Qt3DRender::Render::WaitFence::Data::handle
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_10Qt3DRender6Render9WaitFence4Data6handle(
    Qt3DRender::Render::WaitFence::Data *self) {
  return &self->handle;
}

//  writes the data member QVariant
//      Qt3DRender::Render::WaitFence::Data::handle
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9WaitFence4Data6handle(
    Qt3DRender::Render::WaitFence::Data *self,
    const QVariant *value) {
  self->handle = *value;
}

//  reads the data member bool Qt3DRender::Render::WaitFence::Data::waitOnCPU
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render9WaitFence4Data9waitOnCPU(
    Qt3DRender::Render::WaitFence::Data *self) {
  return self->waitOnCPU;
}

//  writes the data member bool
//      Qt3DRender::Render::WaitFence::Data::waitOnCPU
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9WaitFence4Data9waitOnCPU(
    Qt3DRender::Render::WaitFence::Data *self,
    bool value) {
  self->waitOnCPU = value;
}

//  reads the data member quint64
//      Qt3DRender::Render::WaitFence::Data::timeout
extern "C" Q_DECL_EXPORT
quint64 ritual_get_10Qt3DRender6Render9WaitFence4Data7timeout(
    Qt3DRender::Render::WaitFence::Data *self) {
  return self->timeout;
}

//  writes the data member quint64
//      Qt3DRender::Render::WaitFence::Data::timeout
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render9WaitFence4Data7timeout(
    Qt3DRender::Render::WaitFence::Data *self,
    quint64 value) {
  self->timeout = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::WaitFence::Data, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_WaitFence_Data() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::WaitFence::Data>());
}
