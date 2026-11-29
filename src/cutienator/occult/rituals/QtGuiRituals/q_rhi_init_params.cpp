//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiInitParams::~QRhiInitParams()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QRhiInitParamsD1Ev(QRhiInitParams *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiInitParams::QRhiInitParams()
extern "C" Q_DECL_EXPORT
QRhiInitParams *ritual_ZN14QRhiInitParamsC1Ev() {
  return new QRhiInitParams();
}

//  QRhiInitParams::QRhiInitParams(const QRhiInitParams &other)
extern "C" Q_DECL_EXPORT
QRhiInitParams *ritual_ZN14QRhiInitParamsC1ERKS_(
    const QRhiInitParams *other) {
  return new QRhiInitParams(*other);
}
