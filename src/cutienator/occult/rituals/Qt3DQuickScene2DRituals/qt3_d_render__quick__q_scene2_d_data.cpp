//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/qscene2d_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickScene2D/private/qt3dquickscene2d_global_p.h>
#include <Qt3DQuickScene2D/Qt3DQuickScene2D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene2D/private/qscene2d_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Quick::QScene2DData::~QScene2DData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender5Quick12QScene2DDataD1Ev(
    Qt3DRender::Quick::QScene2DData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DRender::Quick::QScene2DData::QScene2DData()
extern "C" Q_DECL_EXPORT
Qt3DRender::Quick::QScene2DData *ritual_ZN10Qt3DRender5Quick12QScene2DDataC1Ev() {
  return new Qt3DRender::Quick::QScene2DData();
}

//  Qt3DRender::Quick::QScene2DData::QScene2DData(const
//      Qt3DRender::Quick::QScene2DData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Quick::QScene2DData *ritual_ZN10Qt3DRender5Quick12QScene2DDataC1ERKS1_(
    const Qt3DRender::Quick::QScene2DData *other) {
  return new Qt3DRender::Quick::QScene2DData(*other);
}

//  reads the data member QScene2D::RenderPolicy
//      Qt3DRender::Quick::QScene2DData::renderPolicy
extern "C" Q_DECL_EXPORT
Qt3DRender::Quick::QScene2D::RenderPolicy ritual_get_10Qt3DRender5Quick12QScene2DData12renderPolicy(
    Qt3DRender::Quick::QScene2DData *self) {
  return self->renderPolicy;
}

//  writes the data member QScene2D::RenderPolicy
//      Qt3DRender::Quick::QScene2DData::renderPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick12QScene2DData12renderPolicy(
    Qt3DRender::Quick::QScene2DData *self,
    Qt3DRender::Quick::QScene2D::RenderPolicy value) {
  self->renderPolicy = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Quick::QScene2DData::output
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender5Quick12QScene2DData6output(
    Qt3DRender::Quick::QScene2DData *self) {
  return &self->output;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Quick::QScene2DData::output
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick12QScene2DData6output(
    Qt3DRender::Quick::QScene2DData *self,
    const Qt3DCore::QNodeId *value) {
  self->output = *value;
}

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Quick::QScene2DData::entityIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_10Qt3DRender5Quick12QScene2DData9entityIds(
    Qt3DRender::Quick::QScene2DData *self) {
  return &self->entityIds;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DRender::Quick::QScene2DData::entityIds
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick12QScene2DData9entityIds(
    Qt3DRender::Quick::QScene2DData *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->entityIds = *value;
}

//  reads the data member bool Qt3DRender::Quick::QScene2DData::mouseEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender5Quick12QScene2DData12mouseEnabled(
    Qt3DRender::Quick::QScene2DData *self) {
  return self->mouseEnabled;
}

//  writes the data member bool Qt3DRender::Quick::QScene2DData::mouseEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick12QScene2DData12mouseEnabled(
    Qt3DRender::Quick::QScene2DData *self,
    bool value) {
  self->mouseEnabled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DQuickScene2D/private/scene2dsharedobject_p.h>

//  reads the data member Scene2DSharedObjectPtr
//      Qt3DRender::Quick::QScene2DData::sharedObject
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> *ritual_get_10Qt3DRender5Quick12QScene2DData12sharedObject(
    Qt3DRender::Quick::QScene2DData *self) {
  return new QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>(self->sharedObject);
}

//  writes the data member Scene2DSharedObjectPtr
//      Qt3DRender::Quick::QScene2DData::sharedObject
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender5Quick12QScene2DData12sharedObject(
    Qt3DRender::Quick::QScene2DData *self,
    const QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> *value) {
  self->sharedObject = value ? *value : QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>();
}

//  a QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> Python holds
//      (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::Quick::Scene2DSharedObject *ritual_get_Qt3DRender_Quick_QScene2DData__qsp_Qt3DRender_Quick_Scene2DSharedObject(
    QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> Python holds
//      (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> *ritual_share_Qt3DRender_Quick_QScene2DData__qsp_Qt3DRender_Quick_Scene2DSharedObject(
    Qt3DRender::Quick::Scene2DSharedObject *self) {
  return new QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>(self);
}

//  a QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> Python holds
//      (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Quick_QScene2DData__qsp_Qt3DRender_Quick_Scene2DSharedObject(
    QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Quick::QScene2DData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Quick_QScene2DData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Quick::QScene2DData>());
}
