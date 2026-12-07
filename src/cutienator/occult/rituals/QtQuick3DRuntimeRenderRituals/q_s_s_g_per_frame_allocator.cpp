//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgperframeallocator_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgperframeallocator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGPerFrameAllocator::QSSGPerFrameAllocator()
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator *ritual_ZN21QSSGPerFrameAllocatorC1Ev() {
  return new QSSGPerFrameAllocator();
}

//  void *QSSGPerFrameAllocator::allocate(size_t size)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QSSGPerFrameAllocator8allocateEm(
    QSSGPerFrameAllocator *self,
    size_t size) {
  return self->allocate(size);
}

//  void QSSGPerFrameAllocator::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGPerFrameAllocator5resetEv(QSSGPerFrameAllocator *self) {
  self->reset();
}

//  QSSGPerFrameAllocator::~QSSGPerFrameAllocator()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGPerFrameAllocatorD1Ev(QSSGPerFrameAllocator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGPerFrameAllocator::QSSGPerFrameAllocator(const QSSGPerFrameAllocator
//      &other)
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator *ritual_ZN21QSSGPerFrameAllocatorC1ERKS_(
    const QSSGPerFrameAllocator *other) {
  return new QSSGPerFrameAllocator(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member FastAllocator
//      QSSGPerFrameAllocator::m_fastAllocator
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator::FastAllocator *ritual_get_21QSSGPerFrameAllocator15m_fastAllocator(
    QSSGPerFrameAllocator *self) {
  return &self->m_fastAllocator;
}

//  writes the data member FastAllocator
//      QSSGPerFrameAllocator::m_fastAllocator
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGPerFrameAllocator15m_fastAllocator(
    QSSGPerFrameAllocator *self,
    const QSSGPerFrameAllocator::FastAllocator *value) {
  self->m_fastAllocator = *value;
}

//  reads the data member LargeAllocator
//      QSSGPerFrameAllocator::m_largeAllocator
extern "C" Q_DECL_EXPORT
QSSGPerFrameAllocator::LargeAllocator *ritual_get_21QSSGPerFrameAllocator16m_largeAllocator(
    QSSGPerFrameAllocator *self) {
  return &self->m_largeAllocator;
}

//  writes the data member LargeAllocator
//      QSSGPerFrameAllocator::m_largeAllocator
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGPerFrameAllocator16m_largeAllocator(
    QSSGPerFrameAllocator *self,
    const QSSGPerFrameAllocator::LargeAllocator *value) {
  self->m_largeAllocator = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGPerFrameAllocator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGPerFrameAllocator() {
  return new QMetaType(QMetaType::fromType<QSSGPerFrameAllocator>());
}
