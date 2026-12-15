//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiD3D12InitParams, a struct: what a program makes a QRhi with that
//  draws by Direct 3D 12. Qt declares it in 'rhi/qrhi_platform.h', which
//  'rhi/qrhi.h' brings in, and takes its objects in 'QRhi::create'. Each
//  data member is read and written by rituals of its own. The dev tooling
//  writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

#if defined(Q_OS_WIN)

//  QRhiD3D12InitParams::QRhiD3D12InitParams(), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiD3D12InitParams *ritual_cute_rhi_d3d12_init_params_new() {
  return new QRhiD3D12InitParams();
}

//  QRhiD3D12InitParams::QRhiD3D12InitParams(const QRhiD3D12InitParams
//      &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiD3D12InitParams *ritual_cute_rhi_d3d12_init_params_copy(
    const QRhiD3D12InitParams *other) {
  return new QRhiD3D12InitParams(*other);
}

//  QRhiD3D12InitParams::~QRhiD3D12InitParams(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_d3d12_init_params_drop(QRhiD3D12InitParams *self) {
  delete self;
}

//  reads the data member bool QRhiD3D12InitParams::enableDebugLayer
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_d3d12_init_params_enable_debug_layer(
    const QRhiD3D12InitParams *self) {
  return self->enableDebugLayer;
}

//  writes the data member bool QRhiD3D12InitParams::enableDebugLayer
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_d3d12_init_params_set_enable_debug_layer(
    QRhiD3D12InitParams *self,
    bool value) {
  self->enableDebugLayer = value;
}

#endif  // defined(Q_OS_WIN)
