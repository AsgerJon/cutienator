//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershaderkeys_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::OffsetVisitor()
extern "C" Q_DECL_EXPORT
QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor *ritual_ZN38QSSGShaderDefaultMaterialKeyProperties13OffsetVisitorC1Ev() {
  return new QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor();
}

//  QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::~OffsetVisitor()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QSSGShaderDefaultMaterialKeyProperties13OffsetVisitorD1Ev(
    QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::OffsetVisitor(cons
//      t QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor &other)
extern "C" Q_DECL_EXPORT
QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor *ritual_ZN38QSSGShaderDefaultMaterialKeyProperties13OffsetVisitorC1ERKS0_(
    const QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor *other) {
  return new QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor(*other);
}

//  reads the data member quint32
//      QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::m_offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_38QSSGShaderDefaultMaterialKeyProperties13OffsetVisitor8m_offset(
    QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor *self) {
  return self->m_offset;
}

//  writes the data member quint32
//      QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor::m_offset
extern "C" Q_DECL_EXPORT
void ritual_set_38QSSGShaderDefaultMaterialKeyProperties13OffsetVisitor8m_offset(
    QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor *self,
    quint32 value) {
  self->m_offset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderDefaultMaterialKeyProperties_OffsetVisitor() {
  return new QMetaType(QMetaType::fromType<QSSGShaderDefaultMaterialKeyProperties::OffsetVisitor>());
}
