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

//  QStyleOptionComplex &QQC2::QStyleOptionComplex::operator=(const
//      QStyleOptionComplex &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionComplex *ritual_ZN4QQC219QStyleOptionComplexaSERKS0_(
    QQC2::QStyleOptionComplex *self,
    const QQC2::QStyleOptionComplex *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QStyle::SubControls
//      QQC2::QStyleOptionComplex::subControls
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC219QStyleOptionComplex11subControls(
    QQC2::QStyleOptionComplex *self) {
  return static_cast<int>(self->subControls.toInt());
}

//  writes the data member QStyle::SubControls
//      QQC2::QStyleOptionComplex::subControls
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionComplex11subControls(
    QQC2::QStyleOptionComplex *self,
    int value) {
  self->subControls = QFlags<QQC2::QStyle::SubControl>::fromInt(value);
}

//  reads the data member QStyle::SubControls
//      QQC2::QStyleOptionComplex::activeSubControls
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC219QStyleOptionComplex17activeSubControls(
    QQC2::QStyleOptionComplex *self) {
  return static_cast<int>(self->activeSubControls.toInt());
}

//  writes the data member QStyle::SubControls
//      QQC2::QStyleOptionComplex::activeSubControls
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionComplex17activeSubControls(
    QQC2::QStyleOptionComplex *self,
    int value) {
  self->activeSubControls = QFlags<QQC2::QStyle::SubControl>::fromInt(value);
}
