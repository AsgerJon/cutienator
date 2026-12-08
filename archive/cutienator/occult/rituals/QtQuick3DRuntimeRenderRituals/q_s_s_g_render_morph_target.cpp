//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendermorphtarget_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendermorphtarget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderMorphTarget::QSSGRenderMorphTarget()
extern "C" Q_DECL_EXPORT
QSSGRenderMorphTarget *ritual_ZN21QSSGRenderMorphTargetC1Ev() {
  return new QSSGRenderMorphTarget();
}

//  QSSGRenderMorphTarget::~QSSGRenderMorphTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRenderMorphTargetD1Ev(QSSGRenderMorphTarget *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member float QSSGRenderMorphTarget::weight
extern "C" Q_DECL_EXPORT
float ritual_get_21QSSGRenderMorphTarget6weight(
    QSSGRenderMorphTarget *self) {
  return self->weight;
}

//  writes the data member float QSSGRenderMorphTarget::weight
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderMorphTarget6weight(
    QSSGRenderMorphTarget *self,
    float value) {
  self->weight = value;
}

//  reads the data member InputAttributes QSSGRenderMorphTarget::attributes
extern "C" Q_DECL_EXPORT
int ritual_get_21QSSGRenderMorphTarget10attributes(
    QSSGRenderMorphTarget *self) {
  return static_cast<int>(self->attributes.toInt());
}

//  writes the data member InputAttributes QSSGRenderMorphTarget::attributes
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderMorphTarget10attributes(
    QSSGRenderMorphTarget *self,
    int value) {
  self->attributes = QFlags<QSSGRenderMorphTarget::InputAttribute>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderMorphTarget, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderMorphTarget() {
  return new QMetaType(QMetaType::fromType<QSSGRenderMorphTarget>());
}
