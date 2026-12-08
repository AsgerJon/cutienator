//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticleshaderke
//  ys_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderparticleshaderkeys_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::~StringSizeVi
//      sitor()
extern "C" Q_DECL_EXPORT
void ritual_ZN39QSSGShaderParticleMaterialKeyProperties17StringSizeVisitorD1Ev(
    QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::StringSizeVis
//      itor()
extern "C" Q_DECL_EXPORT
QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor *ritual_ZN39QSSGShaderParticleMaterialKeyProperties17StringSizeVisitorC1Ev() {
  return new QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor();
}

//  QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::StringSizeVis
//      itor(const QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor
//      &other)
extern "C" Q_DECL_EXPORT
QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor *ritual_ZN39QSSGShaderParticleMaterialKeyProperties17StringSizeVisitorC1ERKS0_(
    const QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor *other) {
  return new QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor(
      *other);
}

//  reads the data member qsizetype
//      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::size
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_39QSSGShaderParticleMaterialKeyProperties17StringSizeVisitor4size(
    QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor *self) {
  return self->size;
}

//  writes the data member qsizetype
//      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor::size
extern "C" Q_DECL_EXPORT
void ritual_set_39QSSGShaderParticleMaterialKeyProperties17StringSizeVisitor4size(
    QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor *self,
    qsizetype value) {
  self->size = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderParticleMaterialKeyProperties_StringSizeVisitor() {
  return new QMetaType(QMetaType::fromType<QSSGShaderParticleMaterialKeyProperties::StringSizeVisitor>());
}
