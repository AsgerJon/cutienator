//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qlayer_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QLayerData::~QLayerData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender10QLayerDataD1Ev(Qt3DRender::QLayerData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QLayerData::QLayerData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QLayerData *ritual_ZN10Qt3DRender10QLayerDataC1Ev() {
  return new Qt3DRender::QLayerData();
}

//  Qt3DRender::QLayerData::QLayerData(const Qt3DRender::QLayerData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QLayerData *ritual_ZN10Qt3DRender10QLayerDataC1ERKS0_(
    const Qt3DRender::QLayerData *other) {
  return new Qt3DRender::QLayerData(*other);
}

//  reads the data member bool Qt3DRender::QLayerData::m_recursive
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender10QLayerData11m_recursive(
    Qt3DRender::QLayerData *self) {
  return self->m_recursive;
}

//  writes the data member bool Qt3DRender::QLayerData::m_recursive
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender10QLayerData11m_recursive(
    Qt3DRender::QLayerData *self,
    bool value) {
  self->m_recursive = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QLayerData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QLayerData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QLayerData>());
}
