//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
//  Qt 6.12.0. Edited by hand on 2026-11-25:
//  the whole file stands under macOS and Windows, the systems Qt
//  builds QuickNativeStyle for, and the header is included by its
//  own path, with no module header of QtQuickNativeStyle before it.
//  Qt does not export the class and declares no inline function of
//  it, so no ritual is left.
//  Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuickNativeStyle/QtQuickNativeStyle>

//  QQC2::QStyleHintReturn::QStyleHintReturn(const QQC2::QStyleHintReturn
//      &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleHintReturn *ritual_ZN4QQC216QStyleHintReturnC1ERKS0_(
    const QQC2::QStyleHintReturn *other) {
  return new QQC2::QStyleHintReturn(*other);
}

//  reads the data member int QQC2::QStyleHintReturn::version
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC216QStyleHintReturn7version(
    QQC2::QStyleHintReturn *self) {
  return self->version;
}

//  writes the data member int QQC2::QStyleHintReturn::version
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC216QStyleHintReturn7version(
    QQC2::QStyleHintReturn *self,
    int value) {
  self->version = value;
}

//  reads the data member int QQC2::QStyleHintReturn::type
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC216QStyleHintReturn4type(QQC2::QStyleHintReturn *self) {
  return self->type;
}

//  writes the data member int QQC2::QStyleHintReturn::type
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC216QStyleHintReturn4type(
    QQC2::QStyleHintReturn *self,
    int value) {
  self->type = value;
}
