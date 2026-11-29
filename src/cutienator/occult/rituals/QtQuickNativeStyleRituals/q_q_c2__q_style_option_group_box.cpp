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
#include <QtGui/qcolor.h>

//  QStyleOptionGroupBox &QQC2::QStyleOptionGroupBox::operator=(const
//      QStyleOptionGroupBox &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionGroupBox *ritual_ZN4QQC220QStyleOptionGroupBoxaSERKS0_(
    QQC2::QStyleOptionGroupBox *self,
    const QQC2::QStyleOptionGroupBox *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QStyleOptionFrame::FrameFeatures
//      QQC2::QStyleOptionGroupBox::features
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionGroupBox8features(
    QQC2::QStyleOptionGroupBox *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member QStyleOptionFrame::FrameFeatures
//      QQC2::QStyleOptionGroupBox::features
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionGroupBox8features(
    QQC2::QStyleOptionGroupBox *self,
    int value) {
  self->features = QFlags<QQC2::QStyleOptionFrame::FrameFeature>::fromInt(value);
}

//  reads the data member QString QQC2::QStyleOptionGroupBox::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC220QStyleOptionGroupBox4text(
    QQC2::QStyleOptionGroupBox *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionGroupBox::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionGroupBox4text(
    QQC2::QStyleOptionGroupBox *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member Qt::Alignment
//      QQC2::QStyleOptionGroupBox::textAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionGroupBox13textAlignment(
    QQC2::QStyleOptionGroupBox *self) {
  return static_cast<int>(self->textAlignment.toInt());
}

//  writes the data member Qt::Alignment
//      QQC2::QStyleOptionGroupBox::textAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionGroupBox13textAlignment(
    QQC2::QStyleOptionGroupBox *self,
    int value) {
  self->textAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member QColor QQC2::QStyleOptionGroupBox::textColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC220QStyleOptionGroupBox9textColor(
    QQC2::QStyleOptionGroupBox *self) {
  return &self->textColor;
}

//  writes the data member QColor QQC2::QStyleOptionGroupBox::textColor
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionGroupBox9textColor(
    QQC2::QStyleOptionGroupBox *self,
    const QColor *value) {
  self->textColor = *value;
}

//  reads the data member int QQC2::QStyleOptionGroupBox::lineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionGroupBox9lineWidth(
    QQC2::QStyleOptionGroupBox *self) {
  return self->lineWidth;
}

//  writes the data member int QQC2::QStyleOptionGroupBox::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionGroupBox9lineWidth(
    QQC2::QStyleOptionGroupBox *self,
    int value) {
  self->lineWidth = value;
}

//  reads the data member int QQC2::QStyleOptionGroupBox::midLineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionGroupBox12midLineWidth(
    QQC2::QStyleOptionGroupBox *self) {
  return self->midLineWidth;
}

//  writes the data member int QQC2::QStyleOptionGroupBox::midLineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionGroupBox12midLineWidth(
    QQC2::QStyleOptionGroupBox *self,
    int value) {
  self->midLineWidth = value;
}
