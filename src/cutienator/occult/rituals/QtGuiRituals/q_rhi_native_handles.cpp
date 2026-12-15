//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiNativeHandles, a struct that holds nothing: the base of what a QRhi
//  draws with, of which each graphics API has its own, as
//  QRhiGles2NativeHandles. Qt declares it in 'rhi/qrhi.h', gives its objects
//  in 'QRhi::nativeHandles' and takes them in 'QRhi::create'. The dev
//  tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiNativeHandles::QRhiNativeHandles(), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiNativeHandles *ritual_cute_rhi_native_handles_new() {
  return new QRhiNativeHandles();
}

//  QRhiNativeHandles::QRhiNativeHandles(const QRhiNativeHandles &other),
//      which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiNativeHandles *ritual_cute_rhi_native_handles_copy(
    const QRhiNativeHandles *other) {
  return new QRhiNativeHandles(*other);
}

//  QRhiNativeHandles::~QRhiNativeHandles(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_native_handles_drop(QRhiNativeHandles *self) {
  delete self;
}
