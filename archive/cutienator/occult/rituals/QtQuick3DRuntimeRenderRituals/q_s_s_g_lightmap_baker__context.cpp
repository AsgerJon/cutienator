//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglightmapbaker_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglightmapbaker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGLightmapBaker::Context::~Context()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGLightmapBaker7ContextD1Ev(
    QSSGLightmapBaker::Context *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGLightmapBaker::Context::Context()
extern "C" Q_DECL_EXPORT
QSSGLightmapBaker::Context *ritual_ZN17QSSGLightmapBaker7ContextC1Ev() {
  return new QSSGLightmapBaker::Context();
}

//  QSSGLightmapBaker::Context::Context(const QSSGLightmapBaker::Context
//      &other)
extern "C" Q_DECL_EXPORT
QSSGLightmapBaker::Context *ritual_ZN17QSSGLightmapBaker7ContextC1ERKS0_(
    const QSSGLightmapBaker::Context *other) {
  return new QSSGLightmapBaker::Context(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLightmapBaker::Context, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLightmapBaker_Context() {
  return new QMetaType(QMetaType::fromType<QSSGLightmapBaker::Context>());
}
