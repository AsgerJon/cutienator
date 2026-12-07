//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendermodel_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendermodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  int QSSGRenderModel::instanceCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QSSGRenderModel13instanceCountEv(
    const QSSGRenderModel *self) {
  return self->instanceCount();
}

//  bool QSSGRenderModel::instancing() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderModel10instancingEv(const QSSGRenderModel *self) {
  return self->instancing();
}

//  bool QSSGRenderModel::hasLightmap() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderModel11hasLightmapEv(
    const QSSGRenderModel *self) {
  return self->hasLightmap();
}

//  bool QSSGRenderModel::usesBoneTexture() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSSGRenderModel15usesBoneTextureEv(
    const QSSGRenderModel *self) {
  return self->usesBoneTexture();
}

//  QSSGRenderModel::QSSGRenderModel()
extern "C" Q_DECL_EXPORT
QSSGRenderModel *ritual_ZN15QSSGRenderModelC1Ev() {
  return new QSSGRenderModel();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h>
#include <QtQuick3DRuntimeRender/private/qssgrendererutil_p.h>
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QVector<QSSGRenderGraphObject *>
//      QSSGRenderModel::materials
extern "C" Q_DECL_EXPORT
QList<QSSGRenderGraphObject *> *ritual_get_15QSSGRenderModel9materials(
    QSSGRenderModel *self) {
  return &self->materials;
}

//  writes the data member QVector<QSSGRenderGraphObject *>
//      QSSGRenderModel::materials
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel9materials(
    QSSGRenderModel *self,
    const QList<QSSGRenderGraphObject *> *value) {
  self->materials = *value;
}

//  reads the data member QVector<QSSGRenderGraphObject *>
//      QSSGRenderModel::morphTargets
extern "C" Q_DECL_EXPORT
QList<QSSGRenderGraphObject *> *ritual_get_15QSSGRenderModel12morphTargets(
    QSSGRenderModel *self) {
  return &self->morphTargets;
}

//  writes the data member QVector<QSSGRenderGraphObject *>
//      QSSGRenderModel::morphTargets
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel12morphTargets(
    QSSGRenderModel *self,
    const QList<QSSGRenderGraphObject *> *value) {
  self->morphTargets = *value;
}

//  reads the data member QSSGRenderGeometry * QSSGRenderModel::geometry
extern "C" Q_DECL_EXPORT
QSSGRenderGeometry *ritual_get_15QSSGRenderModel8geometry(
    QSSGRenderModel *self) {
  return self->geometry;
}

//  writes the data member QSSGRenderGeometry * QSSGRenderModel::geometry
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel8geometry(
    QSSGRenderModel *self,
    QSSGRenderGeometry *value) {
  self->geometry = value;
}

//  reads the data member QSSGRenderPath QSSGRenderModel::meshPath
extern "C" Q_DECL_EXPORT
QSSGRenderPath *ritual_get_15QSSGRenderModel8meshPath(
    QSSGRenderModel *self) {
  return &self->meshPath;
}

//  writes the data member QSSGRenderPath QSSGRenderModel::meshPath
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel8meshPath(
    QSSGRenderModel *self,
    const QSSGRenderPath *value) {
  self->meshPath = *value;
}

//  reads the data member QSSGRenderSkeleton * QSSGRenderModel::skeleton
extern "C" Q_DECL_EXPORT
QSSGRenderSkeleton *ritual_get_15QSSGRenderModel8skeleton(
    QSSGRenderModel *self) {
  return self->skeleton;
}

//  writes the data member QSSGRenderSkeleton * QSSGRenderModel::skeleton
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel8skeleton(
    QSSGRenderModel *self,
    QSSGRenderSkeleton *value) {
  self->skeleton = value;
}

//  reads the data member QSSGRenderSkin * QSSGRenderModel::skin
extern "C" Q_DECL_EXPORT
QSSGRenderSkin *ritual_get_15QSSGRenderModel4skin(QSSGRenderModel *self) {
  return self->skin;
}

//  writes the data member QSSGRenderSkin * QSSGRenderModel::skin
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel4skin(
    QSSGRenderModel *self,
    QSSGRenderSkin *value) {
  self->skin = value;
}

//  reads the data member QVector<QMatrix4x4>
//      QSSGRenderModel::inverseBindPoses
extern "C" Q_DECL_EXPORT
QList<QMatrix4x4> *ritual_get_15QSSGRenderModel16inverseBindPoses(
    QSSGRenderModel *self) {
  return &self->inverseBindPoses;
}

//  writes the data member QVector<QMatrix4x4>
//      QSSGRenderModel::inverseBindPoses
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel16inverseBindPoses(
    QSSGRenderModel *self,
    const QList<QMatrix4x4> *value) {
  self->inverseBindPoses = *value;
}

//  reads the data member float QSSGRenderModel::m_depthBiasSq
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderModel13m_depthBiasSq(QSSGRenderModel *self) {
  return self->m_depthBiasSq;
}

//  writes the data member float QSSGRenderModel::m_depthBiasSq
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel13m_depthBiasSq(
    QSSGRenderModel *self,
    float value) {
  self->m_depthBiasSq = value;
}

//  reads the data member bool QSSGRenderModel::castsShadows
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderModel12castsShadows(QSSGRenderModel *self) {
  return self->castsShadows;
}

//  writes the data member bool QSSGRenderModel::castsShadows
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel12castsShadows(
    QSSGRenderModel *self,
    bool value) {
  self->castsShadows = value;
}

//  reads the data member bool QSSGRenderModel::receivesShadows
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderModel15receivesShadows(QSSGRenderModel *self) {
  return self->receivesShadows;
}

//  writes the data member bool QSSGRenderModel::receivesShadows
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel15receivesShadows(
    QSSGRenderModel *self,
    bool value) {
  self->receivesShadows = value;
}

//  reads the data member float QSSGRenderModel::instancingLodFactor
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderModel19instancingLodFactor(
    QSSGRenderModel *self) {
  return self->instancingLodFactor;
}

//  writes the data member float QSSGRenderModel::instancingLodFactor
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel19instancingLodFactor(
    QSSGRenderModel *self,
    float value) {
  self->instancingLodFactor = value;
}

//  reads the data member float QSSGRenderModel::instancingLodMin
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderModel16instancingLodMin(QSSGRenderModel *self) {
  return self->instancingLodMin;
}

//  writes the data member float QSSGRenderModel::instancingLodMin
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel16instancingLodMin(
    QSSGRenderModel *self,
    float value) {
  self->instancingLodMin = value;
}

//  reads the data member float QSSGRenderModel::instancingLodMax
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderModel16instancingLodMax(QSSGRenderModel *self) {
  return self->instancingLodMax;
}

//  writes the data member float QSSGRenderModel::instancingLodMax
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel16instancingLodMax(
    QSSGRenderModel *self,
    float value) {
  self->instancingLodMax = value;
}

//  reads the data member int QSSGRenderModel::instanceLodCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QSSGRenderModel16instanceLodCount(QSSGRenderModel *self) {
  return self->instanceLodCount;
}

//  writes the data member int QSSGRenderModel::instanceLodCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel16instanceLodCount(
    QSSGRenderModel *self,
    int value) {
  self->instanceLodCount = value;
}

//  reads the data member QSSGRenderInstanceTable *
//      QSSGRenderModel::instanceTable
extern "C" Q_DECL_EXPORT
QSSGRenderInstanceTable *ritual_get_15QSSGRenderModel13instanceTable(
    QSSGRenderModel *self) {
  return self->instanceTable;
}

//  writes the data member QSSGRenderInstanceTable *
//      QSSGRenderModel::instanceTable
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel13instanceTable(
    QSSGRenderModel *self,
    QSSGRenderInstanceTable *value) {
  self->instanceTable = value;
}

//  reads the data member QSSGParticleBuffer *
//      QSSGRenderModel::particleBuffer
extern "C" Q_DECL_EXPORT
QSSGParticleBuffer *ritual_get_15QSSGRenderModel14particleBuffer(
    QSSGRenderModel *self) {
  return self->particleBuffer;
}

//  writes the data member QSSGParticleBuffer *
//      QSSGRenderModel::particleBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel14particleBuffer(
    QSSGRenderModel *self,
    QSSGParticleBuffer *value) {
  self->particleBuffer = value;
}

//  reads the data member QMatrix4x4 QSSGRenderModel::particleMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_15QSSGRenderModel14particleMatrix(
    QSSGRenderModel *self) {
  return &self->particleMatrix;
}

//  writes the data member QMatrix4x4 QSSGRenderModel::particleMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel14particleMatrix(
    QSSGRenderModel *self,
    const QMatrix4x4 *value) {
  self->particleMatrix = *value;
}

//  reads the data member bool QSSGRenderModel::hasTransparency
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderModel15hasTransparency(QSSGRenderModel *self) {
  return self->hasTransparency;
}

//  writes the data member bool QSSGRenderModel::hasTransparency
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel15hasTransparency(
    QSSGRenderModel *self,
    bool value) {
  self->hasTransparency = value;
}

//  reads the data member QVector<float> QSSGRenderModel::morphWeights
extern "C" Q_DECL_EXPORT
QList<float> *ritual_get_15QSSGRenderModel12morphWeights(
    QSSGRenderModel *self) {
  return &self->morphWeights;
}

//  writes the data member QVector<float> QSSGRenderModel::morphWeights
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel12morphWeights(
    QSSGRenderModel *self,
    const QList<float> *value) {
  self->morphWeights = *value;
}

//  reads the data member QVector<quint32> QSSGRenderModel::morphAttributes
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_15QSSGRenderModel15morphAttributes(
    QSSGRenderModel *self) {
  return &self->morphAttributes;
}

//  writes the data member QVector<quint32> QSSGRenderModel::morphAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel15morphAttributes(
    QSSGRenderModel *self,
    const QList<unsigned int> *value) {
  self->morphAttributes = *value;
}

//  reads the data member bool QSSGRenderModel::receivesReflections
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderModel19receivesReflections(
    QSSGRenderModel *self) {
  return self->receivesReflections;
}

//  writes the data member bool QSSGRenderModel::receivesReflections
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel19receivesReflections(
    QSSGRenderModel *self,
    bool value) {
  self->receivesReflections = value;
}

//  reads the data member bool QSSGRenderModel::castsReflections
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderModel16castsReflections(QSSGRenderModel *self) {
  return self->castsReflections;
}

//  writes the data member bool QSSGRenderModel::castsReflections
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel16castsReflections(
    QSSGRenderModel *self,
    bool value) {
  self->castsReflections = value;
}

//  reads the data member bool QSSGRenderModel::usedInBakedLighting
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderModel19usedInBakedLighting(
    QSSGRenderModel *self) {
  return self->usedInBakedLighting;
}

//  writes the data member bool QSSGRenderModel::usedInBakedLighting
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel19usedInBakedLighting(
    QSSGRenderModel *self,
    bool value) {
  self->usedInBakedLighting = value;
}

//  reads the data member QString QSSGRenderModel::lightmapKey
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QSSGRenderModel11lightmapKey(QSSGRenderModel *self) {
  return new QString(self->lightmapKey);
}

//  writes the data member QString QSSGRenderModel::lightmapKey
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel11lightmapKey(
    QSSGRenderModel *self,
    const QString *value) {
  self->lightmapKey = *value;
}

//  reads the data member float QSSGRenderModel::texelsPerUnit
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderModel13texelsPerUnit(QSSGRenderModel *self) {
  return self->texelsPerUnit;
}

//  writes the data member float QSSGRenderModel::texelsPerUnit
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel13texelsPerUnit(
    QSSGRenderModel *self,
    float value) {
  self->texelsPerUnit = value;
}

//  reads the data member bool QSSGRenderModel::motionVectorEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15QSSGRenderModel19motionVectorEnabled(
    QSSGRenderModel *self) {
  return self->motionVectorEnabled;
}

//  writes the data member bool QSSGRenderModel::motionVectorEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel19motionVectorEnabled(
    QSSGRenderModel *self,
    bool value) {
  self->motionVectorEnabled = value;
}

//  reads the data member float QSSGRenderModel::motionVectorScale
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderModel17motionVectorScale(
    QSSGRenderModel *self) {
  return self->motionVectorScale;
}

//  writes the data member float QSSGRenderModel::motionVectorScale
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel17motionVectorScale(
    QSSGRenderModel *self,
    float value) {
  self->motionVectorScale = value;
}

//  reads the data member float QSSGRenderModel::levelOfDetailBias
extern "C" Q_DECL_EXPORT
float ritual_get_15QSSGRenderModel17levelOfDetailBias(
    QSSGRenderModel *self) {
  return self->levelOfDetailBias;
}

//  writes the data member float QSSGRenderModel::levelOfDetailBias
extern "C" Q_DECL_EXPORT
void ritual_set_15QSSGRenderModel17levelOfDetailBias(
    QSSGRenderModel *self,
    float value) {
  self->levelOfDetailBias = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderModel, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderModel() {
  return new QMetaType(QMetaType::fromType<QSSGRenderModel>());
}
