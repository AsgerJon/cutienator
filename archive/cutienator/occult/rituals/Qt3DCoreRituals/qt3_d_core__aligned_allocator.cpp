//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qresourcemanager_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qresourcemanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void *Qt3DCore::AlignedAllocator::allocate(uint size)
extern "C" Q_DECL_EXPORT
void *ritual_ZN8Qt3DCore16AlignedAllocator8allocateEj(uint size) {
  return Qt3DCore::AlignedAllocator::allocate(size);
}

//  void Qt3DCore::AlignedAllocator::release(void *p)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore16AlignedAllocator7releaseEPv(void *p) {
  Qt3DCore::AlignedAllocator::release(p);
}

//  Qt3DCore::AlignedAllocator::~AlignedAllocator()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore16AlignedAllocatorD1Ev(
    Qt3DCore::AlignedAllocator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::AlignedAllocator::AlignedAllocator()
extern "C" Q_DECL_EXPORT
Qt3DCore::AlignedAllocator *ritual_ZN8Qt3DCore16AlignedAllocatorC1Ev() {
  return new Qt3DCore::AlignedAllocator();
}

//  Qt3DCore::AlignedAllocator::AlignedAllocator(const
//      Qt3DCore::AlignedAllocator &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::AlignedAllocator *ritual_ZN8Qt3DCore16AlignedAllocatorC1ERKS0_(
    const Qt3DCore::AlignedAllocator *other) {
  return new Qt3DCore::AlignedAllocator(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::AlignedAllocator, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_AlignedAllocator() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::AlignedAllocator>());
}
