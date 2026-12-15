//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiAdapter, an eldritch class: a graphics card, as Qt's rendering layer
//  finds it. Qt declares it in 'rhi/qrhi.h' and hands out its objects in
//  'QRhi::enumerateAdapters', whose rituals are in q_rhi.cpp. The dev
//  tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  virtual QRhiDriverInfo QRhiAdapter::info() const
extern "C" Q_DECL_EXPORT
QRhiDriverInfo *ritual_cute_rhi_adapter_info(const QRhiAdapter *self) {
  return new QRhiDriverInfo(self->info());
}

//  virtual QRhiAdapter::~QRhiAdapter()
//  Who asks for the adapters removes them, says Qt: that is Python.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_adapter_drop(QRhiAdapter *self) {
  delete self;
}
