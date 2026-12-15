//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiNullNativeHandles, a struct that holds nothing: what a QRhi of the
//  Null backend draws with. Qt declares it in 'rhi/qrhi_platform.h', which
//  'rhi/qrhi.h' brings in, and gives its objects in 'QRhi::nativeHandles'.
//  The dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiNullNativeHandles::QRhiNullNativeHandles(), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiNullNativeHandles *ritual_cute_rhi_null_native_handles_new() {
  return new QRhiNullNativeHandles();
}

//  QRhiNullNativeHandles::QRhiNullNativeHandles(const QRhiNullNativeHandles
//      &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiNullNativeHandles *ritual_cute_rhi_null_native_handles_copy(
    const QRhiNullNativeHandles *other) {
  return new QRhiNullNativeHandles(*other);
}

//  QRhiNullNativeHandles::~QRhiNullNativeHandles(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_null_native_handles_drop(QRhiNullNativeHandles *self) {
  delete self;
}
