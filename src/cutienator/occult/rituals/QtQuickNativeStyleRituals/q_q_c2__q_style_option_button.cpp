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

#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtCore/qsize.h>

//  QStyleOptionButton &QQC2::QStyleOptionButton::operator=(const
//      QStyleOptionButton &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionButton *ritual_ZN4QQC218QStyleOptionButtonaSERKS0_(
    QQC2::QStyleOptionButton *self,
    const QQC2::QStyleOptionButton *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member ButtonFeatures QQC2::QStyleOptionButton::features
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionButton8features(
    QQC2::QStyleOptionButton *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member ButtonFeatures QQC2::QStyleOptionButton::features
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionButton8features(
    QQC2::QStyleOptionButton *self,
    int value) {
  self->features = QFlags<QQC2::QStyleOptionButton::ButtonFeature>::fromInt(value);
}

//  reads the data member QString QQC2::QStyleOptionButton::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC218QStyleOptionButton4text(
    QQC2::QStyleOptionButton *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionButton::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionButton4text(
    QQC2::QStyleOptionButton *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QIcon QQC2::QStyleOptionButton::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC218QStyleOptionButton4icon(
    QQC2::QStyleOptionButton *self) {
  return &self->icon;
}

//  writes the data member QIcon QQC2::QStyleOptionButton::icon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionButton4icon(
    QQC2::QStyleOptionButton *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member QSize QQC2::QStyleOptionButton::iconSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC218QStyleOptionButton8iconSize(
    QQC2::QStyleOptionButton *self) {
  return &self->iconSize;
}

//  writes the data member QSize QQC2::QStyleOptionButton::iconSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionButton8iconSize(
    QQC2::QStyleOptionButton *self,
    const QSize *value) {
  self->iconSize = *value;
}
