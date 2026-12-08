//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi_platform.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiNullInitParams::~QRhiNullInitParams()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRhiNullInitParamsD1Ev(QRhiNullInitParams *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiNullInitParams::QRhiNullInitParams()
extern "C" Q_DECL_EXPORT
QRhiNullInitParams *ritual_ZN18QRhiNullInitParamsC1Ev() {
  return new QRhiNullInitParams();
}

//  QRhiNullInitParams::QRhiNullInitParams(const QRhiNullInitParams &other)
extern "C" Q_DECL_EXPORT
QRhiNullInitParams *ritual_ZN18QRhiNullInitParamsC1ERKS_(
    const QRhiNullInitParams *other) {
  return new QRhiNullInitParams(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiNullInitParams, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiNullInitParams() {
  return new QMetaType(QMetaType::fromType<QRhiNullInitParams>());
}
