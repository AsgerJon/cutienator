//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGAllocateBufferFlags::QSSGAllocateBufferFlags(quint32 inValues)
extern "C" Q_DECL_EXPORT
QSSGAllocateBufferFlags *ritual_ZN23QSSGAllocateBufferFlagsC1Ej(
    quint32 inValues) {
  return new QSSGAllocateBufferFlags(inValues);
}

//  QSSGAllocateBufferFlags::QSSGAllocateBufferFlags()
extern "C" Q_DECL_EXPORT
QSSGAllocateBufferFlags *ritual_ZN23QSSGAllocateBufferFlagsC1Ev() {
  return new QSSGAllocateBufferFlags();
}

//  void QSSGAllocateBufferFlags::setSceneLifetime(bool inValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGAllocateBufferFlags16setSceneLifetimeEb(
    QSSGAllocateBufferFlags *self,
    bool inValue) {
  self->setSceneLifetime(inValue);
}

//  bool QSSGAllocateBufferFlags::isSceneLifetime() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QSSGAllocateBufferFlags15isSceneLifetimeEv(
    const QSSGAllocateBufferFlags *self) {
  return self->isSceneLifetime();
}

//  QSSGAllocateBufferFlags::~QSSGAllocateBufferFlags()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGAllocateBufferFlagsD1Ev(QSSGAllocateBufferFlags *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGAllocateBufferFlags::QSSGAllocateBufferFlags(const
//      QSSGAllocateBufferFlags &other)
extern "C" Q_DECL_EXPORT
QSSGAllocateBufferFlags *ritual_ZN23QSSGAllocateBufferFlagsC1ERKS_(
    const QSSGAllocateBufferFlags *other) {
  return new QSSGAllocateBufferFlags(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGAllocateBufferFlags, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGAllocateBufferFlags() {
  return new QMetaType(QMetaType::fromType<QSSGAllocateBufferFlags>());
}
