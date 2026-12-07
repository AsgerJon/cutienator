//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/geometryrenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/geometryrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <cstring>
#include <Qt3DCore/Qt3DCore>

//  A Qt3DRender::Render::GeometryRenderer that Python can take functions over in. Every Qt3DRender::Render::GeometryRenderer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_GeometryRendererCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_GeometryRenderer : public Qt3DRender::Render::GeometryRenderer {
public:
  using Qt3DRender::Render::GeometryRenderer::GeometryRenderer;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::GeometryRenderer::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_GeometryRendererCall0 call = reinterpret_cast<CuteQt3DRender_Render_GeometryRendererCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::GeometryRenderer::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::GeometryRenderer::GeometryRenderer()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GeometryRenderer *ritual_ZN10Qt3DRender6Render16GeometryRendererC1Ev() {
  return new CuteQt3DRender_Render_GeometryRenderer();
}

//  Qt3DRender::Render::GeometryRenderer::~GeometryRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render16GeometryRendererD1Ev(
    Qt3DRender::Render::GeometryRenderer *self) {
  delete self;
}

//  void Qt3DRender::Render::GeometryRenderer::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render16GeometryRenderer7cleanupEv(
    Qt3DRender::Render::GeometryRenderer *self) {
  self->cleanup();
}

//  void
//      Qt3DRender::Render::GeometryRenderer::setManager(GeometryRendererMana
//      ger *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render16GeometryRenderer10setManagerEPNS0_23GeometryRendererManagerE(
    Qt3DRender::Render::GeometryRenderer *self,
    Qt3DRender::Render::GeometryRendererManager *manager) {
  self->setManager(manager);
}

//  void Qt3DRender::Render::GeometryRenderer::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render16GeometryRenderer16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::GeometryRenderer *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  GeometryFunctorResult
//      Qt3DRender::Render::GeometryRenderer::executeFunctor()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GeometryFunctorResult *ritual_ZN10Qt3DRender6Render16GeometryRenderer14executeFunctorEv(
    Qt3DRender::Render::GeometryRenderer *self) {
  return new Qt3DRender::Render::GeometryFunctorResult(
      self->executeFunctor());
}

//  Qt3DCore::QNodeId Qt3DRender::Render::GeometryRenderer::geometryId()
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render16GeometryRenderer10geometryIdEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return new Qt3DCore::QNodeId(self->geometryId());
}

//  int Qt3DRender::Render::GeometryRenderer::instanceCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render16GeometryRenderer13instanceCountEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->instanceCount();
}

//  int Qt3DRender::Render::GeometryRenderer::vertexCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render16GeometryRenderer11vertexCountEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->vertexCount();
}

//  int Qt3DRender::Render::GeometryRenderer::indexOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render16GeometryRenderer11indexOffsetEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->indexOffset();
}

//  int Qt3DRender::Render::GeometryRenderer::firstInstance() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render16GeometryRenderer13firstInstanceEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->firstInstance();
}

//  int Qt3DRender::Render::GeometryRenderer::firstVertex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render16GeometryRenderer11firstVertexEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->firstVertex();
}

//  int Qt3DRender::Render::GeometryRenderer::indexBufferByteOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render16GeometryRenderer21indexBufferByteOffsetEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->indexBufferByteOffset();
}

//  int Qt3DRender::Render::GeometryRenderer::restartIndexValue() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render16GeometryRenderer17restartIndexValueEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->restartIndexValue();
}

//  int Qt3DRender::Render::GeometryRenderer::verticesPerPatch() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render16GeometryRenderer16verticesPerPatchEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->verticesPerPatch();
}

//  bool Qt3DRender::Render::GeometryRenderer::primitiveRestartEnabled()
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render16GeometryRenderer23primitiveRestartEnabledEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->primitiveRestartEnabled();
}

//  QGeometryRenderer::PrimitiveType
//      Qt3DRender::Render::GeometryRenderer::primitiveType() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryRenderer::PrimitiveType ritual_ZNK10Qt3DRender6Render16GeometryRenderer13primitiveTypeEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->primitiveType();
}

//  bool Qt3DRender::Render::GeometryRenderer::isDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render16GeometryRenderer7isDirtyEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->isDirty();
}

//  Qt3DCore::QGeometryFactoryPtr
//      Qt3DRender::Render::GeometryRenderer::geometryFactory() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometryFactoryPtr *ritual_ZNK10Qt3DRender6Render16GeometryRenderer15geometryFactoryEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return new Qt3DCore::QGeometryFactoryPtr(self->geometryFactory());
}

//  void Qt3DRender::Render::GeometryRenderer::unsetDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render16GeometryRenderer10unsetDirtyEv(
    Qt3DRender::Render::GeometryRenderer *self) {
  self->unsetDirty();
}

//  bool Qt3DRender::Render::GeometryRenderer::hasView() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render16GeometryRenderer7hasViewEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->hasView();
}

//  float Qt3DRender::Render::GeometryRenderer::sortIndex() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK10Qt3DRender6Render16GeometryRenderer9sortIndexEv(
    const Qt3DRender::Render::GeometryRenderer *self) {
  return self->sortIndex();
}

//  a Python function taken by a CuteQt3DRender_Render_GeometryRenderer, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_GeometryRenderer(
    Qt3DRender::Render::GeometryRenderer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_GeometryRenderer *>(self)->take(key, call);
}

//  void Qt3DRender::Render::GeometryRenderer::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render16GeometryRenderer16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::GeometryRenderer *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::GeometryRenderer::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  a Qt3DCore::QGeometryFactoryPtr a ritual of
//      Qt3DRender::Render::GeometryRenderer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_GeometryRenderer__Qt3DCore_QGeometryFactoryPtr(
    Qt3DCore::QGeometryFactoryPtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::GeometryRenderer::m_geometryId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render16GeometryRenderer12m_geometryId(
    Qt3DRender::Render::GeometryRenderer *self) {
  return &self->m_geometryId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::GeometryRenderer::m_geometryId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer12m_geometryId(
    Qt3DRender::Render::GeometryRenderer *self,
    const Qt3DCore::QNodeId *value) {
  self->m_geometryId = *value;
}

//  reads the data member int
//      Qt3DRender::Render::GeometryRenderer::m_instanceCount
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render16GeometryRenderer15m_instanceCount(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_instanceCount;
}

//  writes the data member int
//      Qt3DRender::Render::GeometryRenderer::m_instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer15m_instanceCount(
    Qt3DRender::Render::GeometryRenderer *self,
    int value) {
  self->m_instanceCount = value;
}

//  reads the data member int
//      Qt3DRender::Render::GeometryRenderer::m_vertexCount
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render16GeometryRenderer13m_vertexCount(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_vertexCount;
}

//  writes the data member int
//      Qt3DRender::Render::GeometryRenderer::m_vertexCount
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer13m_vertexCount(
    Qt3DRender::Render::GeometryRenderer *self,
    int value) {
  self->m_vertexCount = value;
}

//  reads the data member int
//      Qt3DRender::Render::GeometryRenderer::m_indexOffset
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render16GeometryRenderer13m_indexOffset(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_indexOffset;
}

//  writes the data member int
//      Qt3DRender::Render::GeometryRenderer::m_indexOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer13m_indexOffset(
    Qt3DRender::Render::GeometryRenderer *self,
    int value) {
  self->m_indexOffset = value;
}

//  reads the data member int
//      Qt3DRender::Render::GeometryRenderer::m_firstInstance
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render16GeometryRenderer15m_firstInstance(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_firstInstance;
}

//  writes the data member int
//      Qt3DRender::Render::GeometryRenderer::m_firstInstance
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer15m_firstInstance(
    Qt3DRender::Render::GeometryRenderer *self,
    int value) {
  self->m_firstInstance = value;
}

//  reads the data member int
//      Qt3DRender::Render::GeometryRenderer::m_firstVertex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render16GeometryRenderer13m_firstVertex(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_firstVertex;
}

//  writes the data member int
//      Qt3DRender::Render::GeometryRenderer::m_firstVertex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer13m_firstVertex(
    Qt3DRender::Render::GeometryRenderer *self,
    int value) {
  self->m_firstVertex = value;
}

//  reads the data member int
//      Qt3DRender::Render::GeometryRenderer::m_indexBufferByteOffset
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render16GeometryRenderer23m_indexBufferByteOffset(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_indexBufferByteOffset;
}

//  writes the data member int
//      Qt3DRender::Render::GeometryRenderer::m_indexBufferByteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer23m_indexBufferByteOffset(
    Qt3DRender::Render::GeometryRenderer *self,
    int value) {
  self->m_indexBufferByteOffset = value;
}

//  reads the data member int
//      Qt3DRender::Render::GeometryRenderer::m_restartIndexValue
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render16GeometryRenderer19m_restartIndexValue(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_restartIndexValue;
}

//  writes the data member int
//      Qt3DRender::Render::GeometryRenderer::m_restartIndexValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer19m_restartIndexValue(
    Qt3DRender::Render::GeometryRenderer *self,
    int value) {
  self->m_restartIndexValue = value;
}

//  reads the data member int
//      Qt3DRender::Render::GeometryRenderer::m_verticesPerPatch
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render16GeometryRenderer18m_verticesPerPatch(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_verticesPerPatch;
}

//  writes the data member int
//      Qt3DRender::Render::GeometryRenderer::m_verticesPerPatch
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer18m_verticesPerPatch(
    Qt3DRender::Render::GeometryRenderer *self,
    int value) {
  self->m_verticesPerPatch = value;
}

//  reads the data member bool
//      Qt3DRender::Render::GeometryRenderer::m_primitiveRestartEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render16GeometryRenderer25m_primitiveRestartEnabled(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_primitiveRestartEnabled;
}

//  writes the data member bool
//      Qt3DRender::Render::GeometryRenderer::m_primitiveRestartEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer25m_primitiveRestartEnabled(
    Qt3DRender::Render::GeometryRenderer *self,
    bool value) {
  self->m_primitiveRestartEnabled = value;
}

//  reads the data member QGeometryRenderer::PrimitiveType
//      Qt3DRender::Render::GeometryRenderer::m_primitiveType
extern "C" Q_DECL_EXPORT
Qt3DRender::QGeometryRenderer::PrimitiveType ritual_get_10Qt3DRender6Render16GeometryRenderer15m_primitiveType(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_primitiveType;
}

//  writes the data member QGeometryRenderer::PrimitiveType
//      Qt3DRender::Render::GeometryRenderer::m_primitiveType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer15m_primitiveType(
    Qt3DRender::Render::GeometryRenderer *self,
    Qt3DRender::QGeometryRenderer::PrimitiveType value) {
  self->m_primitiveType = value;
}

//  reads the data member bool Qt3DRender::Render::GeometryRenderer::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render16GeometryRenderer7m_dirty(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_dirty;
}

//  writes the data member bool Qt3DRender::Render::GeometryRenderer::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer7m_dirty(
    Qt3DRender::Render::GeometryRenderer *self,
    bool value) {
  self->m_dirty = value;
}

//  reads the data member bool
//      Qt3DRender::Render::GeometryRenderer::m_hasView
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render16GeometryRenderer9m_hasView(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_hasView;
}

//  writes the data member bool
//      Qt3DRender::Render::GeometryRenderer::m_hasView
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer9m_hasView(
    Qt3DRender::Render::GeometryRenderer *self,
    bool value) {
  self->m_hasView = value;
}

//  reads the data member GeometryRendererManager *
//      Qt3DRender::Render::GeometryRenderer::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::GeometryRendererManager *ritual_get_10Qt3DRender6Render16GeometryRenderer9m_manager(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_manager;
}

//  writes the data member GeometryRendererManager *
//      Qt3DRender::Render::GeometryRenderer::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer9m_manager(
    Qt3DRender::Render::GeometryRenderer *self,
    Qt3DRender::Render::GeometryRendererManager *value) {
  self->m_manager = value;
}

//  reads the data member float
//      Qt3DRender::Render::GeometryRenderer::m_sortIndex
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender6Render16GeometryRenderer11m_sortIndex(
    Qt3DRender::Render::GeometryRenderer *self) {
  return self->m_sortIndex;
}

//  writes the data member float
//      Qt3DRender::Render::GeometryRenderer::m_sortIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer11m_sortIndex(
    Qt3DRender::Render::GeometryRenderer *self,
    float value) {
  self->m_sortIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DCore/private/qgeometryfactory_p.h>

//  reads the data member Qt3DCore::QGeometryFactoryPtr
//      Qt3DRender::Render::GeometryRenderer::m_geometryFactory
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DCore::QGeometryFactory> *ritual_get_10Qt3DRender6Render16GeometryRenderer17m_geometryFactory(
    Qt3DRender::Render::GeometryRenderer *self) {
  return new QSharedPointer<Qt3DCore::QGeometryFactory>(self->m_geometryFactory);
}

//  writes the data member Qt3DCore::QGeometryFactoryPtr
//      Qt3DRender::Render::GeometryRenderer::m_geometryFactory
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render16GeometryRenderer17m_geometryFactory(
    Qt3DRender::Render::GeometryRenderer *self,
    const QSharedPointer<Qt3DCore::QGeometryFactory> *value) {
  self->m_geometryFactory = value ? *value : QSharedPointer<Qt3DCore::QGeometryFactory>();
}

//  a QSharedPointer<Qt3DCore::QGeometryFactory> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometryFactory *ritual_get_Qt3DRender_Render_GeometryRenderer__qsp_Qt3DCore_QGeometryFactory(
    QSharedPointer<Qt3DCore::QGeometryFactory> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DCore::QGeometryFactory> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DCore::QGeometryFactory> *ritual_share_Qt3DRender_Render_GeometryRenderer__qsp_Qt3DCore_QGeometryFactory(
    Qt3DCore::QGeometryFactory *self) {
  return new QSharedPointer<Qt3DCore::QGeometryFactory>(self);
}

//  a QSharedPointer<Qt3DCore::QGeometryFactory> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_Render_GeometryRenderer__qsp_Qt3DCore_QGeometryFactory(
    QSharedPointer<Qt3DCore::QGeometryFactory> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::GeometryRenderer, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_GeometryRenderer() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::GeometryRenderer>());
}
