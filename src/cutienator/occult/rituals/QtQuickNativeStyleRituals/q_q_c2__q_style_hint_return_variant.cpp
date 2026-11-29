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
#include <QtCore/qvariant.h>

//  QQC2::QStyleHintReturnVariant::QStyleHintReturnVariant(const
//      QQC2::QStyleHintReturnVariant &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleHintReturnVariant *ritual_ZN4QQC223QStyleHintReturnVariantC1ERKS0_(
    const QQC2::QStyleHintReturnVariant *other) {
  return new QQC2::QStyleHintReturnVariant(*other);
}

//  reads the data member QVariant QQC2::QStyleHintReturnVariant::variant
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_4QQC223QStyleHintReturnVariant7variant(
    QQC2::QStyleHintReturnVariant *self) {
  return &self->variant;
}

//  writes the data member QVariant QQC2::QStyleHintReturnVariant::variant
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleHintReturnVariant7variant(
    QQC2::QStyleHintReturnVariant *self,
    const QVariant *value) {
  self->variant = *value;
}
