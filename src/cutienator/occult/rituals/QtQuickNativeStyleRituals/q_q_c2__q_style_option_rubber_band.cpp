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

//  QStyleOptionRubberBand &QQC2::QStyleOptionRubberBand::operator=(const
//      QStyleOptionRubberBand &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionRubberBand *ritual_ZN4QQC222QStyleOptionRubberBandaSERKS0_(
    QQC2::QStyleOptionRubberBand *self,
    const QQC2::QStyleOptionRubberBand *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member bool QQC2::QStyleOptionRubberBand::opaque
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC222QStyleOptionRubberBand6opaque(
    QQC2::QStyleOptionRubberBand *self) {
  return self->opaque;
}

//  writes the data member bool QQC2::QStyleOptionRubberBand::opaque
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionRubberBand6opaque(
    QQC2::QStyleOptionRubberBand *self,
    bool value) {
  self->opaque = value;
}

//  reads the data member Shape QQC2::QStyleOptionRubberBand::shape
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionRubberBand::Shape ritual_get_4QQC222QStyleOptionRubberBand5shape(
    QQC2::QStyleOptionRubberBand *self) {
  return self->shape;
}

//  writes the data member Shape QQC2::QStyleOptionRubberBand::shape
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionRubberBand5shape(
    QQC2::QStyleOptionRubberBand *self,
    QQC2::QStyleOptionRubberBand::Shape value) {
  self->shape = value;
}
