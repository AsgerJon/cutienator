//  Written by dev_tooling.RitualGenerator from the records of QtQuickParticl
//  es/6.12.0/QtQuickParticles/private/qquickparticlesystem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickParticles/private/qtquickparticlesglobal_p.h>
#include <QtQuickParticles/QtQuickParticles>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickParticles/private/qquickparticlesystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4util_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickParticleGroupData::FreeList::FreeList()
extern "C" Q_DECL_EXPORT
QQuickParticleGroupData::FreeList *ritual_ZN23QQuickParticleGroupData8FreeListC1Ev() {
  return new QQuickParticleGroupData::FreeList();
}

//  void QQuickParticleGroupData::FreeList::resize(int newSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickParticleGroupData8FreeList6resizeEi(
    QQuickParticleGroupData::FreeList *self,
    int newSize) {
  self->resize(newSize);
}

//  void QQuickParticleGroupData::FreeList::free(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickParticleGroupData8FreeList4freeEi(
    QQuickParticleGroupData::FreeList *self,
    int index) {
  self->free(index);
}

//  int QQuickParticleGroupData::FreeList::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QQuickParticleGroupData8FreeList5countEv(
    const QQuickParticleGroupData::FreeList *self) {
  return self->count();
}

//  bool QQuickParticleGroupData::FreeList::hasUnusedEntries() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQuickParticleGroupData8FreeList16hasUnusedEntriesEv(
    const QQuickParticleGroupData::FreeList *self) {
  return self->hasUnusedEntries();
}

//  int QQuickParticleGroupData::FreeList::alloc()
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQuickParticleGroupData8FreeList5allocEv(
    QQuickParticleGroupData::FreeList *self) {
  return self->alloc();
}

//  reads the data member QV4::BitVector
//      QQuickParticleGroupData::FreeList::isUnused
extern "C" Q_DECL_EXPORT
QV4::BitVector *ritual_get_23QQuickParticleGroupData8FreeList8isUnused(
    QQuickParticleGroupData::FreeList *self) {
  return &self->isUnused;
}

//  writes the data member QV4::BitVector
//      QQuickParticleGroupData::FreeList::isUnused
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickParticleGroupData8FreeList8isUnused(
    QQuickParticleGroupData::FreeList *self,
    const QV4::BitVector *value) {
  self->isUnused = *value;
}

//  reads the data member unsigned int
//      QQuickParticleGroupData::FreeList::firstUnused
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_23QQuickParticleGroupData8FreeList11firstUnused(
    QQuickParticleGroupData::FreeList *self) {
  return self->firstUnused;
}

//  writes the data member unsigned int
//      QQuickParticleGroupData::FreeList::firstUnused
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickParticleGroupData8FreeList11firstUnused(
    QQuickParticleGroupData::FreeList *self,
    unsigned int value) {
  self->firstUnused = value;
}

//  reads the data member int QQuickParticleGroupData::FreeList::allocated
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuickParticleGroupData8FreeList9allocated(
    QQuickParticleGroupData::FreeList *self) {
  return self->allocated;
}

//  writes the data member int QQuickParticleGroupData::FreeList::allocated
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickParticleGroupData8FreeList9allocated(
    QQuickParticleGroupData::FreeList *self,
    int value) {
  self->allocated = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickParticleGroupData::FreeList::~FreeList()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickParticleGroupData8FreeListD1Ev(
    QQuickParticleGroupData::FreeList *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickParticleGroupData::FreeList, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickParticleGroupData_FreeList() {
  return new QMetaType(QMetaType::fromType<QQuickParticleGroupData::FreeList>());
}
