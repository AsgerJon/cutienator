//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3drenderstats_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3drenderstats_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DRenderStats::Results::Results()
extern "C" Q_DECL_EXPORT
QQuick3DRenderStats::Results *ritual_ZN19QQuick3DRenderStats7ResultsC1Ev() {
  return new QQuick3DRenderStats::Results();
}

//  reads the data member float QQuick3DRenderStats::Results::frameTime
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuick3DRenderStats7Results9frameTime(
    QQuick3DRenderStats::Results *self) {
  return self->frameTime;
}

//  writes the data member float QQuick3DRenderStats::Results::frameTime
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results9frameTime(
    QQuick3DRenderStats::Results *self,
    float value) {
  self->frameTime = value;
}

//  reads the data member float QQuick3DRenderStats::Results::renderTime
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuick3DRenderStats7Results10renderTime(
    QQuick3DRenderStats::Results *self) {
  return self->renderTime;
}

//  writes the data member float QQuick3DRenderStats::Results::renderTime
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results10renderTime(
    QQuick3DRenderStats::Results *self,
    float value) {
  self->renderTime = value;
}

//  reads the data member float
//      QQuick3DRenderStats::Results::renderPrepareTime
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuick3DRenderStats7Results17renderPrepareTime(
    QQuick3DRenderStats::Results *self) {
  return self->renderPrepareTime;
}

//  writes the data member float
//      QQuick3DRenderStats::Results::renderPrepareTime
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results17renderPrepareTime(
    QQuick3DRenderStats::Results *self,
    float value) {
  self->renderPrepareTime = value;
}

//  reads the data member float QQuick3DRenderStats::Results::syncTime
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuick3DRenderStats7Results8syncTime(
    QQuick3DRenderStats::Results *self) {
  return self->syncTime;
}

//  writes the data member float QQuick3DRenderStats::Results::syncTime
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results8syncTime(
    QQuick3DRenderStats::Results *self,
    float value) {
  self->syncTime = value;
}

//  reads the data member float
//      QQuick3DRenderStats::Results::lastCompletedGpuTime
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuick3DRenderStats7Results20lastCompletedGpuTime(
    QQuick3DRenderStats::Results *self) {
  return self->lastCompletedGpuTime;
}

//  writes the data member float
//      QQuick3DRenderStats::Results::lastCompletedGpuTime
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results20lastCompletedGpuTime(
    QQuick3DRenderStats::Results *self,
    float value) {
  self->lastCompletedGpuTime = value;
}

//  reads the data member quint64 QQuick3DRenderStats::Results::drawCallCount
extern "C" Q_DECL_EXPORT
quint64 ritual_get_19QQuick3DRenderStats7Results13drawCallCount(
    QQuick3DRenderStats::Results *self) {
  return self->drawCallCount;
}

//  writes the data member quint64
//      QQuick3DRenderStats::Results::drawCallCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results13drawCallCount(
    QQuick3DRenderStats::Results *self,
    quint64 value) {
  self->drawCallCount = value;
}

//  reads the data member quint64
//      QQuick3DRenderStats::Results::drawVertexCount
extern "C" Q_DECL_EXPORT
quint64 ritual_get_19QQuick3DRenderStats7Results15drawVertexCount(
    QQuick3DRenderStats::Results *self) {
  return self->drawVertexCount;
}

//  writes the data member quint64
//      QQuick3DRenderStats::Results::drawVertexCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results15drawVertexCount(
    QQuick3DRenderStats::Results *self,
    quint64 value) {
  self->drawVertexCount = value;
}

//  reads the data member quint64 QQuick3DRenderStats::Results::imageDataSize
extern "C" Q_DECL_EXPORT
quint64 ritual_get_19QQuick3DRenderStats7Results13imageDataSize(
    QQuick3DRenderStats::Results *self) {
  return self->imageDataSize;
}

//  writes the data member quint64
//      QQuick3DRenderStats::Results::imageDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results13imageDataSize(
    QQuick3DRenderStats::Results *self,
    quint64 value) {
  self->imageDataSize = value;
}

//  reads the data member quint64 QQuick3DRenderStats::Results::meshDataSize
extern "C" Q_DECL_EXPORT
quint64 ritual_get_19QQuick3DRenderStats7Results12meshDataSize(
    QQuick3DRenderStats::Results *self) {
  return self->meshDataSize;
}

//  writes the data member quint64 QQuick3DRenderStats::Results::meshDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results12meshDataSize(
    QQuick3DRenderStats::Results *self,
    quint64 value) {
  self->meshDataSize = value;
}

//  reads the data member int QQuick3DRenderStats::Results::renderPassCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QQuick3DRenderStats7Results15renderPassCount(
    QQuick3DRenderStats::Results *self) {
  return self->renderPassCount;
}

//  writes the data member int QQuick3DRenderStats::Results::renderPassCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results15renderPassCount(
    QQuick3DRenderStats::Results *self,
    int value) {
  self->renderPassCount = value;
}

//  reads the data member QString
//      QQuick3DRenderStats::Results::renderPassDetails
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQuick3DRenderStats7Results17renderPassDetails(
    QQuick3DRenderStats::Results *self) {
  return new QString(self->renderPassDetails);
}

//  writes the data member QString
//      QQuick3DRenderStats::Results::renderPassDetails
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results17renderPassDetails(
    QQuick3DRenderStats::Results *self,
    const QString *value) {
  self->renderPassDetails = *value;
}

//  reads the data member QString
//      QQuick3DRenderStats::Results::textureDetails
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQuick3DRenderStats7Results14textureDetails(
    QQuick3DRenderStats::Results *self) {
  return new QString(self->textureDetails);
}

//  writes the data member QString
//      QQuick3DRenderStats::Results::textureDetails
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results14textureDetails(
    QQuick3DRenderStats::Results *self,
    const QString *value) {
  self->textureDetails = *value;
}

//  reads the data member QString QQuick3DRenderStats::Results::meshDetails
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQuick3DRenderStats7Results11meshDetails(
    QQuick3DRenderStats::Results *self) {
  return new QString(self->meshDetails);
}

//  writes the data member QString QQuick3DRenderStats::Results::meshDetails
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results11meshDetails(
    QQuick3DRenderStats::Results *self,
    const QString *value) {
  self->meshDetails = *value;
}

//  reads the data member int QQuick3DRenderStats::Results::pipelineCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QQuick3DRenderStats7Results13pipelineCount(
    QQuick3DRenderStats::Results *self) {
  return self->pipelineCount;
}

//  writes the data member int QQuick3DRenderStats::Results::pipelineCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results13pipelineCount(
    QQuick3DRenderStats::Results *self,
    int value) {
  self->pipelineCount = value;
}

//  reads the data member qint64
//      QQuick3DRenderStats::Results::materialGenerationTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QQuick3DRenderStats7Results22materialGenerationTime(
    QQuick3DRenderStats::Results *self) {
  return self->materialGenerationTime;
}

//  writes the data member qint64
//      QQuick3DRenderStats::Results::materialGenerationTime
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results22materialGenerationTime(
    QQuick3DRenderStats::Results *self,
    qint64 value) {
  self->materialGenerationTime = value;
}

//  reads the data member qint64
//      QQuick3DRenderStats::Results::effectGenerationTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QQuick3DRenderStats7Results20effectGenerationTime(
    QQuick3DRenderStats::Results *self) {
  return self->effectGenerationTime;
}

//  writes the data member qint64
//      QQuick3DRenderStats::Results::effectGenerationTime
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results20effectGenerationTime(
    QQuick3DRenderStats::Results *self,
    qint64 value) {
  self->effectGenerationTime = value;
}

//  reads the data member QRhiStats QQuick3DRenderStats::Results::rhiStats
extern "C" Q_DECL_EXPORT
QRhiStats *ritual_get_19QQuick3DRenderStats7Results8rhiStats(
    QQuick3DRenderStats::Results *self) {
  return &self->rhiStats;
}

//  writes the data member QRhiStats QQuick3DRenderStats::Results::rhiStats
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results8rhiStats(
    QQuick3DRenderStats::Results *self,
    const QRhiStats *value) {
  self->rhiStats = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#include <QtQuick3DRuntimeRender/private/qssgrendermesh_p.h>
#include <QtCore/qlist.h>

//  QQuick3DRenderStats::Results::~Results()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DRenderStats7ResultsD1Ev(
    QQuick3DRenderStats::Results *self) {
  delete self;
}

//  reads the data member QSet<QRhiTexture *>
//      QQuick3DRenderStats::Results::activeTextures
extern "C" Q_DECL_EXPORT
QSet<QRhiTexture *> *ritual_get_19QQuick3DRenderStats7Results14activeTextures(
    QQuick3DRenderStats::Results *self) {
  return &self->activeTextures;
}

//  writes the data member QSet<QRhiTexture *>
//      QQuick3DRenderStats::Results::activeTextures
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results14activeTextures(
    QQuick3DRenderStats::Results *self,
    const QSet<QRhiTexture *> *value) {
  self->activeTextures = *value;
}

//  reads the data member QSet<QSSGRenderMesh *>
//      QQuick3DRenderStats::Results::activeMeshes
extern "C" Q_DECL_EXPORT
QSet<QSSGRenderMesh *> *ritual_get_19QQuick3DRenderStats7Results12activeMeshes(
    QQuick3DRenderStats::Results *self) {
  return &self->activeMeshes;
}

//  writes the data member QSet<QSSGRenderMesh *>
//      QQuick3DRenderStats::Results::activeMeshes
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuick3DRenderStats7Results12activeMeshes(
    QQuick3DRenderStats::Results *self,
    const QSet<QSSGRenderMesh *> *value) {
  self->activeMeshes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DRenderStats::Results, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DRenderStats_Results() {
  return new QMetaType(QMetaType::fromType<QQuick3DRenderStats::Results>());
}
