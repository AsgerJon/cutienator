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

//  QStyleOptionSizeGrip &QQC2::QStyleOptionSizeGrip::operator=(const
//      QStyleOptionSizeGrip &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionSizeGrip *ritual_ZN4QQC220QStyleOptionSizeGripaSERKS0_(
    QQC2::QStyleOptionSizeGrip *self,
    const QQC2::QStyleOptionSizeGrip *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member Qt::Corner QQC2::QStyleOptionSizeGrip::corner
extern "C" Q_DECL_EXPORT
Qt::Corner ritual_get_4QQC220QStyleOptionSizeGrip6corner(
    QQC2::QStyleOptionSizeGrip *self) {
  return self->corner;
}

//  writes the data member Qt::Corner QQC2::QStyleOptionSizeGrip::corner
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionSizeGrip6corner(
    QQC2::QStyleOptionSizeGrip *self,
    Qt::Corner value) {
  self->corner = value;
}
