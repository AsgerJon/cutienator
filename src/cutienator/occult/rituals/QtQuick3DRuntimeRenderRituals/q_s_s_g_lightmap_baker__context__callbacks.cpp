//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglightmapbaker_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglightmapbaker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGLightmapBaker::Context::Callbacks::~Callbacks()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGLightmapBaker7Context9CallbacksD1Ev(
    QSSGLightmapBaker::Context::Callbacks *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGLightmapBaker::Context::Callbacks::Callbacks()
extern "C" Q_DECL_EXPORT
QSSGLightmapBaker::Context::Callbacks *ritual_ZN17QSSGLightmapBaker7Context9CallbacksC1Ev() {
  return new QSSGLightmapBaker::Context::Callbacks();
}

//  QSSGLightmapBaker::Context::Callbacks::Callbacks(const
//      QSSGLightmapBaker::Context::Callbacks &other)
extern "C" Q_DECL_EXPORT
QSSGLightmapBaker::Context::Callbacks *ritual_ZN17QSSGLightmapBaker7Context9CallbacksC1ERKS1_(
    const QSSGLightmapBaker::Context::Callbacks *other) {
  return new QSSGLightmapBaker::Context::Callbacks(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLightmapBaker::Context::Callbacks, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLightmapBaker_Context_Callbacks() {
  return new QMetaType(QMetaType::fromType<QSSGLightmapBaker::Context::Callbacks>());
}
