//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiSwapChainHdrInfo, a struct: how bright the screen of a window gets.
//  Qt declares it in 'rhi/qrhi.h' and gives its objects in
//  'QRhiSwapChain::hdrInfo'. It has data members alone; one of them,
//  'limits', is a union of two structs of two numbers each, none of which
//  has a name, and each of the four numbers is read by a ritual of its own.
//  The dev tooling writes no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QRhiSwapChainHdrInfo::QRhiSwapChainHdrInfo(), which the compiler writes;
//      made with '()', so every data member is zero
extern "C" Q_DECL_EXPORT
QRhiSwapChainHdrInfo *ritual_cute_rhi_hdr_info_new() {
  return new QRhiSwapChainHdrInfo();
}

//  QRhiSwapChainHdrInfo::QRhiSwapChainHdrInfo(const QRhiSwapChainHdrInfo
//      &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiSwapChainHdrInfo *ritual_cute_rhi_hdr_info_copy(
    const QRhiSwapChainHdrInfo *other) {
  return new QRhiSwapChainHdrInfo(*other);
}

//  QRhiSwapChainHdrInfo::~QRhiSwapChainHdrInfo(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_hdr_info_drop(QRhiSwapChainHdrInfo *self) {
  delete self;
}

//  reads the data member QRhiSwapChainHdrInfo::LimitsType
//      QRhiSwapChainHdrInfo::limitsType
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_hdr_info_limits_type(const QRhiSwapChainHdrInfo *self) {
  return static_cast<int>(self->limitsType);
}

//  writes the data member QRhiSwapChainHdrInfo::LimitsType
//      QRhiSwapChainHdrInfo::limitsType
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_hdr_info_set_limits_type(
    QRhiSwapChainHdrInfo *self,
    int value) {
  self->limitsType = static_cast<QRhiSwapChainHdrInfo::LimitsType>(value);
}

//  reads the data member float
//      QRhiSwapChainHdrInfo::limits.luminanceInNits.minLuminance, which
//      holds a number of its own only where 'limitsType' says so
extern "C" Q_DECL_EXPORT
float ritual_cute_rhi_hdr_info_min_luminance(
    const QRhiSwapChainHdrInfo *self) {
  return self->limits.luminanceInNits.minLuminance;
}

//  reads the data member float
//      QRhiSwapChainHdrInfo::limits.luminanceInNits.maxLuminance, which
//      holds a number of its own only where 'limitsType' says so
extern "C" Q_DECL_EXPORT
float ritual_cute_rhi_hdr_info_max_luminance(
    const QRhiSwapChainHdrInfo *self) {
  return self->limits.luminanceInNits.maxLuminance;
}

//  reads the data member float QRhiSwapChainHdrInfo::
//      limits.colorComponentValue.maxColorComponentValue, which holds a
//      number of its own only where 'limitsType' says so
extern "C" Q_DECL_EXPORT
float ritual_cute_rhi_hdr_info_max_color_component_value(
    const QRhiSwapChainHdrInfo *self) {
  return self->limits.colorComponentValue.maxColorComponentValue;
}

//  reads the data member float QRhiSwapChainHdrInfo::
//      limits.colorComponentValue.maxPotentialColorComponentValue, which
//      holds a number of its own only where 'limitsType' says so
extern "C" Q_DECL_EXPORT
float ritual_cute_rhi_hdr_info_max_potential_color_component_value(
    const QRhiSwapChainHdrInfo *self) {
  return self->limits.colorComponentValue.maxPotentialColorComponentValue;
}

//  reads the data member QRhiSwapChainHdrInfo::LuminanceBehavior
//      QRhiSwapChainHdrInfo::luminanceBehavior
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_hdr_info_luminance_behavior(
    const QRhiSwapChainHdrInfo *self) {
  return static_cast<int>(self->luminanceBehavior);
}

//  writes the data member QRhiSwapChainHdrInfo::LuminanceBehavior
//      QRhiSwapChainHdrInfo::luminanceBehavior
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_hdr_info_set_luminance_behavior(
    QRhiSwapChainHdrInfo *self,
    int value) {
  self->luminanceBehavior =
      static_cast<QRhiSwapChainHdrInfo::LuminanceBehavior>(value);
}

//  reads the data member float QRhiSwapChainHdrInfo::sdrWhiteLevel
extern "C" Q_DECL_EXPORT
float ritual_cute_rhi_hdr_info_sdr_white_level(
    const QRhiSwapChainHdrInfo *self) {
  return self->sdrWhiteLevel;
}

//  writes the data member float QRhiSwapChainHdrInfo::sdrWhiteLevel
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_hdr_info_set_sdr_white_level(
    QRhiSwapChainHdrInfo *self,
    float value) {
  self->sdrWhiteLevel = value;
}

//  the QMetaType of QRhiSwapChainHdrInfo,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiSwapChainHdrInfo() {
  return new QMetaType(QMetaType::fromType<QRhiSwapChainHdrInfo>());
}

