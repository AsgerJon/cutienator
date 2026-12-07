//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtGui/qcolor.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgbounds3_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendermesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGDebugDrawSystem::QSSGDebugDrawSystem()
extern "C" Q_DECL_EXPORT
QSSGDebugDrawSystem *ritual_ZN19QSSGDebugDrawSystemC1Ev() {
  return new QSSGDebugDrawSystem();
}

//  QSSGDebugDrawSystem::~QSSGDebugDrawSystem()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGDebugDrawSystemD1Ev(QSSGDebugDrawSystem *self) {
  delete self;
}

//  bool QSSGDebugDrawSystem::hasContent() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QSSGDebugDrawSystem10hasContentEv(
    const QSSGDebugDrawSystem *self) {
  return self->hasContent();
}

//  void QSSGDebugDrawSystem::drawLine(const QVector3D &startPoint, const
//      QVector3D &endPoint, const QColor &color, bool isPersistent)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGDebugDrawSystem8drawLineERK9QVector3DS2_RK6QColorb(
    QSSGDebugDrawSystem *self,
    const QVector3D *startPoint,
    const QVector3D *endPoint,
    const QColor *color,
    bool isPersistent) {
  self->drawLine(*startPoint, *endPoint, *color, isPersistent);
}

//  void QSSGDebugDrawSystem::drawBounds(const QSSGBounds3 &bounds, const
//      QColor &color, bool isPersistent)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGDebugDrawSystem10drawBoundsERK11QSSGBounds3RK6QColorb(
    QSSGDebugDrawSystem *self,
    const QSSGBounds3 *bounds,
    const QColor *color,
    bool isPersistent) {
  self->drawBounds(*bounds, *color, isPersistent);
}

//  void QSSGDebugDrawSystem::drawPoint(const QVector3D &vertex, const QColor
//      &color, bool isPersistent)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGDebugDrawSystem9drawPointERK9QVector3DRK6QColorb(
    QSSGDebugDrawSystem *self,
    const QVector3D *vertex,
    const QColor *color,
    bool isPersistent) {
  self->drawPoint(*vertex, *color, isPersistent);
}

//  void QSSGDebugDrawSystem::prepareGeometry(QSSGRhiContext *rhiCtx,
//      QRhiResourceUpdateBatch *rub)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGDebugDrawSystem15prepareGeometryEP14QSSGRhiContextP23QRhiResourceUpdateBatch(
    QSSGDebugDrawSystem *self,
    QSSGRhiContext *rhiCtx,
    QRhiResourceUpdateBatch *rub) {
  self->prepareGeometry(rhiCtx, rub);
}

//  void QSSGDebugDrawSystem::recordRenderDebugObjects(QSSGRhiContext
//      *rhiCtx, QSSGRhiGraphicsPipelineState *ps, QRhiShaderResourceBindings
//      *srb, QRhiRenderPassDescriptor *rpDesc)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGDebugDrawSystem24recordRenderDebugObjectsEP14QSSGRhiContextP28QSSGRhiGraphicsPipelineStateP26QRhiShaderResourceBindingsP24QRhiRenderPassDescriptor(
    QSSGDebugDrawSystem *self,
    QSSGRhiContext *rhiCtx,
    QSSGRhiGraphicsPipelineState *ps,
    QRhiShaderResourceBindings *srb,
    QRhiRenderPassDescriptor *rpDesc) {
  self->recordRenderDebugObjects(rhiCtx, ps, srb, rpDesc);
}

//  void QSSGDebugDrawSystem::setEnabled(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGDebugDrawSystem10setEnabledEb(
    QSSGDebugDrawSystem *self,
    bool v) {
  self->setEnabled(v);
}

//  bool QSSGDebugDrawSystem::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QSSGDebugDrawSystem9isEnabledEv(
    const QSSGDebugDrawSystem *self) {
  return self->isEnabled();
}

//  void QSSGDebugDrawSystem::generateLine(const LineData &line,
//      QVector<VertexData> &vertexArray, QVector<quint32> &indexArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGDebugDrawSystem12generateLineERKNS_8LineDataER5QListINS_10VertexDataEERS3_IjE(
    QSSGDebugDrawSystem *self,
    const QSSGDebugDrawSystem::LineData *line,
    QVector<QSSGDebugDrawSystem::VertexData> *vertexArray,
    QVector<quint32> *indexArray) {
  self->generateLine(*line, *vertexArray, *indexArray);
}

//  void QSSGDebugDrawSystem::generateBox(const BoundsData &bounds,
//      QVector<VertexData> &vertexArray, QVector<quint32> &indexArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGDebugDrawSystem11generateBoxERKNS_10BoundsDataER5QListINS_10VertexDataEERS3_IjE(
    QSSGDebugDrawSystem *self,
    const QSSGDebugDrawSystem::BoundsData *bounds,
    QVector<QSSGDebugDrawSystem::VertexData> *vertexArray,
    QVector<quint32> *indexArray) {
  self->generateBox(*bounds, *vertexArray, *indexArray);
}

//  bool QSSGDebugDrawSystem::isEnabled(Mode mode) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QSSGDebugDrawSystem9isEnabledENS_4ModeE(
    const QSSGDebugDrawSystem *self,
    QSSGDebugDrawSystem::Mode mode) {
  return self->isEnabled(mode);
}

//  QColor QSSGDebugDrawSystem::levelOfDetailColor(quint32 lod)
extern "C" Q_DECL_EXPORT
QColor *ritual_ZN19QSSGDebugDrawSystem18levelOfDetailColorEj(quint32 lod) {
  return new QColor(QSSGDebugDrawSystem::levelOfDetailColor(lod));
}

//  void QSSGDebugDrawSystem::debugNormals(QSSGBufferManager &bufferManager,
//      const QSSGModelContext &theModelContext, const QSSGRenderSubset
//      &theSubset, quint32 subsetLevelOfDetail, float lineLength)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGDebugDrawSystem12debugNormalsER17QSSGBufferManagerRK16QSSGModelContextRK16QSSGRenderSubsetjf(
    QSSGDebugDrawSystem *self,
    QSSGBufferManager *bufferManager,
    const QSSGModelContext *theModelContext,
    const QSSGRenderSubset *theSubset,
    quint32 subsetLevelOfDetail,
    float lineLength) {
  self->debugNormals(
      *bufferManager,
      *theModelContext,
      *theSubset,
      subsetLevelOfDetail,
      lineLength);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member quint32 QSSGDebugDrawSystem::m_indexSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_19QSSGDebugDrawSystem11m_indexSize(
    QSSGDebugDrawSystem *self) {
  return self->m_indexSize;
}

//  writes the data member quint32 QSSGDebugDrawSystem::m_indexSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem11m_indexSize(
    QSSGDebugDrawSystem *self,
    quint32 value) {
  self->m_indexSize = value;
}

//  reads the data member quint32 QSSGDebugDrawSystem::m_pointsSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_19QSSGDebugDrawSystem12m_pointsSize(
    QSSGDebugDrawSystem *self) {
  return self->m_pointsSize;
}

//  writes the data member quint32 QSSGDebugDrawSystem::m_pointsSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem12m_pointsSize(
    QSSGDebugDrawSystem *self,
    quint32 value) {
  self->m_pointsSize = value;
}

//  reads the data member ModeFlagT QSSGDebugDrawSystem::modes
extern "C" Q_DECL_EXPORT
QSSGDebugDrawSystem::ModeFlagT ritual_get_19QSSGDebugDrawSystem5modes(
    QSSGDebugDrawSystem *self) {
  return self->modes;
}

//  writes the data member ModeFlagT QSSGDebugDrawSystem::modes
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem5modes(
    QSSGDebugDrawSystem *self,
    QSSGDebugDrawSystem::ModeFlagT value) {
  self->modes = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  reads the data member QVector<LineData>
//      QSSGDebugDrawSystem::m_persistentLines
extern "C" Q_DECL_EXPORT
QList<QSSGDebugDrawSystem::LineData> *ritual_get_19QSSGDebugDrawSystem17m_persistentLines(
    QSSGDebugDrawSystem *self) {
  return &self->m_persistentLines;
}

//  writes the data member QVector<LineData>
//      QSSGDebugDrawSystem::m_persistentLines
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem17m_persistentLines(
    QSSGDebugDrawSystem *self,
    const QList<QSSGDebugDrawSystem::LineData> *value) {
  self->m_persistentLines = *value;
}

//  reads the data member QVector<LineData> QSSGDebugDrawSystem::m_lines
extern "C" Q_DECL_EXPORT
QList<QSSGDebugDrawSystem::LineData> *ritual_get_19QSSGDebugDrawSystem7m_lines(
    QSSGDebugDrawSystem *self) {
  return &self->m_lines;
}

//  writes the data member QVector<LineData> QSSGDebugDrawSystem::m_lines
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem7m_lines(
    QSSGDebugDrawSystem *self,
    const QList<QSSGDebugDrawSystem::LineData> *value) {
  self->m_lines = *value;
}

//  reads the data member QVector<BoundsData>
//      QSSGDebugDrawSystem::m_persistentBounds
extern "C" Q_DECL_EXPORT
QList<QSSGDebugDrawSystem::BoundsData> *ritual_get_19QSSGDebugDrawSystem18m_persistentBounds(
    QSSGDebugDrawSystem *self) {
  return &self->m_persistentBounds;
}

//  writes the data member QVector<BoundsData>
//      QSSGDebugDrawSystem::m_persistentBounds
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem18m_persistentBounds(
    QSSGDebugDrawSystem *self,
    const QList<QSSGDebugDrawSystem::BoundsData> *value) {
  self->m_persistentBounds = *value;
}

//  reads the data member QVector<BoundsData> QSSGDebugDrawSystem::m_bounds
extern "C" Q_DECL_EXPORT
QList<QSSGDebugDrawSystem::BoundsData> *ritual_get_19QSSGDebugDrawSystem8m_bounds(
    QSSGDebugDrawSystem *self) {
  return &self->m_bounds;
}

//  writes the data member QVector<BoundsData> QSSGDebugDrawSystem::m_bounds
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem8m_bounds(
    QSSGDebugDrawSystem *self,
    const QList<QSSGDebugDrawSystem::BoundsData> *value) {
  self->m_bounds = *value;
}

//  reads the data member QVector<VertexData>
//      QSSGDebugDrawSystem::m_persistentPoints
extern "C" Q_DECL_EXPORT
QList<QSSGDebugDrawSystem::VertexData> *ritual_get_19QSSGDebugDrawSystem18m_persistentPoints(
    QSSGDebugDrawSystem *self) {
  return &self->m_persistentPoints;
}

//  writes the data member QVector<VertexData>
//      QSSGDebugDrawSystem::m_persistentPoints
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem18m_persistentPoints(
    QSSGDebugDrawSystem *self,
    const QList<QSSGDebugDrawSystem::VertexData> *value) {
  self->m_persistentPoints = *value;
}

//  reads the data member QVector<VertexData> QSSGDebugDrawSystem::m_points
extern "C" Q_DECL_EXPORT
QList<QSSGDebugDrawSystem::VertexData> *ritual_get_19QSSGDebugDrawSystem8m_points(
    QSSGDebugDrawSystem *self) {
  return &self->m_points;
}

//  writes the data member QVector<VertexData> QSSGDebugDrawSystem::m_points
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem8m_points(
    QSSGDebugDrawSystem *self,
    const QList<QSSGDebugDrawSystem::VertexData> *value) {
  self->m_points = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>

//  reads the data member QSSGRhiBufferPtr
//      QSSGDebugDrawSystem::m_lineVertexBuffer
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiBuffer> *ritual_get_19QSSGDebugDrawSystem18m_lineVertexBuffer(
    QSSGDebugDrawSystem *self) {
  return new std::shared_ptr<QSSGRhiBuffer>(self->m_lineVertexBuffer);
}

//  writes the data member QSSGRhiBufferPtr
//      QSSGDebugDrawSystem::m_lineVertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem18m_lineVertexBuffer(
    QSSGDebugDrawSystem *self,
    const std::shared_ptr<QSSGRhiBuffer> *value) {
  self->m_lineVertexBuffer = value ? *value : std::shared_ptr<QSSGRhiBuffer>();
}

//  reads the data member QSSGRhiBufferPtr
//      QSSGDebugDrawSystem::m_lineIndexBuffer
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiBuffer> *ritual_get_19QSSGDebugDrawSystem17m_lineIndexBuffer(
    QSSGDebugDrawSystem *self) {
  return new std::shared_ptr<QSSGRhiBuffer>(self->m_lineIndexBuffer);
}

//  writes the data member QSSGRhiBufferPtr
//      QSSGDebugDrawSystem::m_lineIndexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem17m_lineIndexBuffer(
    QSSGDebugDrawSystem *self,
    const std::shared_ptr<QSSGRhiBuffer> *value) {
  self->m_lineIndexBuffer = value ? *value : std::shared_ptr<QSSGRhiBuffer>();
}

//  reads the data member QSSGRhiBufferPtr
//      QSSGDebugDrawSystem::m_pointVertexBuffer
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiBuffer> *ritual_get_19QSSGDebugDrawSystem19m_pointVertexBuffer(
    QSSGDebugDrawSystem *self) {
  return new std::shared_ptr<QSSGRhiBuffer>(self->m_pointVertexBuffer);
}

//  writes the data member QSSGRhiBufferPtr
//      QSSGDebugDrawSystem::m_pointVertexBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem19m_pointVertexBuffer(
    QSSGDebugDrawSystem *self,
    const std::shared_ptr<QSSGRhiBuffer> *value) {
  self->m_pointVertexBuffer = value ? *value : std::shared_ptr<QSSGRhiBuffer>();
}

//  a std::shared_ptr<QSSGRhiBuffer> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRhiBuffer *ritual_get_QSSGDebugDrawSystem__ssp_QSSGRhiBuffer(
    std::shared_ptr<QSSGRhiBuffer> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRhiBuffer> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiBuffer> *ritual_share_QSSGDebugDrawSystem__ssp_QSSGRhiBuffer(
    QSSGRhiBuffer *self) {
  return new std::shared_ptr<QSSGRhiBuffer>(self);
}

//  a std::shared_ptr<QSSGRhiBuffer> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGDebugDrawSystem__ssp_QSSGRhiBuffer(
    std::shared_ptr<QSSGRhiBuffer> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGDebugDrawSystem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGDebugDrawSystem() {
  return new QMetaType(QMetaType::fromType<QSSGDebugDrawSystem>());
}
