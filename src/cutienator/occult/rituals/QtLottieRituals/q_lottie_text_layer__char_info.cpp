//  Written by dev_tooling.RitualGenerator from the records of
//  QtLottie/6.12.0/QtLottie/private/qlottietextlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtLottie/QtLottie>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottietextlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpainterpath.h>

//  QLottieTextLayer::CharInfo::CharInfo()
extern "C" Q_DECL_EXPORT
QLottieTextLayer::CharInfo *ritual_ZN16QLottieTextLayer8CharInfoC1Ev() {
  return new QLottieTextLayer::CharInfo();
}

//  reads the data member qreal QLottieTextLayer::CharInfo::advanceWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QLottieTextLayer8CharInfo12advanceWidth(
    QLottieTextLayer::CharInfo *self) {
  return self->advanceWidth;
}

//  writes the data member qreal QLottieTextLayer::CharInfo::advanceWidth
extern "C" Q_DECL_EXPORT
void ritual_set_16QLottieTextLayer8CharInfo12advanceWidth(
    QLottieTextLayer::CharInfo *self,
    qreal value) {
  self->advanceWidth = value;
}

//  reads the data member QPainterPath QLottieTextLayer::CharInfo::glyphPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_16QLottieTextLayer8CharInfo9glyphPath(
    QLottieTextLayer::CharInfo *self) {
  return &self->glyphPath;
}

//  writes the data member QPainterPath QLottieTextLayer::CharInfo::glyphPath
extern "C" Q_DECL_EXPORT
void ritual_set_16QLottieTextLayer8CharInfo9glyphPath(
    QLottieTextLayer::CharInfo *self,
    const QPainterPath *value) {
  self->glyphPath = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QLottieTextLayer::CharInfo::~CharInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLottieTextLayer8CharInfoD1Ev(
    QLottieTextLayer::CharInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLottieTextLayer::CharInfo, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLottieTextLayer_CharInfo() {
  return new QMetaType(QMetaType::fromType<QLottieTextLayer::CharInfo>());
}
