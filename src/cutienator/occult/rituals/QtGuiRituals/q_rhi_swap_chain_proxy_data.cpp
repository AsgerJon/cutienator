//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiSwapChainProxyData::~QRhiSwapChainProxyData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRhiSwapChainProxyDataD1Ev(QRhiSwapChainProxyData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiSwapChainProxyData::QRhiSwapChainProxyData()
extern "C" Q_DECL_EXPORT
QRhiSwapChainProxyData *ritual_ZN22QRhiSwapChainProxyDataC1Ev() {
  return new QRhiSwapChainProxyData();
}

//  QRhiSwapChainProxyData::QRhiSwapChainProxyData(const
//      QRhiSwapChainProxyData &other)
extern "C" Q_DECL_EXPORT
QRhiSwapChainProxyData *ritual_ZN22QRhiSwapChainProxyDataC1ERKS_(
    const QRhiSwapChainProxyData *other) {
  return new QRhiSwapChainProxyData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiSwapChainProxyData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiSwapChainProxyData() {
  return new QMetaType(QMetaType::fromType<QRhiSwapChainProxyData>());
}
