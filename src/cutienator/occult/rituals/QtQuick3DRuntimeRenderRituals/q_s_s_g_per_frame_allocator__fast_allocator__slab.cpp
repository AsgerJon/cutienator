//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgperframeallocator_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgperframeallocator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGPerFrameAllocator::FastAllocator::Slab::Slab()
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator::FastAllocator::Slab *ritual_ZN21QSSGPerFrameAllocator13FastAllocator4SlabC1Ev() {
  return new QSSGPerFrameAllocator::FastAllocator::Slab();
}

//  QSSGPerFrameAllocator::FastAllocator::Slab::Slab(Slab *previous)
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator::FastAllocator::Slab *ritual_ZN21QSSGPerFrameAllocator13FastAllocator4SlabC1EPS1_(
    QSSGPerFrameAllocator::FastAllocator::Slab *previous) {
  return new QSSGPerFrameAllocator::FastAllocator::Slab(previous);
}

//  reads the data member Slab *
//      QSSGPerFrameAllocator::FastAllocator::Slab::next
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator::FastAllocator::Slab *ritual_get_21QSSGPerFrameAllocator13FastAllocator4Slab4next(
    QSSGPerFrameAllocator::FastAllocator::Slab *self) {
  return self->next;
}

//  writes the data member Slab *
//      QSSGPerFrameAllocator::FastAllocator::Slab::next
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGPerFrameAllocator13FastAllocator4Slab4next(
    QSSGPerFrameAllocator::FastAllocator::Slab *self,
    QSSGPerFrameAllocator::FastAllocator::Slab *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGPerFrameAllocator::FastAllocator::Slab::~Slab()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGPerFrameAllocator13FastAllocator4SlabD1Ev(
    QSSGPerFrameAllocator::FastAllocator::Slab *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGPerFrameAllocator::FastAllocator::Slab, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGPerFrameAllocator_FastAllocator_Slab() {
  return new QMetaType(QMetaType::fromType<QSSGPerFrameAllocator::FastAllocator::Slab>());
}
