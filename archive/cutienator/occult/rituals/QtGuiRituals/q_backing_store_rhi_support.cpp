//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qbackingstorerhisupport_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qbackingstorerhisupport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qsurfaceformat.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformbackingstore.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QBackingStoreRhiSupport::~QBackingStoreRhiSupport()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBackingStoreRhiSupportD1Ev(QBackingStoreRhiSupport *self) {
  delete self;
}

//  void QBackingStoreRhiSupport::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBackingStoreRhiSupport5resetEv(
    QBackingStoreRhiSupport *self) {
  self->reset();
}

//  void QBackingStoreRhiSupport::setFormat(const QSurfaceFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBackingStoreRhiSupport9setFormatERK14QSurfaceFormat(
    QBackingStoreRhiSupport *self,
    const QSurfaceFormat *format) {
  self->setFormat(*format);
}

//  void QBackingStoreRhiSupport::setWindow(QWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBackingStoreRhiSupport9setWindowEP7QWindow(
    QBackingStoreRhiSupport *self,
    QWindow *window) {
  self->setWindow(window);
}

//  void QBackingStoreRhiSupport::setConfig(const
//      QPlatformBackingStoreRhiConfig &config)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBackingStoreRhiSupport9setConfigERK30QPlatformBackingStoreRhiConfig(
    QBackingStoreRhiSupport *self,
    const QPlatformBackingStoreRhiConfig *config) {
  self->setConfig(*config);
}

//  bool QBackingStoreRhiSupport::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QBackingStoreRhiSupport6createEv(
    QBackingStoreRhiSupport *self) {
  return self->create();
}

//  QRhiSwapChain *QBackingStoreRhiSupport::swapChainForWindow(QWindow
//      *window)
extern "C" Q_DECL_EXPORT
QRhiSwapChain *ritual_ZN23QBackingStoreRhiSupport18swapChainForWindowEP7QWindow(
    QBackingStoreRhiSupport *self,
    QWindow *window) {
  return self->swapChainForWindow(window);
}

//  QSurface::SurfaceType QBackingStoreRhiSupport::surfaceTypeForConfig(const
//      QPlatformBackingStoreRhiConfig &config)
extern "C" Q_DECL_EXPORT
QSurface::SurfaceType ritual_ZN23QBackingStoreRhiSupport20surfaceTypeForConfigERK30QPlatformBackingStoreRhiConfig(
    const QPlatformBackingStoreRhiConfig *config) {
  return QBackingStoreRhiSupport::surfaceTypeForConfig(*config);
}

//  bool
//      QBackingStoreRhiSupport::checkForceRhi(QPlatformBackingStoreRhiConfig
//      *outConfig, QSurface::SurfaceType *outType)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QBackingStoreRhiSupport13checkForceRhiEP30QPlatformBackingStoreRhiConfigPN8QSurface11SurfaceTypeE(
    QPlatformBackingStoreRhiConfig *outConfig,
    QSurface::SurfaceType *outType) {
  return QBackingStoreRhiSupport::checkForceRhi(outConfig, outType);
}

//  QRhi::Implementation QBackingStoreRhiSupport::apiToRhiBackend(QPlatformBa
//      ckingStoreRhiConfig::Api api)
extern "C" Q_DECL_EXPORT
QRhi::Implementation ritual_ZN23QBackingStoreRhiSupport15apiToRhiBackendEN30QPlatformBackingStoreRhiConfig3ApiE(
    QPlatformBackingStoreRhiConfig::Api api) {
  return QBackingStoreRhiSupport::apiToRhiBackend(api);
}

//  QRhi *QBackingStoreRhiSupport::rhi() const
extern "C" Q_DECL_EXPORT
QRhi *ritual_ZNK23QBackingStoreRhiSupport3rhiEv(
    const QBackingStoreRhiSupport *self) {
  return self->rhi();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBackingStoreRhiSupport::QBackingStoreRhiSupport()
extern "C" Q_DECL_EXPORT
QBackingStoreRhiSupport *ritual_ZN23QBackingStoreRhiSupportC1Ev() {
  return new QBackingStoreRhiSupport();
}

//  QBackingStoreRhiSupport::QBackingStoreRhiSupport(const
//      QBackingStoreRhiSupport &other)
extern "C" Q_DECL_EXPORT
QBackingStoreRhiSupport *ritual_ZN23QBackingStoreRhiSupportC1ERKS_(
    const QBackingStoreRhiSupport *other) {
  return new QBackingStoreRhiSupport(*other);
}

//  reads the data member QSurfaceFormat QBackingStoreRhiSupport::m_format
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_get_23QBackingStoreRhiSupport8m_format(
    QBackingStoreRhiSupport *self) {
  return &self->m_format;
}

//  writes the data member QSurfaceFormat QBackingStoreRhiSupport::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_23QBackingStoreRhiSupport8m_format(
    QBackingStoreRhiSupport *self,
    const QSurfaceFormat *value) {
  self->m_format = *value;
}

//  reads the data member QWindow * QBackingStoreRhiSupport::m_window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_23QBackingStoreRhiSupport8m_window(
    QBackingStoreRhiSupport *self) {
  return self->m_window;
}

//  writes the data member QWindow * QBackingStoreRhiSupport::m_window
extern "C" Q_DECL_EXPORT
void ritual_set_23QBackingStoreRhiSupport8m_window(
    QBackingStoreRhiSupport *self,
    QWindow *value) {
  self->m_window = value;
}

//  reads the data member QPlatformBackingStoreRhiConfig
//      QBackingStoreRhiSupport::m_config
extern "C" Q_DECL_EXPORT
QPlatformBackingStoreRhiConfig *ritual_get_23QBackingStoreRhiSupport8m_config(
    QBackingStoreRhiSupport *self) {
  return &self->m_config;
}

//  writes the data member QPlatformBackingStoreRhiConfig
//      QBackingStoreRhiSupport::m_config
extern "C" Q_DECL_EXPORT
void ritual_set_23QBackingStoreRhiSupport8m_config(
    QBackingStoreRhiSupport *self,
    const QPlatformBackingStoreRhiConfig *value) {
  self->m_config = *value;
}

//  reads the data member QRhi * QBackingStoreRhiSupport::m_rhi
extern "C" Q_DECL_EXPORT
QRhi *ritual_get_23QBackingStoreRhiSupport5m_rhi(
    QBackingStoreRhiSupport *self) {
  return self->m_rhi;
}

//  writes the data member QRhi * QBackingStoreRhiSupport::m_rhi
extern "C" Q_DECL_EXPORT
void ritual_set_23QBackingStoreRhiSupport5m_rhi(
    QBackingStoreRhiSupport *self,
    QRhi *value) {
  self->m_rhi = value;
}

//  reads the data member QOffscreenSurface *
//      QBackingStoreRhiSupport::m_openGLFallbackSurface
extern "C" Q_DECL_EXPORT
QOffscreenSurface *ritual_get_23QBackingStoreRhiSupport23m_openGLFallbackSurface(
    QBackingStoreRhiSupport *self) {
  return self->m_openGLFallbackSurface;
}

//  writes the data member QOffscreenSurface *
//      QBackingStoreRhiSupport::m_openGLFallbackSurface
extern "C" Q_DECL_EXPORT
void ritual_set_23QBackingStoreRhiSupport23m_openGLFallbackSurface(
    QBackingStoreRhiSupport *self,
    QOffscreenSurface *value) {
  self->m_openGLFallbackSurface = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBackingStoreRhiSupport, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBackingStoreRhiSupport() {
  return new QMetaType(QMetaType::fromType<QBackingStoreRhiSupport>());
}
