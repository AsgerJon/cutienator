//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qsysteminformationservice_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DCore/6.12.0/Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/6.12.0/Qt3DCore/private/qsysteminformationservice_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::JobId::JobId()
extern "C" Q_DECL_EXPORT
Qt3DCore::JobId *ritual_ZN8Qt3DCore5JobIdC1Ev() {
  return new Qt3DCore::JobId();
}

//  Qt3DCore::JobId::JobId(quint32 t, quint32 i)
extern "C" Q_DECL_EXPORT
Qt3DCore::JobId *ritual_ZN8Qt3DCore5JobIdC1Ejj(quint32 t, quint32 i) {
  return new Qt3DCore::JobId(t, i);
}

//  Qt3DCore::JobId::~JobId()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5JobIdD1Ev(Qt3DCore::JobId *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::JobId::JobId(const Qt3DCore::JobId &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::JobId *ritual_ZN8Qt3DCore5JobIdC1ERKS0_(
    const Qt3DCore::JobId *other) {
  return new Qt3DCore::JobId(*other);
}

//  reads the data member quint64 Qt3DCore::JobId::id
extern "C" Q_DECL_EXPORT
quint64 ritual_get_8Qt3DCore5JobId2id(Qt3DCore::JobId *self) {
  return self->id;
}

//  writes the data member quint64 Qt3DCore::JobId::id
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore5JobId2id(Qt3DCore::JobId *self, quint64 value) {
  self->id = value;
}
