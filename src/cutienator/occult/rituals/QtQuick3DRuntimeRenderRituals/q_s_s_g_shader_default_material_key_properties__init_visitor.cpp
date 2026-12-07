//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderDefaultMaterialKeyProperties::InitVisitor::~InitVisitor()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QSSGShaderDefaultMaterialKeyProperties11InitVisitorD1Ev(
    QSSGShaderDefaultMaterialKeyProperties::InitVisitor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderDefaultMaterialKeyProperties::InitVisitor::InitVisitor()
extern "C" Q_DECL_EXPORT
QSSGShaderDefaultMaterialKeyProperties::InitVisitor *ritual_ZN38QSSGShaderDefaultMaterialKeyProperties11InitVisitorC1Ev() {
  return new QSSGShaderDefaultMaterialKeyProperties::InitVisitor();
}

//  QSSGShaderDefaultMaterialKeyProperties::InitVisitor::InitVisitor(const
//      QSSGShaderDefaultMaterialKeyProperties::InitVisitor &other)
extern "C" Q_DECL_EXPORT
QSSGShaderDefaultMaterialKeyProperties::InitVisitor *ritual_ZN38QSSGShaderDefaultMaterialKeyProperties11InitVisitorC1ERKS0_(
    const QSSGShaderDefaultMaterialKeyProperties::InitVisitor *other) {
  return new QSSGShaderDefaultMaterialKeyProperties::InitVisitor(*other);
}

//  reads the data member OffsetVisitor
//      QSSGShaderDefaultMaterialKeyProperties::InitVisitor::offsetVisitor
extern "C" Q_DECL_EXPORT
QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor *ritual_get_38QSSGShaderDefaultMaterialKeyProperties11InitVisitor13offsetVisitor(
    QSSGShaderDefaultMaterialKeyProperties::InitVisitor *self) {
  return &self->offsetVisitor;
}

//  writes the data member OffsetVisitor
//      QSSGShaderDefaultMaterialKeyProperties::InitVisitor::offsetVisitor
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties11InitVisitor13offsetVisitor(
    QSSGShaderDefaultMaterialKeyProperties::InitVisitor *self,
    const QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor *value) {
  self->offsetVisitor = *value;
}

//  reads the data member StringSizeVisitor
//      QSSGShaderDefaultMaterialKeyProperties::InitVisitor::stringSizeVisito
//      r
extern "C" Q_DECL_EXPORT
QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor *ritual_get_38QSSGShaderDefaultMaterialKeyProperties11InitVisitor17stringSizeVisitor(
    QSSGShaderDefaultMaterialKeyProperties::InitVisitor *self) {
  return &self->stringSizeVisitor;
}

//  writes the data member StringSizeVisitor
//      QSSGShaderDefaultMaterialKeyProperties::InitVisitor::stringSizeVisito
//      r
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties11InitVisitor17stringSizeVisitor(
    QSSGShaderDefaultMaterialKeyProperties::InitVisitor *self,
    const QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor *value) {
  self->stringSizeVisitor = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderDefaultMaterialKeyProperties::InitVisitor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderDefaultMaterialKeyProperties_InitVisitor() {
  return new QMetaType(QMetaType::fromType<QSSGShaderDefaultMaterialKeyProperties::InitVisitor>());
}
