//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiMetalInitParams, a struct: what a program makes a QRhi with that
//  draws by Metal. It holds nothing. Qt declares it in
//  'rhi/qrhi_platform.h', which 'rhi/qrhi.h' brings in, and takes its
//  objects in 'QRhi::create'. The dev tooling writes no ritual file for a
//  class of that folder.
#include <QtGui/rhi/qrhi.h>

#if QT_CONFIG(metal)

//  QRhiMetalInitParams::QRhiMetalInitParams(), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiMetalInitParams *ritual_cute_rhi_metal_init_params_new() {
  return new QRhiMetalInitParams();
}

//  QRhiMetalInitParams::QRhiMetalInitParams(const QRhiMetalInitParams
//      &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiMetalInitParams *ritual_cute_rhi_metal_init_params_copy(
    const QRhiMetalInitParams *other) {
  return new QRhiMetalInitParams(*other);
}

//  QRhiMetalInitParams::~QRhiMetalInitParams(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_metal_init_params_drop(QRhiMetalInitParams *self) {
  delete self;
}

#endif  // QT_CONFIG(metal)
