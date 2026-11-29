//  Written by dev_tooling.RitualGenerator from the records of QtQuickNativeS
//  tyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file now stands under
//  the condition Qt builds this module under (macOS and Windows
//  only, as quickcontrols/CMakeLists.txt says), as the module
//  and its global header are not there on Linux. Kept as it is
//  when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/QtQuickNativeStyle>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  QStyleOptionGraphicsItem &QQC2::QStyleOptionGraphicsItem::operator=(const
//      QStyleOptionGraphicsItem &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionGraphicsItem *ritual_ZN4QQC224QStyleOptionGraphicsItemaSERKS0_(
    QQC2::QStyleOptionGraphicsItem *self,
    const QQC2::QStyleOptionGraphicsItem *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QRectF QQC2::QStyleOptionGraphicsItem::exposedRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_4QQC224QStyleOptionGraphicsItem11exposedRect(
    QQC2::QStyleOptionGraphicsItem *self) {
  return &self->exposedRect;
}

//  writes the data member QRectF QQC2::QStyleOptionGraphicsItem::exposedRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC224QStyleOptionGraphicsItem11exposedRect(
    QQC2::QStyleOptionGraphicsItem *self,
    const QRectF *value) {
  self->exposedRect = *value;
}

//  reads the data member qreal QQC2::QStyleOptionGraphicsItem::levelOfDetail
extern "C" Q_DECL_EXPORT
qreal ritual_get_4QQC224QStyleOptionGraphicsItem13levelOfDetail(
    QQC2::QStyleOptionGraphicsItem *self) {
  return self->levelOfDetail;
}

//  writes the data member qreal
//      QQC2::QStyleOptionGraphicsItem::levelOfDetail
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC224QStyleOptionGraphicsItem13levelOfDetail(
    QQC2::QStyleOptionGraphicsItem *self,
    qreal value) {
  self->levelOfDetail = value;
}
