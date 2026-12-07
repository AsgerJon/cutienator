//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderpickresult.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrenderpickresult.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderPickResult::~QSSGRenderPickResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSSGRenderPickResultD1Ev(QSSGRenderPickResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  QSSGRenderPickResult::QSSGRenderPickResult()
extern "C" Q_DECL_EXPORT
QSSGRenderPickResult *ritual_ZN20QSSGRenderPickResultC1Ev() {
  return new QSSGRenderPickResult();
}

//  QSSGRenderPickResult::QSSGRenderPickResult(const QSSGRenderPickResult
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRenderPickResult *ritual_ZN20QSSGRenderPickResultC1ERKS_(
    const QSSGRenderPickResult *other) {
  return new QSSGRenderPickResult(*other);
}

//  reads the data member const QSSGRenderGraphObject *
//      QSSGRenderPickResult::m_hitObject
extern "C" Q_DECL_EXPORT
const QSSGRenderGraphObject *ritual_get_20QSSGRenderPickResult11m_hitObject(
    QSSGRenderPickResult *self) {
  return self->m_hitObject;
}

//  writes the data member const QSSGRenderGraphObject *
//      QSSGRenderPickResult::m_hitObject
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderPickResult11m_hitObject(
    QSSGRenderPickResult *self,
    const QSSGRenderGraphObject *value) {
  self->m_hitObject = value;
}

//  reads the data member float QSSGRenderPickResult::m_distanceSq
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGRenderPickResult12m_distanceSq(
    QSSGRenderPickResult *self) {
  return self->m_distanceSq;
}

//  writes the data member float QSSGRenderPickResult::m_distanceSq
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderPickResult12m_distanceSq(
    QSSGRenderPickResult *self,
    float value) {
  self->m_distanceSq = value;
}

//  reads the data member QVector2D QSSGRenderPickResult::m_localUVCoords
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_20QSSGRenderPickResult15m_localUVCoords(
    QSSGRenderPickResult *self) {
  return &self->m_localUVCoords;
}

//  writes the data member QVector2D QSSGRenderPickResult::m_localUVCoords
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderPickResult15m_localUVCoords(
    QSSGRenderPickResult *self,
    const QVector2D *value) {
  self->m_localUVCoords = *value;
}

//  reads the data member QVector3D QSSGRenderPickResult::m_scenePosition
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGRenderPickResult15m_scenePosition(
    QSSGRenderPickResult *self) {
  return &self->m_scenePosition;
}

//  writes the data member QVector3D QSSGRenderPickResult::m_scenePosition
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderPickResult15m_scenePosition(
    QSSGRenderPickResult *self,
    const QVector3D *value) {
  self->m_scenePosition = *value;
}

//  reads the data member QVector3D QSSGRenderPickResult::m_localPosition
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGRenderPickResult15m_localPosition(
    QSSGRenderPickResult *self) {
  return &self->m_localPosition;
}

//  writes the data member QVector3D QSSGRenderPickResult::m_localPosition
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderPickResult15m_localPosition(
    QSSGRenderPickResult *self,
    const QVector3D *value) {
  self->m_localPosition = *value;
}

//  reads the data member QVector3D QSSGRenderPickResult::m_faceNormal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGRenderPickResult12m_faceNormal(
    QSSGRenderPickResult *self) {
  return &self->m_faceNormal;
}

//  writes the data member QVector3D QSSGRenderPickResult::m_faceNormal
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderPickResult12m_faceNormal(
    QSSGRenderPickResult *self,
    const QVector3D *value) {
  self->m_faceNormal = *value;
}

//  reads the data member QVector3D QSSGRenderPickResult::m_sceneNormal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGRenderPickResult13m_sceneNormal(
    QSSGRenderPickResult *self) {
  return &self->m_sceneNormal;
}

//  writes the data member QVector3D QSSGRenderPickResult::m_sceneNormal
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderPickResult13m_sceneNormal(
    QSSGRenderPickResult *self,
    const QVector3D *value) {
  self->m_sceneNormal = *value;
}

//  reads the data member int QSSGRenderPickResult::m_subset
extern "C" Q_DECL_EXPORT
int ritual_get_20QSSGRenderPickResult8m_subset(QSSGRenderPickResult *self) {
  return self->m_subset;
}

//  writes the data member int QSSGRenderPickResult::m_subset
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderPickResult8m_subset(
    QSSGRenderPickResult *self,
    int value) {
  self->m_subset = value;
}

//  reads the data member int QSSGRenderPickResult::m_instanceIndex
extern "C" Q_DECL_EXPORT
int ritual_get_20QSSGRenderPickResult15m_instanceIndex(
    QSSGRenderPickResult *self) {
  return self->m_instanceIndex;
}

//  writes the data member int QSSGRenderPickResult::m_instanceIndex
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderPickResult15m_instanceIndex(
    QSSGRenderPickResult *self,
    int value) {
  self->m_instanceIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderPickResult, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderPickResult() {
  return new QMetaType(QMetaType::fromType<QSSGRenderPickResult>());
}
