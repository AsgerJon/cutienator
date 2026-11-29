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

//  QQC2::QStyleOptionTabV4::QStyleOptionTabV4(const QQC2::QStyleOptionTabV4
//      &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTabV4 *ritual_ZN4QQC217QStyleOptionTabV4C1ERKS0_(
    const QQC2::QStyleOptionTabV4 *other) {
  return new QQC2::QStyleOptionTabV4(*other);
}

//  reads the data member int QQC2::QStyleOptionTabV4::tabIndex
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC217QStyleOptionTabV48tabIndex(
    QQC2::QStyleOptionTabV4 *self) {
  return self->tabIndex;
}

//  writes the data member int QQC2::QStyleOptionTabV4::tabIndex
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC217QStyleOptionTabV48tabIndex(
    QQC2::QStyleOptionTabV4 *self,
    int value) {
  self->tabIndex = value;
}
