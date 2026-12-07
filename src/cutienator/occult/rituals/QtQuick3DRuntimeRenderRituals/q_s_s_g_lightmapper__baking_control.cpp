//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglightmapper_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglightmapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGLightmapper::BakingControl::~BakingControl()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSSGLightmapper13BakingControlD1Ev(
    QSSGLightmapper::BakingControl *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGLightmapper::BakingControl::BakingControl()
extern "C" Q_DECL_EXPORT
QSSGLightmapper::BakingControl *ritual_ZN15QSSGLightmapper13BakingControlC1Ev() {
  return new QSSGLightmapper::BakingControl();
}

//  QSSGLightmapper::BakingControl::BakingControl(const
//      QSSGLightmapper::BakingControl &other)
extern "C" Q_DECL_EXPORT
QSSGLightmapper::BakingControl *ritual_ZN15QSSGLightmapper13BakingControlC1ERKS0_(
    const QSSGLightmapper::BakingControl *other) {
  return new QSSGLightmapper::BakingControl(*other);
}

//  reads the data member bool QSSGLightmapper::BakingControl::cancelled
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGLightmapper13BakingControl9cancelled(
    QSSGLightmapper::BakingControl *self) {
  return self->cancelled;
}

//  writes the data member bool QSSGLightmapper::BakingControl::cancelled
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGLightmapper13BakingControl9cancelled(
    QSSGLightmapper::BakingControl *self,
    bool value) {
  self->cancelled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGLightmapper::BakingControl, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGLightmapper_BakingControl() {
  return new QMetaType(QMetaType::fromType<QSSGLightmapper::BakingControl>());
}
