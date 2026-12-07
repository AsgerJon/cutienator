//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::~StringSizeVis
//      itor()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QSSGShaderDefaultMaterialKeyProperties17StringSizeVisitorD1Ev(
    QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::StringSizeVisi
//      tor()
extern "C" Q_DECL_EXPORT
QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor *ritual_ZN38QSSGShaderDefaultMaterialKeyProperties17StringSizeVisitorC1Ev() {
  return new QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor();
}

//  QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::StringSizeVisi
//      tor(const QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor
//      &other)
extern "C" Q_DECL_EXPORT
QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor *ritual_ZN38QSSGShaderDefaultMaterialKeyProperties17StringSizeVisitorC1ERKS0_(
    const QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor *other) {
  return new QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor(
      *other);
}

//  reads the data member qsizetype
//      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::size
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_38QSSGShaderDefaultMaterialKeyProperties17StringSizeVisitor4size(
    QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor *self) {
  return self->size;
}

//  writes the data member qsizetype
//      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor::size
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties17StringSizeVisitor4size(
    QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor *self,
    qsizetype value) {
  self->size = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderDefaultMaterialKeyProperties_StringSizeVisitor() {
  return new QMetaType(QMetaType::fromType<QSSGShaderDefaultMaterialKeyProperties::StringSizeVisitor>());
}
