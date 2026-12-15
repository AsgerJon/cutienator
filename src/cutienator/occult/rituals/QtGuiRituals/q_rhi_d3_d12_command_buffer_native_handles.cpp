//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiD3D12CommandBufferNativeHandles, a struct: what Direct 3D 12 records
//  the drawing of a QRhiCommandBuffer into. Qt declares it in
//  'rhi/qrhi_platform.h', which 'rhi/qrhi.h' brings in, and gives its
//  objects in 'QRhiCommandBuffer::nativeHandles'. Each data member is read
//  and written by rituals of its own. The dev tooling writes no ritual file
//  for a class of that folder.
#include <QtGui/rhi/qrhi.h>

#if defined(Q_OS_WIN)

//  QRhiD3D12CommandBufferNativeHandles::
//      QRhiD3D12CommandBufferNativeHandles(), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiD3D12CommandBufferNativeHandles *ritual_cute_rhi_d3d12_cb_handles_new() {
  return new QRhiD3D12CommandBufferNativeHandles();
}

//  QRhiD3D12CommandBufferNativeHandles::
//      QRhiD3D12CommandBufferNativeHandles(const
//      QRhiD3D12CommandBufferNativeHandles &other), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiD3D12CommandBufferNativeHandles *ritual_cute_rhi_d3d12_cb_handles_copy(
    const QRhiD3D12CommandBufferNativeHandles *other) {
  return new QRhiD3D12CommandBufferNativeHandles(*other);
}

//  QRhiD3D12CommandBufferNativeHandles::
//      ~QRhiD3D12CommandBufferNativeHandles(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_d3d12_cb_handles_drop(
    QRhiD3D12CommandBufferNativeHandles *self) {
  delete self;
}

//  reads the data member void
//      *QRhiD3D12CommandBufferNativeHandles::commandList
extern "C" Q_DECL_EXPORT
void *ritual_cute_rhi_d3d12_cb_handles_command_list(
    const QRhiD3D12CommandBufferNativeHandles *self) {
  return self->commandList;
}

//  writes the data member void
//      *QRhiD3D12CommandBufferNativeHandles::commandList
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_d3d12_cb_handles_set_command_list(
    QRhiD3D12CommandBufferNativeHandles *self,
    void *value) {
  self->commandList = value;
}

#endif  // defined(Q_OS_WIN)
