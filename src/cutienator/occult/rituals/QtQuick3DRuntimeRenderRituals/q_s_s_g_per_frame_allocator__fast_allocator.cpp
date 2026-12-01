//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgperframeallocator_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgperframeallocator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGPerFrameAllocator::FastAllocator::FastAllocator()
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator::FastAllocator *ritual_ZN21QSSGPerFrameAllocator13FastAllocatorC1Ev() {
  return new QSSGPerFrameAllocator::FastAllocator();
}

//  QSSGPerFrameAllocator::FastAllocator::~FastAllocator()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGPerFrameAllocator13FastAllocatorD1Ev(
    QSSGPerFrameAllocator::FastAllocator *self) {
  delete self;
}

//  void *QSSGPerFrameAllocator::FastAllocator::allocate(size_t size)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QSSGPerFrameAllocator13FastAllocator8allocateEm(
    QSSGPerFrameAllocator::FastAllocator *self,
    size_t size) {
  return self->allocate(size);
}

//  void QSSGPerFrameAllocator::FastAllocator::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGPerFrameAllocator13FastAllocator5resetEv(
    QSSGPerFrameAllocator::FastAllocator *self) {
  self->reset();
}

//  reads the data member Slab * QSSGPerFrameAllocator::FastAllocator::first
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator::FastAllocator::Slab *ritual_get_21QSSGPerFrameAllocator13FastAllocator5first(
    QSSGPerFrameAllocator::FastAllocator *self) {
  return self->first;
}

//  writes the data member Slab * QSSGPerFrameAllocator::FastAllocator::first
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGPerFrameAllocator13FastAllocator5first(
    QSSGPerFrameAllocator::FastAllocator *self,
    QSSGPerFrameAllocator::FastAllocator::Slab *value) {
  self->first = value;
}

//  reads the data member Slab *
//      QSSGPerFrameAllocator::FastAllocator::current
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator::FastAllocator::Slab *ritual_get_21QSSGPerFrameAllocator13FastAllocator7current(
    QSSGPerFrameAllocator::FastAllocator *self) {
  return self->current;
}

//  writes the data member Slab *
//      QSSGPerFrameAllocator::FastAllocator::current
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGPerFrameAllocator13FastAllocator7current(
    QSSGPerFrameAllocator::FastAllocator *self,
    QSSGPerFrameAllocator::FastAllocator::Slab *value) {
  self->current = value;
}

//  reads the data member size_t QSSGPerFrameAllocator::FastAllocator::offset
extern "C" Q_DECL_EXPORT
size_t ritual_get_21QSSGPerFrameAllocator13FastAllocator6offset(
    QSSGPerFrameAllocator::FastAllocator *self) {
  return self->offset;
}

//  writes the data member size_t
//      QSSGPerFrameAllocator::FastAllocator::offset
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGPerFrameAllocator13FastAllocator6offset(
    QSSGPerFrameAllocator::FastAllocator *self,
    size_t value) {
  self->offset = value;
}
