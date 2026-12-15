//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiD3D11NativeHandles, a struct: what a QRhi that draws by Direct 3D 11
//  draws with. Qt declares it in 'rhi/qrhi_platform.h', which 'rhi/qrhi.h'
//  brings in, gives its objects in 'QRhi::nativeHandles' and takes them in
//  'QRhi::create'. Each data member is read and written by rituals of its
//  own. The dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

#if defined(Q_OS_WIN)

//  QRhiD3D11NativeHandles::QRhiD3D11NativeHandles(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiD3D11NativeHandles *ritual_cute_rhi_d3d11_native_handles_new() {
  return new QRhiD3D11NativeHandles();
}

//  QRhiD3D11NativeHandles::QRhiD3D11NativeHandles(const
//      QRhiD3D11NativeHandles &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiD3D11NativeHandles *ritual_cute_rhi_d3d11_native_handles_copy(
    const QRhiD3D11NativeHandles *other) {
  return new QRhiD3D11NativeHandles(*other);
}

//  QRhiD3D11NativeHandles::~QRhiD3D11NativeHandles(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_d3d11_native_handles_drop(
    QRhiD3D11NativeHandles *self) {
  delete self;
}

//  reads the data member void *QRhiD3D11NativeHandles::dev
extern "C" Q_DECL_EXPORT
void *ritual_cute_rhi_d3d11_native_handles_dev(
    const QRhiD3D11NativeHandles *self) {
  return self->dev;
}

//  writes the data member void *QRhiD3D11NativeHandles::dev
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_d3d11_native_handles_set_dev(
    QRhiD3D11NativeHandles *self,
    void *value) {
  self->dev = value;
}

//  reads the data member void *QRhiD3D11NativeHandles::context
extern "C" Q_DECL_EXPORT
void *ritual_cute_rhi_d3d11_native_handles_context(
    const QRhiD3D11NativeHandles *self) {
  return self->context;
}

//  writes the data member void *QRhiD3D11NativeHandles::context
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_d3d11_native_handles_set_context(
    QRhiD3D11NativeHandles *self,
    void *value) {
  self->context = value;
}

//  reads the data member int QRhiD3D11NativeHandles::featureLevel
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_d3d11_native_handles_feature_level(
    const QRhiD3D11NativeHandles *self) {
  return self->featureLevel;
}

//  writes the data member int QRhiD3D11NativeHandles::featureLevel
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_d3d11_native_handles_set_feature_level(
    QRhiD3D11NativeHandles *self,
    int value) {
  self->featureLevel = value;
}

//  reads the data member quint32 QRhiD3D11NativeHandles::adapterLuidLow
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_d3d11_native_handles_adapter_luid_low(
    const QRhiD3D11NativeHandles *self) {
  return self->adapterLuidLow;
}

//  writes the data member quint32 QRhiD3D11NativeHandles::adapterLuidLow
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_d3d11_native_handles_set_adapter_luid_low(
    QRhiD3D11NativeHandles *self,
    quint32 value) {
  self->adapterLuidLow = value;
}

//  reads the data member qint32 QRhiD3D11NativeHandles::adapterLuidHigh
extern "C" Q_DECL_EXPORT
qint32 ritual_cute_rhi_d3d11_native_handles_adapter_luid_high(
    const QRhiD3D11NativeHandles *self) {
  return self->adapterLuidHigh;
}

//  writes the data member qint32 QRhiD3D11NativeHandles::adapterLuidHigh
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_d3d11_native_handles_set_adapter_luid_high(
    QRhiD3D11NativeHandles *self,
    qint32 value) {
  self->adapterLuidHigh = value;
}

#endif  // defined(Q_OS_WIN)
