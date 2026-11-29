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

#include <QtGui/qcolor.h>

//  QStyleOptionFocusRect &QQC2::QStyleOptionFocusRect::operator=(const
//      QStyleOptionFocusRect &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionFocusRect *ritual_ZN4QQC221QStyleOptionFocusRectaSERKS0_(
    QQC2::QStyleOptionFocusRect *self,
    const QQC2::QStyleOptionFocusRect *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QColor QQC2::QStyleOptionFocusRect::backgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC221QStyleOptionFocusRect15backgroundColor(
    QQC2::QStyleOptionFocusRect *self) {
  return &self->backgroundColor;
}

//  writes the data member QColor
//      QQC2::QStyleOptionFocusRect::backgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC221QStyleOptionFocusRect15backgroundColor(
    QQC2::QStyleOptionFocusRect *self,
    const QColor *value) {
  self->backgroundColor = *value;
}
