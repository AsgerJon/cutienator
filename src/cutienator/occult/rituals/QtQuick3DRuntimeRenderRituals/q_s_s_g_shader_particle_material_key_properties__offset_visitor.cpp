//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticleshaderke
//  ys_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderparticleshaderkeys_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::OffsetVisitor()
extern "C" Q_DECL_EXPORT
QSSGShaderParticleMaterialKeyProperties::OffsetVisitor *ritual_ZN39QSSGShaderParticleMaterialKeyProperties13OffsetVisitorC1Ev() {
  return new QSSGShaderParticleMaterialKeyProperties::OffsetVisitor();
}

//  QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::~OffsetVisitor()
extern "C" Q_DECL_EXPORT
void ritual_ZN39QSSGShaderParticleMaterialKeyProperties13OffsetVisitorD1Ev(
    QSSGShaderParticleMaterialKeyProperties::OffsetVisitor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::OffsetVisitor(con
//      st QSSGShaderParticleMaterialKeyProperties::OffsetVisitor &other)
extern "C" Q_DECL_EXPORT
QSSGShaderParticleMaterialKeyProperties::OffsetVisitor *ritual_ZN39QSSGShaderParticleMaterialKeyProperties13OffsetVisitorC1ERKS0_(
    const QSSGShaderParticleMaterialKeyProperties::OffsetVisitor *other) {
  return new QSSGShaderParticleMaterialKeyProperties::OffsetVisitor(*other);
}

//  reads the data member quint32
//      QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::m_offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_39QSSGShaderParticleMaterialKeyProperties13OffsetVisitor8m_offset(
    QSSGShaderParticleMaterialKeyProperties::OffsetVisitor *self) {
  return self->m_offset;
}

//  writes the data member quint32
//      QSSGShaderParticleMaterialKeyProperties::OffsetVisitor::m_offset
extern "C" Q_DECL_EXPORT
void ritual_set_39QSSGShaderParticleMaterialKeyProperties13OffsetVisitor8m_offset(
    QSSGShaderParticleMaterialKeyProperties::OffsetVisitor *self,
    quint32 value) {
  self->m_offset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderParticleMaterialKeyProperties::OffsetVisitor,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderParticleMaterialKeyProperties_OffsetVisitor() {
  return new QMetaType(QMetaType::fromType<QSSGShaderParticleMaterialKeyProperties::OffsetVisitor>());
}
