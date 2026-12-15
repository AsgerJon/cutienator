//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiInitParams, a struct that holds nothing: the base of what a program
//  makes a QRhi with, of which each graphics API has its own, as
//  QRhiGles2InitParams. Qt declares it in 'rhi/qrhi.h' and takes its objects
//  in 'QRhi::create'. The dev tooling writes no ritual file for a class of
//  that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiInitParams::QRhiInitParams(), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiInitParams *ritual_cute_rhi_init_params_new() {
  return new QRhiInitParams();
}

//  QRhiInitParams::QRhiInitParams(const QRhiInitParams &other), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
QRhiInitParams *ritual_cute_rhi_init_params_copy(
    const QRhiInitParams *other) {
  return new QRhiInitParams(*other);
}

//  QRhiInitParams::~QRhiInitParams(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_init_params_drop(QRhiInitParams *self) {
  delete self;
}
