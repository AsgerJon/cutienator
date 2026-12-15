//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiMetalNativeHandles, a struct: what a QRhi that draws by Metal draws
//  with. Qt declares it in 'rhi/qrhi_platform.h', which 'rhi/qrhi.h' brings
//  in, gives its objects in 'QRhi::nativeHandles' and takes them in
//  'QRhi::create'. Each data member is read and written by rituals of its
//  own. The dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

#if QT_CONFIG(metal)

//  QRhiMetalNativeHandles::QRhiMetalNativeHandles(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiMetalNativeHandles *ritual_cute_rhi_metal_native_handles_new() {
  return new QRhiMetalNativeHandles();
}

//  QRhiMetalNativeHandles::QRhiMetalNativeHandles(const
//      QRhiMetalNativeHandles &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiMetalNativeHandles *ritual_cute_rhi_metal_native_handles_copy(
    const QRhiMetalNativeHandles *other) {
  return new QRhiMetalNativeHandles(*other);
}

//  QRhiMetalNativeHandles::~QRhiMetalNativeHandles(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_metal_native_handles_drop(
    QRhiMetalNativeHandles *self) {
  delete self;
}

//  reads the data member MTLDevice *QRhiMetalNativeHandles::dev
extern "C" Q_DECL_EXPORT
MTLDevice *ritual_cute_rhi_metal_native_handles_dev(
    const QRhiMetalNativeHandles *self) {
  return self->dev;
}

//  writes the data member MTLDevice *QRhiMetalNativeHandles::dev
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_metal_native_handles_set_dev(
    QRhiMetalNativeHandles *self,
    MTLDevice *value) {
  self->dev = value;
}

//  reads the data member MTLCommandQueue *QRhiMetalNativeHandles::cmdQueue
extern "C" Q_DECL_EXPORT
MTLCommandQueue *ritual_cute_rhi_metal_native_handles_cmd_queue(
    const QRhiMetalNativeHandles *self) {
  return self->cmdQueue;
}

//  writes the data member MTLCommandQueue *QRhiMetalNativeHandles::cmdQueue
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_metal_native_handles_set_cmd_queue(
    QRhiMetalNativeHandles *self,
    MTLCommandQueue *value) {
  self->cmdQueue = value;
}

#endif  // QT_CONFIG(metal)
