//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiSwapChainHdrInfo::~QRhiSwapChainHdrInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRhiSwapChainHdrInfoD1Ev(QRhiSwapChainHdrInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiSwapChainHdrInfo::QRhiSwapChainHdrInfo()
extern "C" Q_DECL_EXPORT
QRhiSwapChainHdrInfo *ritual_ZN20QRhiSwapChainHdrInfoC1Ev() {
  return new QRhiSwapChainHdrInfo();
}

//  QRhiSwapChainHdrInfo::QRhiSwapChainHdrInfo(const QRhiSwapChainHdrInfo
//      &other)
extern "C" Q_DECL_EXPORT
QRhiSwapChainHdrInfo *ritual_ZN20QRhiSwapChainHdrInfoC1ERKS_(
    const QRhiSwapChainHdrInfo *other) {
  return new QRhiSwapChainHdrInfo(*other);
}

//  reads the data member LimitsType QRhiSwapChainHdrInfo::limitsType
extern "C" Q_DECL_EXPORT
QRhiSwapChainHdrInfo::LimitsType ritual_get_20QRhiSwapChainHdrInfo10limitsType(
    QRhiSwapChainHdrInfo *self) {
  return self->limitsType;
}

//  writes the data member LimitsType QRhiSwapChainHdrInfo::limitsType
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiSwapChainHdrInfo10limitsType(
    QRhiSwapChainHdrInfo *self,
    QRhiSwapChainHdrInfo::LimitsType value) {
  self->limitsType = value;
}

//  reads the data member LuminanceBehavior
//      QRhiSwapChainHdrInfo::luminanceBehavior
extern "C" Q_DECL_EXPORT
QRhiSwapChainHdrInfo::LuminanceBehavior ritual_get_20QRhiSwapChainHdrInfo17luminanceBehavior(
    QRhiSwapChainHdrInfo *self) {
  return self->luminanceBehavior;
}

//  writes the data member LuminanceBehavior
//      QRhiSwapChainHdrInfo::luminanceBehavior
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiSwapChainHdrInfo17luminanceBehavior(
    QRhiSwapChainHdrInfo *self,
    QRhiSwapChainHdrInfo::LuminanceBehavior value) {
  self->luminanceBehavior = value;
}

//  reads the data member float QRhiSwapChainHdrInfo::sdrWhiteLevel
extern "C" Q_DECL_EXPORT
float ritual_get_20QRhiSwapChainHdrInfo13sdrWhiteLevel(
    QRhiSwapChainHdrInfo *self) {
  return self->sdrWhiteLevel;
}

//  writes the data member float QRhiSwapChainHdrInfo::sdrWhiteLevel
extern "C" Q_DECL_EXPORT
void ritual_set_20QRhiSwapChainHdrInfo13sdrWhiteLevel(
    QRhiSwapChainHdrInfo *self,
    float value) {
  self->sdrWhiteLevel = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiSwapChainHdrInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiSwapChainHdrInfo() {
  return new QMetaType(QMetaType::fromType<QRhiSwapChainHdrInfo>());
}
