//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiNullInitParams, a struct that holds nothing: what a program makes a
//  QRhi of the Null backend with. Qt declares it in 'rhi/qrhi_platform.h',
//  which 'rhi/qrhi.h' brings in, and takes its objects in 'QRhi::create'.
//  The dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiNullInitParams::QRhiNullInitParams(), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiNullInitParams *ritual_cute_rhi_null_init_params_new() {
  return new QRhiNullInitParams();
}

//  QRhiNullInitParams::QRhiNullInitParams(const QRhiNullInitParams &other),
//      which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiNullInitParams *ritual_cute_rhi_null_init_params_copy(
    const QRhiNullInitParams *other) {
  return new QRhiNullInitParams(*other);
}

//  QRhiNullInitParams::~QRhiNullInitParams(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_null_init_params_drop(QRhiNullInitParams *self) {
  delete self;
}
