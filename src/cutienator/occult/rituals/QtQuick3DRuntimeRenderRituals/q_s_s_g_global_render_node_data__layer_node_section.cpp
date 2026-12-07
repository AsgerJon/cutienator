//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderdata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGGlobalRenderNodeData::LayerNodeSection::~LayerNodeSection()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGGlobalRenderNodeData16LayerNodeSectionD1Ev(
    QSSGGlobalRenderNodeData::LayerNodeSection *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGGlobalRenderNodeData::LayerNodeSection::LayerNodeSection()
extern "C" Q_DECL_EXPORT
QSSGGlobalRenderNodeData::LayerNodeSection *ritual_ZN24QSSGGlobalRenderNodeData16LayerNodeSectionC1Ev() {
  return new QSSGGlobalRenderNodeData::LayerNodeSection();
}

//  QSSGGlobalRenderNodeData::LayerNodeSection::LayerNodeSection(const
//      QSSGGlobalRenderNodeData::LayerNodeSection &other)
extern "C" Q_DECL_EXPORT
QSSGGlobalRenderNodeData::LayerNodeSection *ritual_ZN24QSSGGlobalRenderNodeData16LayerNodeSectionC1ERKS0_(
    const QSSGGlobalRenderNodeData::LayerNodeSection *other) {
  return new QSSGGlobalRenderNodeData::LayerNodeSection(*other);
}

//  reads the data member size_t
//      QSSGGlobalRenderNodeData::LayerNodeSection::offset
extern "C" Q_DECL_EXPORT
size_t ritual_get_24QSSGGlobalRenderNodeData16LayerNodeSection6offset(
    QSSGGlobalRenderNodeData::LayerNodeSection *self) {
  return self->offset;
}

//  writes the data member size_t
//      QSSGGlobalRenderNodeData::LayerNodeSection::offset
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGGlobalRenderNodeData16LayerNodeSection6offset(
    QSSGGlobalRenderNodeData::LayerNodeSection *self,
    size_t value) {
  self->offset = value;
}

//  reads the data member size_t
//      QSSGGlobalRenderNodeData::LayerNodeSection::size
extern "C" Q_DECL_EXPORT
size_t ritual_get_24QSSGGlobalRenderNodeData16LayerNodeSection4size(
    QSSGGlobalRenderNodeData::LayerNodeSection *self) {
  return self->size;
}

//  writes the data member size_t
//      QSSGGlobalRenderNodeData::LayerNodeSection::size
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGGlobalRenderNodeData16LayerNodeSection4size(
    QSSGGlobalRenderNodeData::LayerNodeSection *self,
    size_t value) {
  self->size = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGGlobalRenderNodeData::LayerNodeSection, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGGlobalRenderNodeData_LayerNodeSection() {
  return new QMetaType(QMetaType::fromType<QSSGGlobalRenderNodeData::LayerNodeSection>());
}
