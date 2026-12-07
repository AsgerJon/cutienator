//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticleshaderke
//  ys_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderparticleshaderkeys_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderParticleMaterialKeyProperties::InitVisitor::~InitVisitor()
extern "C" Q_DECL_EXPORT
void ritual_ZN39QSSGShaderParticleMaterialKeyProperties11InitVisitorD1Ev(
    QSSGShaderParticleMaterialKeyProperties::InitVisitor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderParticleMaterialKeyProperties::InitVisitor::InitVisitor()
extern "C" Q_DECL_EXPORT
QSSGShaderParticleMaterialKeyProperties::InitVisitor *ritual_ZN39QSSGShaderParticleMaterialKeyProperties11InitVisitorC1Ev() {
  return new QSSGShaderParticleMaterialKeyProperties::InitVisitor();
}

//  QSSGShaderParticleMaterialKeyProperties::InitVisitor::InitVisitor(const
//      QSSGShaderParticleMaterialKeyProperties::InitVisitor &other)
extern "C" Q_DECL_EXPORT
QSSGShaderParticleMaterialKeyProperties::InitVisitor *ritual_ZN39QSSGShaderParticleMaterialKeyProperties11InitVisitorC1ERKS0_(
    const QSSGShaderParticleMaterialKeyProperties::InitVisitor *other) {
  return new QSSGShaderParticleMaterialKeyProperties::InitVisitor(*other);
}

//  reads the data member OffsetVisitor
//      QSSGShaderParticleMaterialKeyProperties::InitVisitor::offsetVisitor
extern "C" Q_DECL_EXPORT
QSSGShaderParticleMaterialKeyProperties::OffsetVisitor *ritual_get_39QSSGShaderParticleMaterialKeyProperties11InitVisitor13offsetVisitor(
    QSSGShaderParticleMaterialKeyProperties::InitVisitor *self) {
  return &self->offsetVisitor;
}

//  writes the data member OffsetVisitor
//      QSSGShaderParticleMaterialKeyProperties::InitVisitor::offsetVisitor
extern "C" Q_DECL_EXPORT
void ritual_set_39QSSGShaderParticleMaterialKeyProperties11InitVisitor13offsetVisitor(
    QSSGShaderParticleMaterialKeyProperties::InitVisitor *self,
    const QSSGShaderParticleMaterialKeyProperties::OffsetVisitor *value) {
  self->offsetVisitor = *value;
}

//  reads the data member StringSizeVisitor
//      QSSGShaderParticleMaterialKeyProperties::InitVisitor::stringSizeVisit
//      or
extern "C" Q_DECL_EXPORT
QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor *ritual_get_39QSSGShaderParticleMaterialKeyProperties11InitVisitor17stringSizeVisitor(
    QSSGShaderParticleMaterialKeyProperties::InitVisitor *self) {
  return &self->stringSizeVisitor;
}

//  writes the data member StringSizeVisitor
//      QSSGShaderParticleMaterialKeyProperties::InitVisitor::stringSizeVisit
//      or
extern "C" Q_DECL_EXPORT
void ritual_set_39QSSGShaderParticleMaterialKeyProperties11InitVisitor17stringSizeVisitor(
    QSSGShaderParticleMaterialKeyProperties::InitVisitor *self,
    const QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor *value) {
  self->stringSizeVisitor = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderParticleMaterialKeyProperties::InitVisitor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderParticleMaterialKeyProperties_InitVisitor() {
  return new QMetaType(QMetaType::fromType<QSSGShaderParticleMaterialKeyProperties::InitVisitor>());
}
