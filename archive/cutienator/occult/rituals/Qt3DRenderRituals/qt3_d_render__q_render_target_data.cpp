//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrendertarget_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qrendertarget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QRenderTargetData::~QRenderTargetData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QRenderTargetDataD1Ev(
    Qt3DRender::QRenderTargetData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DRender::QRenderTargetData::QRenderTargetData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTargetData *ritual_ZN10Qt3DRender17QRenderTargetDataC1Ev() {
  return new Qt3DRender::QRenderTargetData();
}

//  Qt3DRender::QRenderTargetData::QRenderTargetData(const
//      Qt3DRender::QRenderTargetData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTargetData *ritual_ZN10Qt3DRender17QRenderTargetDataC1ERKS0_(
    const Qt3DRender::QRenderTargetData *other) {
  return new Qt3DRender::QRenderTargetData(*other);
}

//  reads the data member Qt3DCore::QNodeIdVector
//      Qt3DRender::QRenderTargetData::outputIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_10Qt3DRender17QRenderTargetData9outputIds(
    Qt3DRender::QRenderTargetData *self) {
  return &self->outputIds;
}

//  writes the data member Qt3DCore::QNodeIdVector
//      Qt3DRender::QRenderTargetData::outputIds
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QRenderTargetData9outputIds(
    Qt3DRender::QRenderTargetData *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->outputIds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QRenderTargetData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QRenderTargetData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QRenderTargetData>());
}
