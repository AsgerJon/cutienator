//  Edited by hand on 2026-11-25: the compiler found no file
//  'QtQuickNativeStyle/QtQuickNativeStyle' in Qt's Linux kit, as Qt
//  builds QtQuickNativeStyle for macOS and Windows only, so the file
//  stands under that condition and includes the header directly.
//  The class is not exported by Qt and has no virtual function: its
//  constructors and copy constructor call functions Qt's library
//  does not offer, so no ritual is written. Kept as it is when the
//  generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuickNativeStyle/QtQuickNativeStyle>
#include <QtCore/qstring.h>

//  QStyleOptionProgressBar &QQC2::QStyleOptionProgressBar::operator=(const
//      QStyleOptionProgressBar &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionProgressBar *ritual_ZN4QQC223QStyleOptionProgressBaraSERKS0_(
    QQC2::QStyleOptionProgressBar *self,
    const QQC2::QStyleOptionProgressBar *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member int QQC2::QStyleOptionProgressBar::minimum
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC223QStyleOptionProgressBar7minimum(
    QQC2::QStyleOptionProgressBar *self) {
  return self->minimum;
}

//  writes the data member int QQC2::QStyleOptionProgressBar::minimum
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar7minimum(
    QQC2::QStyleOptionProgressBar *self,
    int value) {
  self->minimum = value;
}

//  reads the data member int QQC2::QStyleOptionProgressBar::maximum
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC223QStyleOptionProgressBar7maximum(
    QQC2::QStyleOptionProgressBar *self) {
  return self->maximum;
}

//  writes the data member int QQC2::QStyleOptionProgressBar::maximum
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar7maximum(
    QQC2::QStyleOptionProgressBar *self,
    int value) {
  self->maximum = value;
}

//  reads the data member int QQC2::QStyleOptionProgressBar::progress
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC223QStyleOptionProgressBar8progress(
    QQC2::QStyleOptionProgressBar *self) {
  return self->progress;
}

//  writes the data member int QQC2::QStyleOptionProgressBar::progress
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar8progress(
    QQC2::QStyleOptionProgressBar *self,
    int value) {
  self->progress = value;
}

//  reads the data member QString QQC2::QStyleOptionProgressBar::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC223QStyleOptionProgressBar4text(
    QQC2::QStyleOptionProgressBar *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionProgressBar::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar4text(
    QQC2::QStyleOptionProgressBar *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member Qt::Alignment
//      QQC2::QStyleOptionProgressBar::textAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC223QStyleOptionProgressBar13textAlignment(
    QQC2::QStyleOptionProgressBar *self) {
  return static_cast<int>(self->textAlignment.toInt());
}

//  writes the data member Qt::Alignment
//      QQC2::QStyleOptionProgressBar::textAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar13textAlignment(
    QQC2::QStyleOptionProgressBar *self,
    int value) {
  self->textAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member bool QQC2::QStyleOptionProgressBar::textVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC223QStyleOptionProgressBar11textVisible(
    QQC2::QStyleOptionProgressBar *self) {
  return self->textVisible;
}

//  writes the data member bool QQC2::QStyleOptionProgressBar::textVisible
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar11textVisible(
    QQC2::QStyleOptionProgressBar *self,
    bool value) {
  self->textVisible = value;
}

//  reads the data member bool
//      QQC2::QStyleOptionProgressBar::invertedAppearance
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC223QStyleOptionProgressBar18invertedAppearance(
    QQC2::QStyleOptionProgressBar *self) {
  return self->invertedAppearance;
}

//  writes the data member bool
//      QQC2::QStyleOptionProgressBar::invertedAppearance
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar18invertedAppearance(
    QQC2::QStyleOptionProgressBar *self,
    bool value) {
  self->invertedAppearance = value;
}

//  reads the data member bool QQC2::QStyleOptionProgressBar::bottomToTop
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC223QStyleOptionProgressBar11bottomToTop(
    QQC2::QStyleOptionProgressBar *self) {
  return self->bottomToTop;
}

//  writes the data member bool QQC2::QStyleOptionProgressBar::bottomToTop
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar11bottomToTop(
    QQC2::QStyleOptionProgressBar *self,
    bool value) {
  self->bottomToTop = value;
}
