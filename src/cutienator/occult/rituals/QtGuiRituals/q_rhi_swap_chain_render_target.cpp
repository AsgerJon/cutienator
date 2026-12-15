//  Written by hand on 2026-12-15, on his order of 2026-12-14: the ritual of
//  QRhiSwapChainRenderTarget, an eldritch class: what a pass draws into a
//  window by. Qt declares it in 'rhi/qrhi.h' and hands out its objects in
//  'QRhiSwapChain::currentFrameRenderTarget'. The dev tooling writes no
//  ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiSwapChain *QRhiSwapChainRenderTarget::swapChain() const
extern "C" Q_DECL_EXPORT
QRhiSwapChain *ritual_cute_rhi_swap_chain_target_swap_chain(
    const QRhiSwapChainRenderTarget *self) {
  return self->swapChain();
}
