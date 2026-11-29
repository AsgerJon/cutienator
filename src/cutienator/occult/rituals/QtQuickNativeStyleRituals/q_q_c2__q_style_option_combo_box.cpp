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
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtCore/qsize.h>

//  QStyleOptionComboBox &QQC2::QStyleOptionComboBox::operator=(const
//      QStyleOptionComboBox &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionComboBox *ritual_ZN4QQC220QStyleOptionComboBoxaSERKS0_(
    QQC2::QStyleOptionComboBox *self,
    const QQC2::QStyleOptionComboBox *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member bool QQC2::QStyleOptionComboBox::editable
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC220QStyleOptionComboBox8editable(
    QQC2::QStyleOptionComboBox *self) {
  return self->editable;
}

//  writes the data member bool QQC2::QStyleOptionComboBox::editable
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionComboBox8editable(
    QQC2::QStyleOptionComboBox *self,
    bool value) {
  self->editable = value;
}

//  reads the data member QRect QQC2::QStyleOptionComboBox::popupRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC220QStyleOptionComboBox9popupRect(
    QQC2::QStyleOptionComboBox *self) {
  return &self->popupRect;
}

//  writes the data member QRect QQC2::QStyleOptionComboBox::popupRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionComboBox9popupRect(
    QQC2::QStyleOptionComboBox *self,
    const QRect *value) {
  self->popupRect = *value;
}

//  reads the data member bool QQC2::QStyleOptionComboBox::frame
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC220QStyleOptionComboBox5frame(
    QQC2::QStyleOptionComboBox *self) {
  return self->frame;
}

//  writes the data member bool QQC2::QStyleOptionComboBox::frame
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionComboBox5frame(
    QQC2::QStyleOptionComboBox *self,
    bool value) {
  self->frame = value;
}

//  reads the data member QString QQC2::QStyleOptionComboBox::currentText
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC220QStyleOptionComboBox11currentText(
    QQC2::QStyleOptionComboBox *self) {
  return new QString(self->currentText);
}

//  writes the data member QString QQC2::QStyleOptionComboBox::currentText
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionComboBox11currentText(
    QQC2::QStyleOptionComboBox *self,
    const QString *value) {
  self->currentText = *value;
}

//  reads the data member QIcon QQC2::QStyleOptionComboBox::currentIcon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC220QStyleOptionComboBox11currentIcon(
    QQC2::QStyleOptionComboBox *self) {
  return &self->currentIcon;
}

//  writes the data member QIcon QQC2::QStyleOptionComboBox::currentIcon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionComboBox11currentIcon(
    QQC2::QStyleOptionComboBox *self,
    const QIcon *value) {
  self->currentIcon = *value;
}

//  reads the data member QSize QQC2::QStyleOptionComboBox::iconSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC220QStyleOptionComboBox8iconSize(
    QQC2::QStyleOptionComboBox *self) {
  return &self->iconSize;
}

//  writes the data member QSize QQC2::QStyleOptionComboBox::iconSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionComboBox8iconSize(
    QQC2::QStyleOptionComboBox *self,
    const QSize *value) {
  self->iconSize = *value;
}
