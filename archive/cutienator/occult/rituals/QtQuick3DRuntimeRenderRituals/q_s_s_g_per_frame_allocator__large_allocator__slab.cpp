//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgperframeallocator_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgperframeallocator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGPerFrameAllocator::LargeAllocator::Slab::Slab()
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator::LargeAllocator::Slab *ritual_ZN21QSSGPerFrameAllocator14LargeAllocator4SlabC1Ev() {
  return new QSSGPerFrameAllocator::LargeAllocator::Slab();
}

//  reads the data member Slab *
//      QSSGPerFrameAllocator::LargeAllocator::Slab::next
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator::LargeAllocator::Slab *ritual_get_21QSSGPerFrameAllocator14LargeAllocator4Slab4next(
    QSSGPerFrameAllocator::LargeAllocator::Slab *self) {
  return self->next;
}

//  writes the data member Slab *
//      QSSGPerFrameAllocator::LargeAllocator::Slab::next
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGPerFrameAllocator14LargeAllocator4Slab4next(
    QSSGPerFrameAllocator::LargeAllocator::Slab *self,
    QSSGPerFrameAllocator::LargeAllocator::Slab *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGPerFrameAllocator::LargeAllocator::Slab::~Slab()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGPerFrameAllocator14LargeAllocator4SlabD1Ev(
    QSSGPerFrameAllocator::LargeAllocator::Slab *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGPerFrameAllocator::LargeAllocator::Slab, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGPerFrameAllocator_LargeAllocator_Slab() {
  return new QMetaType(QMetaType::fromType<QSSGPerFrameAllocator::LargeAllocator::Slab>());
}
