//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qlevelofdetail_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qlevelofdetail_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QLevelOfDetailData::~QLevelOfDetailData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender18QLevelOfDetailDataD1Ev(
    Qt3DRender::QLevelOfDetailData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <Qt3DRender/qlevelofdetailboundingsphere.h>
#include <QtCore/qlist.h>

//  Qt3DRender::QLevelOfDetailData::QLevelOfDetailData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetailData *ritual_ZN10Qt3DRender18QLevelOfDetailDataC1Ev() {
  return new Qt3DRender::QLevelOfDetailData();
}

//  Qt3DRender::QLevelOfDetailData::QLevelOfDetailData(const
//      Qt3DRender::QLevelOfDetailData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetailData *ritual_ZN10Qt3DRender18QLevelOfDetailDataC1ERKS0_(
    const Qt3DRender::QLevelOfDetailData *other) {
  return new Qt3DRender::QLevelOfDetailData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::QLevelOfDetailData::camera
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender18QLevelOfDetailData6camera(
    Qt3DRender::QLevelOfDetailData *self) {
  return &self->camera;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::QLevelOfDetailData::camera
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QLevelOfDetailData6camera(
    Qt3DRender::QLevelOfDetailData *self,
    const Qt3DCore::QNodeId *value) {
  self->camera = *value;
}

//  reads the data member int Qt3DRender::QLevelOfDetailData::currentIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender18QLevelOfDetailData12currentIndex(
    Qt3DRender::QLevelOfDetailData *self) {
  return self->currentIndex;
}

//  writes the data member int Qt3DRender::QLevelOfDetailData::currentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QLevelOfDetailData12currentIndex(
    Qt3DRender::QLevelOfDetailData *self,
    int value) {
  self->currentIndex = value;
}

//  reads the data member QLevelOfDetail::ThresholdType
//      Qt3DRender::QLevelOfDetailData::thresholdType
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetail::ThresholdType ritual_get_10Qt3DRender18QLevelOfDetailData13thresholdType(
    Qt3DRender::QLevelOfDetailData *self) {
  return self->thresholdType;
}

//  writes the data member QLevelOfDetail::ThresholdType
//      Qt3DRender::QLevelOfDetailData::thresholdType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QLevelOfDetailData13thresholdType(
    Qt3DRender::QLevelOfDetailData *self,
    Qt3DRender::QLevelOfDetail::ThresholdType value) {
  self->thresholdType = value;
}

//  reads the data member QList<qreal>
//      Qt3DRender::QLevelOfDetailData::thresholds
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_10Qt3DRender18QLevelOfDetailData10thresholds(
    Qt3DRender::QLevelOfDetailData *self) {
  return &self->thresholds;
}

//  writes the data member QList<qreal>
//      Qt3DRender::QLevelOfDetailData::thresholds
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QLevelOfDetailData10thresholds(
    Qt3DRender::QLevelOfDetailData *self,
    const QList<double> *value) {
  self->thresholds = *value;
}

//  reads the data member QLevelOfDetailBoundingSphere
//      Qt3DRender::QLevelOfDetailData::volumeOverride
extern "C" Q_DECL_EXPORT
Qt3DRender::QLevelOfDetailBoundingSphere *ritual_get_10Qt3DRender18QLevelOfDetailData14volumeOverride(
    Qt3DRender::QLevelOfDetailData *self) {
  return &self->volumeOverride;
}

//  writes the data member QLevelOfDetailBoundingSphere
//      Qt3DRender::QLevelOfDetailData::volumeOverride
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender18QLevelOfDetailData14volumeOverride(
    Qt3DRender::QLevelOfDetailData *self,
    const Qt3DRender::QLevelOfDetailBoundingSphere *value) {
  self->volumeOverride = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QLevelOfDetailData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QLevelOfDetailData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QLevelOfDetailData>());
}
