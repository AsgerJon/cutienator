//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiSwapChainProxyData, a struct: what Qt asked a window on the main
//  thread, for a swap chain used on another one. Qt declares it in
//  'rhi/qrhi.h', gives its objects in 'QRhi::updateSwapChainProxyData' and
//  takes them in 'QRhiSwapChain::setProxyData'. It has one data member, two
//  addresses Qt alone has a use for, read and written one at a time. The dev
//  tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiSwapChainProxyData::QRhiSwapChainProxyData(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiSwapChainProxyData *ritual_cute_rhi_proxy_data_new() {
  return new QRhiSwapChainProxyData();
}

//  QRhiSwapChainProxyData::QRhiSwapChainProxyData(const
//      QRhiSwapChainProxyData &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiSwapChainProxyData *ritual_cute_rhi_proxy_data_copy(
    const QRhiSwapChainProxyData *other) {
  return new QRhiSwapChainProxyData(*other);
}

//  QRhiSwapChainProxyData::~QRhiSwapChainProxyData(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_proxy_data_drop(QRhiSwapChainProxyData *self) {
  delete self;
}

//  reads one of the two of the data member 'void
//      *QRhiSwapChainProxyData::reserved[2]'; Python hands 0 or 1
extern "C" Q_DECL_EXPORT
void *ritual_cute_rhi_proxy_data_reserved_at(
    const QRhiSwapChainProxyData *self,
    int index) {
  return self->reserved[index];
}

//  writes one of the two of the data member 'void
//      *QRhiSwapChainProxyData::reserved[2]'; Python hands 0 or 1
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_proxy_data_set_reserved_at(
    QRhiSwapChainProxyData *self,
    int index,
    void *value) {
  self->reserved[index] = value;
}
