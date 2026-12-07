//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgbounds3_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderableObject::QSSGRenderableObject(Type ty,
//      QSSGRenderableObjectFlags inFlags, const QVector3D &inWorldCenterPt,
//      const QSSGBounds3 &inBounds, float inDepthBias, float inMinThreshold,
//      float inMaxThreshold)
extern "C" Q_DECL_EXPORT
QSSGRenderableObject *ritual_ZN20QSSGRenderableObjectC1ENS_4TypeE25QSSGRenderableObjectFlagsRK9QVector3DRK11QSSGBounds3fff(
    QSSGRenderableObject::Type ty,
    const QSSGRenderableObjectFlags *inFlags,
    const QVector3D *inWorldCenterPt,
    const QSSGBounds3 *inBounds,
    float inDepthBias,
    float inMinThreshold,
    float inMaxThreshold) {
  return new QSSGRenderableObject(
      ty,
      *inFlags,
      *inWorldCenterPt,
      *inBounds,
      inDepthBias,
      inMinThreshold,
      inMaxThreshold);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const QSSGBounds3 & QSSGRenderableObject::bounds
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_get_20QSSGRenderableObject6bounds(
    QSSGRenderableObject *self) {
  return new QSSGBounds3(self->bounds);
}

//  reads the data member QSSGBounds3 QSSGRenderableObject::globalBounds
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_get_20QSSGRenderableObject12globalBounds(
    QSSGRenderableObject *self) {
  return &self->globalBounds;
}

//  writes the data member QSSGBounds3 QSSGRenderableObject::globalBounds
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderableObject12globalBounds(
    QSSGRenderableObject *self,
    const QSSGBounds3 *value) {
  self->globalBounds = *value;
}

//  reads the data member QSSGBounds3
//      QSSGRenderableObject::globalBoundsInstancing
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_get_20QSSGRenderableObject22globalBoundsInstancing(
    QSSGRenderableObject *self) {
  return &self->globalBoundsInstancing;
}

//  writes the data member QSSGBounds3
//      QSSGRenderableObject::globalBoundsInstancing
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderableObject22globalBoundsInstancing(
    QSSGRenderableObject *self,
    const QSSGBounds3 *value) {
  self->globalBoundsInstancing = *value;
}

//  reads the data member QSSGRenderableObjectFlags
//      QSSGRenderableObject::renderableFlags
extern "C" Q_DECL_EXPORT
QSSGRenderableObjectFlags *ritual_get_20QSSGRenderableObject15renderableFlags(
    QSSGRenderableObject *self) {
  return &self->renderableFlags;
}

//  writes the data member QSSGRenderableObjectFlags
//      QSSGRenderableObject::renderableFlags
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderableObject15renderableFlags(
    QSSGRenderableObject *self,
    const QSSGRenderableObjectFlags *value) {
  self->renderableFlags = *value;
}

//  reads the data member QVector3D QSSGRenderableObject::worldCenterPoint
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20QSSGRenderableObject16worldCenterPoint(
    QSSGRenderableObject *self) {
  return &self->worldCenterPoint;
}

//  writes the data member QVector3D QSSGRenderableObject::worldCenterPoint
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderableObject16worldCenterPoint(
    QSSGRenderableObject *self,
    const QVector3D *value) {
  self->worldCenterPoint = *value;
}

//  reads the data member float QSSGRenderableObject::depthBiasSq
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGRenderableObject11depthBiasSq(
    QSSGRenderableObject *self) {
  return self->depthBiasSq;
}

//  writes the data member float QSSGRenderableObject::depthBiasSq
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderableObject11depthBiasSq(
    QSSGRenderableObject *self,
    float value) {
  self->depthBiasSq = value;
}

//  reads the data member float QSSGRenderableObject::camdistSq
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGRenderableObject9camdistSq(
    QSSGRenderableObject *self) {
  return self->camdistSq;
}

//  writes the data member float QSSGRenderableObject::camdistSq
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderableObject9camdistSq(
    QSSGRenderableObject *self,
    float value) {
  self->camdistSq = value;
}

//  reads the data member QSSGDepthDrawMode
//      QSSGRenderableObject::depthWriteMode
extern "C" Q_DECL_EXPORT
QSSGDepthDrawMode ritual_get_20QSSGRenderableObject14depthWriteMode(
    QSSGRenderableObject *self) {
  return self->depthWriteMode;
}

//  writes the data member QSSGDepthDrawMode
//      QSSGRenderableObject::depthWriteMode
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderableObject14depthWriteMode(
    QSSGRenderableObject *self,
    QSSGDepthDrawMode value) {
  self->depthWriteMode = value;
}

//  reads the data member const Type QSSGRenderableObject::type
extern "C" Q_DECL_EXPORT
QSSGRenderableObject::Type ritual_get_20QSSGRenderableObject4type(
    QSSGRenderableObject *self) {
  return self->type;
}

//  reads the data member float QSSGRenderableObject::instancingLodMin
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGRenderableObject16instancingLodMin(
    QSSGRenderableObject *self) {
  return self->instancingLodMin;
}

//  writes the data member float QSSGRenderableObject::instancingLodMin
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderableObject16instancingLodMin(
    QSSGRenderableObject *self,
    float value) {
  self->instancingLodMin = value;
}

//  reads the data member float QSSGRenderableObject::instancingLodMax
extern "C" Q_DECL_EXPORT
float ritual_get_20QSSGRenderableObject16instancingLodMax(
    QSSGRenderableObject *self) {
  return self->instancingLodMax;
}

//  writes the data member float QSSGRenderableObject::instancingLodMax
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderableObject16instancingLodMax(
    QSSGRenderableObject *self,
    float value) {
  self->instancingLodMax = value;
}

//  reads the data member bool QSSGRenderableObject::isInstanced
extern "C" Q_DECL_EXPORT
bool ritual_get_20QSSGRenderableObject11isInstanced(
    QSSGRenderableObject *self) {
  return self->isInstanced;
}

//  writes the data member bool QSSGRenderableObject::isInstanced
extern "C" Q_DECL_EXPORT
void ritual_set_20QSSGRenderableObject11isInstanced(
    QSSGRenderableObject *self,
    bool value) {
  self->isInstanced = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderableObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderableObject() {
  return new QMetaType(QMetaType::fromType<QSSGRenderableObject>());
}
