//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderContextInterface::QSSGRenderContextInterface(QRhi *rhi)
extern "C" Q_DECL_EXPORT
QSSGRenderContextInterface *ritual_ZN26QSSGRenderContextInterfaceC1EP4QRhi(
    QRhi *rhi) {
  return new QSSGRenderContextInterface(rhi);
}

//  QSSGRenderContextInterface::~QSSGRenderContextInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSSGRenderContextInterfaceD1Ev(
    QSSGRenderContextInterface *self) {
  delete self;
}

//  const std::unique_ptr<QSSGRenderer>
//      &QSSGRenderContextInterface::renderer() const
extern "C" Q_DECL_EXPORT
const std::unique_ptr<QSSGRenderer> *ritual_ZNK26QSSGRenderContextInterface8rendererEv(
    const QSSGRenderContextInterface *self) {
  return &(self->renderer());
}

//  const std::unique_ptr<QSSGBufferManager>
//      &QSSGRenderContextInterface::bufferManager() const
extern "C" Q_DECL_EXPORT
const std::unique_ptr<QSSGBufferManager> *ritual_ZNK26QSSGRenderContextInterface13bufferManagerEv(
    const QSSGRenderContextInterface *self) {
  return &(self->bufferManager());
}

//  const std::unique_ptr<QSSGRhiContext>
//      &QSSGRenderContextInterface::rhiContext() const
extern "C" Q_DECL_EXPORT
const std::unique_ptr<QSSGRhiContext> *ritual_ZNK26QSSGRenderContextInterface10rhiContextEv(
    const QSSGRenderContextInterface *self) {
  return &(self->rhiContext());
}

//  const std::unique_ptr<QSSGShaderCache>
//      &QSSGRenderContextInterface::shaderCache() const
extern "C" Q_DECL_EXPORT
const std::unique_ptr<QSSGShaderCache> *ritual_ZNK26QSSGRenderContextInterface11shaderCacheEv(
    const QSSGRenderContextInterface *self) {
  return &(self->shaderCache());
}

//  const std::shared_ptr<QSSGShaderLibraryManager>
//      &QSSGRenderContextInterface::shaderLibraryManager() const
extern "C" Q_DECL_EXPORT
const std::shared_ptr<QSSGShaderLibraryManager> *ritual_ZNK26QSSGRenderContextInterface20shaderLibraryManagerEv(
    const QSSGRenderContextInterface *self) {
  return &(self->shaderLibraryManager());
}

//  const std::unique_ptr<QSSGCustomMaterialSystem>
//      &QSSGRenderContextInterface::customMaterialSystem() const
extern "C" Q_DECL_EXPORT
const std::unique_ptr<QSSGCustomMaterialSystem> *ritual_ZNK26QSSGRenderContextInterface20customMaterialSystemEv(
    const QSSGRenderContextInterface *self) {
  return &(self->customMaterialSystem());
}

//  const std::unique_ptr<QSSGProgramGenerator>
//      &QSSGRenderContextInterface::shaderProgramGenerator() const
extern "C" Q_DECL_EXPORT
const std::unique_ptr<QSSGProgramGenerator> *ritual_ZNK26QSSGRenderContextInterface22shaderProgramGeneratorEv(
    const QSSGRenderContextInterface *self) {
  return &(self->shaderProgramGenerator());
}

//  const std::unique_ptr<QSSGDebugDrawSystem>
//      &QSSGRenderContextInterface::debugDrawSystem() const
extern "C" Q_DECL_EXPORT
const std::unique_ptr<QSSGDebugDrawSystem> *ritual_ZNK26QSSGRenderContextInterface15debugDrawSystemEv(
    const QSSGRenderContextInterface *self) {
  return &(self->debugDrawSystem());
}

//  QRhi *QSSGRenderContextInterface::rhi() const
extern "C" Q_DECL_EXPORT
QRhi *ritual_ZNK26QSSGRenderContextInterface3rhiEv(
    const QSSGRenderContextInterface *self) {
  return self->rhi();
}

//  void QSSGRenderContextInterface::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSSGRenderContextInterface4initEv(
    QSSGRenderContextInterface *self) {
  self->init();
}

//  void QSSGRenderContextInterface::releaseCachedResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSSGRenderContextInterface22releaseCachedResourcesEv(
    QSSGRenderContextInterface *self) {
  self->releaseCachedResources();
}

//  const std::unique_ptr<QSSGPerFrameAllocator>
//      &QSSGRenderContextInterface::perFrameAllocator() const
extern "C" Q_DECL_EXPORT
const std::unique_ptr<QSSGPerFrameAllocator> *ritual_ZNK26QSSGRenderContextInterface17perFrameAllocatorEv(
    const QSSGRenderContextInterface *self) {
  return &(self->perFrameAllocator());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrendershaderlibrarymanager_p.h>

//  reads the data member std::shared_ptr<QSSGShaderLibraryManager>
//      QSSGRenderContextInterface::m_shaderLibraryManager
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGShaderLibraryManager> *ritual_get_26QSSGRenderContextInterface22m_shaderLibraryManager(
    QSSGRenderContextInterface *self) {
  return new std::shared_ptr<QSSGShaderLibraryManager>(self->m_shaderLibraryManager);
}

//  writes the data member std::shared_ptr<QSSGShaderLibraryManager>
//      QSSGRenderContextInterface::m_shaderLibraryManager
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGRenderContextInterface22m_shaderLibraryManager(
    QSSGRenderContextInterface *self,
    const std::shared_ptr<QSSGShaderLibraryManager> *value) {
  self->m_shaderLibraryManager = value ? *value : std::shared_ptr<QSSGShaderLibraryManager>();
}

//  a std::shared_ptr<QSSGShaderLibraryManager> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGShaderLibraryManager *ritual_get_QSSGRenderContextInterface__ssp_QSSGShaderLibraryManager(
    std::shared_ptr<QSSGShaderLibraryManager> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGShaderLibraryManager> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGShaderLibraryManager> *ritual_share_QSSGRenderContextInterface__ssp_QSSGShaderLibraryManager(
    QSSGShaderLibraryManager *self) {
  return new std::shared_ptr<QSSGShaderLibraryManager>(self);
}

//  a std::shared_ptr<QSSGShaderLibraryManager> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRenderContextInterface__ssp_QSSGShaderLibraryManager(
    std::shared_ptr<QSSGShaderLibraryManager> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderContextInterface, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderContextInterface() {
  return new QMetaType(QMetaType::fromType<QSSGRenderContextInterface>());
}
