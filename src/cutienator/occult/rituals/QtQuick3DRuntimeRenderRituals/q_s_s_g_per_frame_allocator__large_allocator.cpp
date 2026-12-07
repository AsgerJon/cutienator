//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgperframeallocator_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgperframeallocator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGPerFrameAllocator::LargeAllocator::LargeAllocator()
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator::LargeAllocator *ritual_ZN21QSSGPerFrameAllocator14LargeAllocatorC1Ev() {
  return new QSSGPerFrameAllocator::LargeAllocator();
}

//  QSSGPerFrameAllocator::LargeAllocator::~LargeAllocator()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGPerFrameAllocator14LargeAllocatorD1Ev(
    QSSGPerFrameAllocator::LargeAllocator *self) {
  delete self;
}

//  void QSSGPerFrameAllocator::LargeAllocator::deallocateAll()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGPerFrameAllocator14LargeAllocator13deallocateAllEv(
    QSSGPerFrameAllocator::LargeAllocator *self) {
  self->deallocateAll();
}

//  void *QSSGPerFrameAllocator::LargeAllocator::allocate(size_t size)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QSSGPerFrameAllocator14LargeAllocator8allocateEm(
    QSSGPerFrameAllocator::LargeAllocator *self,
    size_t size) {
  return self->allocate(size);
}

//  reads the data member Slab *
//      QSSGPerFrameAllocator::LargeAllocator::current
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator::LargeAllocator::Slab *ritual_get_21QSSGPerFrameAllocator14LargeAllocator7current(
    QSSGPerFrameAllocator::LargeAllocator *self) {
  return self->current;
}

//  writes the data member Slab *
//      QSSGPerFrameAllocator::LargeAllocator::current
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGPerFrameAllocator14LargeAllocator7current(
    QSSGPerFrameAllocator::LargeAllocator *self,
    QSSGPerFrameAllocator::LargeAllocator::Slab *value) {
  self->current = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGPerFrameAllocator::LargeAllocator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGPerFrameAllocator_LargeAllocator() {
  return new QMetaType(QMetaType::fromType<QSSGPerFrameAllocator::LargeAllocator>());
}
