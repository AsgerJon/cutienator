//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/pickingproxy_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/pickingproxy_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <cstring>

//  A Qt3DRender::Render::PickingProxy that Python can take functions over in. Every Qt3DRender::Render::PickingProxy
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_PickingProxyCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_PickingProxy : public Qt3DRender::Render::PickingProxy {
public:
  using Qt3DRender::Render::PickingProxy::PickingProxy;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::PickingProxy::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_PickingProxyCall0 call = reinterpret_cast<CuteQt3DRender_Render_PickingProxyCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::PickingProxy::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::PickingProxy::PickingProxy()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingProxy *ritual_ZN10Qt3DRender6Render12PickingProxyC1Ev() {
  return new CuteQt3DRender_Render_PickingProxy();
}

//  Qt3DRender::Render::PickingProxy::~PickingProxy()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingProxyD1Ev(
    Qt3DRender::Render::PickingProxy *self) {
  delete self;
}

//  void Qt3DRender::Render::PickingProxy::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingProxy7cleanupEv(
    Qt3DRender::Render::PickingProxy *self) {
  self->cleanup();
}

//  void Qt3DRender::Render::PickingProxy::setManager(PickingProxyManager
//      *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingProxy10setManagerEPNS0_19PickingProxyManagerE(
    Qt3DRender::Render::PickingProxy *self,
    Qt3DRender::Render::PickingProxyManager *manager) {
  self->setManager(manager);
}

//  void Qt3DRender::Render::PickingProxy::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingProxy16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::PickingProxy *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  Qt3DCore::QNodeId Qt3DRender::Render::PickingProxy::geometryId() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render12PickingProxy10geometryIdEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return new Qt3DCore::QNodeId(self->geometryId());
}

//  int Qt3DRender::Render::PickingProxy::instanceCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render12PickingProxy13instanceCountEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return self->instanceCount();
}

//  int Qt3DRender::Render::PickingProxy::vertexCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render12PickingProxy11vertexCountEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return self->vertexCount();
}

//  int Qt3DRender::Render::PickingProxy::indexOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render12PickingProxy11indexOffsetEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return self->indexOffset();
}

//  int Qt3DRender::Render::PickingProxy::firstInstance() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render12PickingProxy13firstInstanceEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return self->firstInstance();
}

//  int Qt3DRender::Render::PickingProxy::firstVertex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render12PickingProxy11firstVertexEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return self->firstVertex();
}

//  int Qt3DRender::Render::PickingProxy::indexBufferByteOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render12PickingProxy21indexBufferByteOffsetEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return self->indexBufferByteOffset();
}

//  int Qt3DRender::Render::PickingProxy::restartIndexValue() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render12PickingProxy17restartIndexValueEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return self->restartIndexValue();
}

//  int Qt3DRender::Render::PickingProxy::verticesPerPatch() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render12PickingProxy16verticesPerPatchEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return self->verticesPerPatch();
}

//  bool Qt3DRender::Render::PickingProxy::primitiveRestartEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render12PickingProxy23primitiveRestartEnabledEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return self->primitiveRestartEnabled();
}

//  Qt3DCore::QGeometryView::PrimitiveType
//      Qt3DRender::Render::PickingProxy::primitiveType() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometryView::PrimitiveType ritual_ZNK10Qt3DRender6Render12PickingProxy13primitiveTypeEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return self->primitiveType();
}

//  bool Qt3DRender::Render::PickingProxy::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render12PickingProxy7isValidEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return self->isValid();
}

//  bool Qt3DRender::Render::PickingProxy::isDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render12PickingProxy7isDirtyEv(
    const Qt3DRender::Render::PickingProxy *self) {
  return self->isDirty();
}

//  void Qt3DRender::Render::PickingProxy::unsetDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render12PickingProxy10unsetDirtyEv(
    Qt3DRender::Render::PickingProxy *self) {
  self->unsetDirty();
}

//  a Python function taken by a CuteQt3DRender_Render_PickingProxy, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_PickingProxy(
    Qt3DRender::Render::PickingProxy *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_PickingProxy *>(self)->take(key, call);
}

//  void Qt3DRender::Render::PickingProxy::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render12PickingProxy16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::PickingProxy *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::PickingProxy::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::PickingProxy::m_geometryId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render12PickingProxy12m_geometryId(
    Qt3DRender::Render::PickingProxy *self) {
  return &self->m_geometryId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::PickingProxy::m_geometryId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy12m_geometryId(
    Qt3DRender::Render::PickingProxy *self,
    const Qt3DCore::QNodeId *value) {
  self->m_geometryId = *value;
}

//  reads the data member int
//      Qt3DRender::Render::PickingProxy::m_instanceCount
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render12PickingProxy15m_instanceCount(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_instanceCount;
}

//  writes the data member int
//      Qt3DRender::Render::PickingProxy::m_instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy15m_instanceCount(
    Qt3DRender::Render::PickingProxy *self,
    int value) {
  self->m_instanceCount = value;
}

//  reads the data member int Qt3DRender::Render::PickingProxy::m_vertexCount
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render12PickingProxy13m_vertexCount(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_vertexCount;
}

//  writes the data member int
//      Qt3DRender::Render::PickingProxy::m_vertexCount
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy13m_vertexCount(
    Qt3DRender::Render::PickingProxy *self,
    int value) {
  self->m_vertexCount = value;
}

//  reads the data member int Qt3DRender::Render::PickingProxy::m_indexOffset
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render12PickingProxy13m_indexOffset(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_indexOffset;
}

//  writes the data member int
//      Qt3DRender::Render::PickingProxy::m_indexOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy13m_indexOffset(
    Qt3DRender::Render::PickingProxy *self,
    int value) {
  self->m_indexOffset = value;
}

//  reads the data member int
//      Qt3DRender::Render::PickingProxy::m_firstInstance
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render12PickingProxy15m_firstInstance(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_firstInstance;
}

//  writes the data member int
//      Qt3DRender::Render::PickingProxy::m_firstInstance
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy15m_firstInstance(
    Qt3DRender::Render::PickingProxy *self,
    int value) {
  self->m_firstInstance = value;
}

//  reads the data member int Qt3DRender::Render::PickingProxy::m_firstVertex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render12PickingProxy13m_firstVertex(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_firstVertex;
}

//  writes the data member int
//      Qt3DRender::Render::PickingProxy::m_firstVertex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy13m_firstVertex(
    Qt3DRender::Render::PickingProxy *self,
    int value) {
  self->m_firstVertex = value;
}

//  reads the data member int
//      Qt3DRender::Render::PickingProxy::m_indexBufferByteOffset
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render12PickingProxy23m_indexBufferByteOffset(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_indexBufferByteOffset;
}

//  writes the data member int
//      Qt3DRender::Render::PickingProxy::m_indexBufferByteOffset
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy23m_indexBufferByteOffset(
    Qt3DRender::Render::PickingProxy *self,
    int value) {
  self->m_indexBufferByteOffset = value;
}

//  reads the data member int
//      Qt3DRender::Render::PickingProxy::m_restartIndexValue
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render12PickingProxy19m_restartIndexValue(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_restartIndexValue;
}

//  writes the data member int
//      Qt3DRender::Render::PickingProxy::m_restartIndexValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy19m_restartIndexValue(
    Qt3DRender::Render::PickingProxy *self,
    int value) {
  self->m_restartIndexValue = value;
}

//  reads the data member int
//      Qt3DRender::Render::PickingProxy::m_verticesPerPatch
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render12PickingProxy18m_verticesPerPatch(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_verticesPerPatch;
}

//  writes the data member int
//      Qt3DRender::Render::PickingProxy::m_verticesPerPatch
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy18m_verticesPerPatch(
    Qt3DRender::Render::PickingProxy *self,
    int value) {
  self->m_verticesPerPatch = value;
}

//  reads the data member bool
//      Qt3DRender::Render::PickingProxy::m_primitiveRestartEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render12PickingProxy25m_primitiveRestartEnabled(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_primitiveRestartEnabled;
}

//  writes the data member bool
//      Qt3DRender::Render::PickingProxy::m_primitiveRestartEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy25m_primitiveRestartEnabled(
    Qt3DRender::Render::PickingProxy *self,
    bool value) {
  self->m_primitiveRestartEnabled = value;
}

//  reads the data member bool Qt3DRender::Render::PickingProxy::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render12PickingProxy7m_dirty(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_dirty;
}

//  writes the data member bool Qt3DRender::Render::PickingProxy::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy7m_dirty(
    Qt3DRender::Render::PickingProxy *self,
    bool value) {
  self->m_dirty = value;
}

//  reads the data member bool Qt3DRender::Render::PickingProxy::m_valid
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render12PickingProxy7m_valid(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_valid;
}

//  writes the data member bool Qt3DRender::Render::PickingProxy::m_valid
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy7m_valid(
    Qt3DRender::Render::PickingProxy *self,
    bool value) {
  self->m_valid = value;
}

//  reads the data member Qt3DCore::QGeometryView::PrimitiveType
//      Qt3DRender::Render::PickingProxy::m_primitiveType
extern "C" Q_DECL_EXPORT
Qt3DCore::QGeometryView::PrimitiveType ritual_get_10Qt3DRender6Render12PickingProxy15m_primitiveType(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_primitiveType;
}

//  writes the data member Qt3DCore::QGeometryView::PrimitiveType
//      Qt3DRender::Render::PickingProxy::m_primitiveType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy15m_primitiveType(
    Qt3DRender::Render::PickingProxy *self,
    Qt3DCore::QGeometryView::PrimitiveType value) {
  self->m_primitiveType = value;
}

//  reads the data member PickingProxyManager *
//      Qt3DRender::Render::PickingProxy::m_manager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PickingProxyManager *ritual_get_10Qt3DRender6Render12PickingProxy9m_manager(
    Qt3DRender::Render::PickingProxy *self) {
  return self->m_manager;
}

//  writes the data member PickingProxyManager *
//      Qt3DRender::Render::PickingProxy::m_manager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render12PickingProxy9m_manager(
    Qt3DRender::Render::PickingProxy *self,
    Qt3DRender::Render::PickingProxyManager *value) {
  self->m_manager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::PickingProxy, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_PickingProxy() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::PickingProxy>());
}
