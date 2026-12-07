//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrhisupport_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrhisupport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qstring.h>
#include <QtQuick/qquickgraphicsconfiguration.h>

//  QSGRhiSupport *QSGRhiSupport::instance_internal()
extern "C" Q_DECL_EXPORT
QSGRhiSupport *ritual_ZN13QSGRhiSupport17instance_internalEv() {
  return QSGRhiSupport::instance_internal();
}

//  QSGRhiSupport *QSGRhiSupport::instance()
extern "C" Q_DECL_EXPORT
QSGRhiSupport *ritual_ZN13QSGRhiSupport8instanceEv() {
  return QSGRhiSupport::instance();
}

//  int QSGRhiSupport::chooseSampleCount(int samples, QRhi *rhi)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QSGRhiSupport17chooseSampleCountEiP4QRhi(
    int samples,
    QRhi *rhi) {
  return QSGRhiSupport::chooseSampleCount(samples, rhi);
}

//  int QSGRhiSupport::chooseSampleCountForWindowWithRhi(QWindow *window,
//      QRhi *rhi)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QSGRhiSupport33chooseSampleCountForWindowWithRhiEP7QWindowP4QRhi(
    QWindow *window,
    QRhi *rhi) {
  return QSGRhiSupport::chooseSampleCountForWindowWithRhi(window, rhi);
}

//  QImage QSGRhiSupport::grabAndBlockInCurrentFrame(QRhi *rhi,
//      QRhiCommandBuffer *cb, QRhiTexture *src)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN13QSGRhiSupport26grabAndBlockInCurrentFrameEP4QRhiP17QRhiCommandBufferP11QRhiTexture(
    QRhi *rhi,
    QRhiCommandBuffer *cb,
    QRhiTexture *src) {
  return new QImage(QSGRhiSupport::grabAndBlockInCurrentFrame(rhi, cb, src));
}

//  void QSGRhiSupport::checkEnvQSgInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRhiSupport15checkEnvQSgInfoEv() {
  QSGRhiSupport::checkEnvQSgInfo();
}

#if QT_CONFIG(opengl)
//  QRhiTexture::Format QSGRhiSupport::toRhiTextureFormatFromGL(uint format,
//      QRhiTexture::Flags *flags)
extern "C" Q_DECL_EXPORT
QRhiTexture::Format ritual_ZN13QSGRhiSupport24toRhiTextureFormatFromGLEjP6QFlagsIN11QRhiTexture4FlagEE(
    uint format,
    QRhiTexture::Flags *flags) {
  return QSGRhiSupport::toRhiTextureFormatFromGL(format, flags);
}
#endif  // QT_CONFIG(opengl)

#if QT_CONFIG(vulkan)
//  QRhiTexture::Format QSGRhiSupport::toRhiTextureFormatFromVulkan(uint
//      format, QRhiTexture::Flags *flags)
extern "C" Q_DECL_EXPORT
QRhiTexture::Format ritual_ZN13QSGRhiSupport28toRhiTextureFormatFromVulkanEjP6QFlagsIN11QRhiTexture4FlagEE(
    uint format,
    QRhiTexture::Flags *flags) {
  return QSGRhiSupport::toRhiTextureFormatFromVulkan(format, flags);
}
#endif  // QT_CONFIG(vulkan)

#if QT_CONFIG(metal)
//  QRhiTexture::Format QSGRhiSupport::toRhiTextureFormatFromMetal(uint
//      format, QRhiTexture::Flags *flags)
extern "C" Q_DECL_EXPORT
QRhiTexture::Format ritual_ZN13QSGRhiSupport27toRhiTextureFormatFromMetalEjP6QFlagsIN11QRhiTexture4FlagEE(
    uint format,
    QRhiTexture::Flags *flags) {
  return QSGRhiSupport::toRhiTextureFormatFromMetal(format, flags);
}
#endif  // QT_CONFIG(metal)

//  void QSGRhiSupport::configure(QSGRendererInterface::GraphicsApi api)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRhiSupport9configureEN20QSGRendererInterface11GraphicsApiE(
    QSGRhiSupport *self,
    QSGRendererInterface::GraphicsApi api) {
  self->configure(api);
}

//  QRhi::Implementation QSGRhiSupport::rhiBackend() const
extern "C" Q_DECL_EXPORT
QRhi::Implementation ritual_ZNK13QSGRhiSupport10rhiBackendEv(
    const QSGRhiSupport *self) {
  return self->rhiBackend();
}

//  QString QSGRhiSupport::rhiBackendName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QSGRhiSupport14rhiBackendNameEv(
    const QSGRhiSupport *self) {
  return new QString(self->rhiBackendName());
}

//  QSGRendererInterface::GraphicsApi QSGRhiSupport::graphicsApi() const
extern "C" Q_DECL_EXPORT
QSGRendererInterface::GraphicsApi ritual_ZNK13QSGRhiSupport11graphicsApiEv(
    const QSGRhiSupport *self) {
  return self->graphicsApi();
}

//  QSurface::SurfaceType QSGRhiSupport::windowSurfaceType() const
extern "C" Q_DECL_EXPORT
QSurface::SurfaceType ritual_ZNK13QSGRhiSupport17windowSurfaceTypeEv(
    const QSGRhiSupport *self) {
  return self->windowSurfaceType();
}

//  const void *QSGRhiSupport::rifResource(QSGRendererInterface::Resource
//      res, const QSGDefaultRenderContext *rc, const QQuickWindow *w)
extern "C" Q_DECL_EXPORT
const void *ritual_ZN13QSGRhiSupport11rifResourceEN20QSGRendererInterface8ResourceEPK23QSGDefaultRenderContextPK12QQuickWindow(
    QSGRhiSupport *self,
    QSGRendererInterface::Resource res,
    const QSGDefaultRenderContext *rc,
    const QQuickWindow *w) {
  return self->rifResource(res, rc, w);
}

//  QOffscreenSurface *QSGRhiSupport::maybeCreateOffscreenSurface(QWindow
//      *window)
extern "C" Q_DECL_EXPORT
QOffscreenSurface *ritual_ZN13QSGRhiSupport27maybeCreateOffscreenSurfaceEP7QWindow(
    QSGRhiSupport *self,
    QWindow *window) {
  return self->maybeCreateOffscreenSurface(window);
}

//  RhiCreateResult QSGRhiSupport::createRhi(QQuickWindow *window, QSurface
//      *offscreenSurface, bool forcePreferSwRenderer)
extern "C" Q_DECL_EXPORT
QSGRhiSupport::RhiCreateResult *ritual_ZN13QSGRhiSupport9createRhiEP12QQuickWindowP8QSurfaceb(
    QSGRhiSupport *self,
    QQuickWindow *window,
    QSurface *offscreenSurface,
    bool forcePreferSwRenderer) {
  return new QSGRhiSupport::RhiCreateResult(
      self->createRhi(
          window,
          offscreenSurface,
          forcePreferSwRenderer));
}

//  void QSGRhiSupport::destroyRhi(QRhi *rhi, const
//      QQuickGraphicsConfiguration &config)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRhiSupport10destroyRhiEP4QRhiRK27QQuickGraphicsConfiguration(
    QSGRhiSupport *self,
    QRhi *rhi,
    const QQuickGraphicsConfiguration *config) {
  self->destroyRhi(rhi, *config);
}

//  void QSGRhiSupport::prepareWindowForRhi(QQuickWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRhiSupport19prepareWindowForRhiEP12QQuickWindow(
    QSGRhiSupport *self,
    QQuickWindow *window) {
  self->prepareWindowForRhi(window);
}

//  QImage QSGRhiSupport::grabOffscreen(QQuickWindow *window)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN13QSGRhiSupport13grabOffscreenEP12QQuickWindow(
    QSGRhiSupport *self,
    QQuickWindow *window) {
  return new QImage(self->grabOffscreen(window));
}

//  void QSGRhiSupport::applySwapChainFormat(QRhiSwapChain *scWithWindowSet,
//      QQuickWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRhiSupport20applySwapChainFormatEP13QRhiSwapChainP12QQuickWindow(
    QSGRhiSupport *self,
    QRhiSwapChain *scWithWindowSet,
    QQuickWindow *window) {
  self->applySwapChainFormat(scWithWindowSet, window);
}

//  QRhiTexture::Format QSGRhiSupport::toRhiTextureFormat(uint nativeFormat,
//      QRhiTexture::Flags *flags) const
extern "C" Q_DECL_EXPORT
QRhiTexture::Format ritual_ZNK13QSGRhiSupport18toRhiTextureFormatEjP6QFlagsIN11QRhiTexture4FlagEE(
    const QSGRhiSupport *self,
    uint nativeFormat,
    QRhiTexture::Flags *flags) {
  return self->toRhiTextureFormat(nativeFormat, flags);
}

//  bool QSGRhiSupport::attemptReinitWithSwRastUponFail() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QSGRhiSupport31attemptReinitWithSwRastUponFailEv(
    const QSGRhiSupport *self) {
  return self->attemptReinitWithSwRastUponFail();
}

//  QSGRhiSupport::QSGRhiSupport()
extern "C" Q_DECL_EXPORT
QSGRhiSupport *ritual_ZN13QSGRhiSupportC1Ev() {
  return new QSGRhiSupport();
}

//  void QSGRhiSupport::applySettings()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRhiSupport13applySettingsEv(QSGRhiSupport *self) {
  self->applySettings();
}

//  void QSGRhiSupport::adjustToPlatformQuirks()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRhiSupport22adjustToPlatformQuirksEv(
    QSGRhiSupport *self) {
  self->adjustToPlatformQuirks();
}

//  void QSGRhiSupport::preparePipelineCache(QRhi *rhi, QQuickWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRhiSupport20preparePipelineCacheEP4QRhiP12QQuickWindow(
    QSGRhiSupport *self,
    QRhi *rhi,
    QQuickWindow *window) {
  self->preparePipelineCache(rhi, window);
}

//  void QSGRhiSupport::finalizePipelineCache(QRhi *rhi, const
//      QQuickGraphicsConfiguration &config)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRhiSupport21finalizePipelineCacheEP4QRhiRK27QQuickGraphicsConfiguration(
    QSGRhiSupport *self,
    QRhi *rhi,
    const QQuickGraphicsConfiguration *config) {
  self->finalizePipelineCache(rhi, *config);
}

//  QSGRhiSupport::~QSGRhiSupport()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGRhiSupportD1Ev(QSGRhiSupport *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGRhiSupport::QSGRhiSupport(const QSGRhiSupport &other)
extern "C" Q_DECL_EXPORT
QSGRhiSupport *ritual_ZN13QSGRhiSupportC1ERKS_(const QSGRhiSupport *other) {
  return new QSGRhiSupport(*other);
}

//  reads the data member bool QSGRhiSupport::m_settingsApplied
extern "C" Q_DECL_EXPORT
bool ritual_get_13QSGRhiSupport17m_settingsApplied(QSGRhiSupport *self) {
  return self->m_settingsApplied;
}

//  writes the data member bool QSGRhiSupport::m_settingsApplied
extern "C" Q_DECL_EXPORT
void ritual_set_13QSGRhiSupport17m_settingsApplied(
    QSGRhiSupport *self,
    bool value) {
  self->m_settingsApplied = value;
}

//  reads the data member QRhi::Implementation QSGRhiSupport::m_rhiBackend
extern "C" Q_DECL_EXPORT
QRhi::Implementation ritual_get_13QSGRhiSupport12m_rhiBackend(
    QSGRhiSupport *self) {
  return self->m_rhiBackend;
}

//  writes the data member QRhi::Implementation QSGRhiSupport::m_rhiBackend
extern "C" Q_DECL_EXPORT
void ritual_set_13QSGRhiSupport12m_rhiBackend(
    QSGRhiSupport *self,
    QRhi::Implementation value) {
  self->m_rhiBackend = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGRhiSupport, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGRhiSupport() {
  return new QMetaType(QMetaType::fromType<QSGRhiSupport>());
}
