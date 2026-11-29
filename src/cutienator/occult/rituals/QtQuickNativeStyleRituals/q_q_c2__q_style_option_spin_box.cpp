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

//  QStyleOptionSpinBox &QQC2::QStyleOptionSpinBox::operator=(const
//      QStyleOptionSpinBox &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionSpinBox *ritual_ZN4QQC219QStyleOptionSpinBoxaSERKS0_(
    QQC2::QStyleOptionSpinBox *self,
    const QQC2::QStyleOptionSpinBox *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member ButtonSymbols
//      QQC2::QStyleOptionSpinBox::buttonSymbols
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionSpinBox::ButtonSymbols ritual_get_4QQC219QStyleOptionSpinBox13buttonSymbols(
    QQC2::QStyleOptionSpinBox *self) {
  return self->buttonSymbols;
}

//  writes the data member ButtonSymbols
//      QQC2::QStyleOptionSpinBox::buttonSymbols
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionSpinBox13buttonSymbols(
    QQC2::QStyleOptionSpinBox *self,
    QQC2::QStyleOptionSpinBox::ButtonSymbols value) {
  self->buttonSymbols = value;
}

//  reads the data member StepEnabledFlag
//      QQC2::QStyleOptionSpinBox::stepEnabled
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionSpinBox::StepEnabledFlag ritual_get_4QQC219QStyleOptionSpinBox11stepEnabled(
    QQC2::QStyleOptionSpinBox *self) {
  return self->stepEnabled;
}

//  writes the data member StepEnabledFlag
//      QQC2::QStyleOptionSpinBox::stepEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionSpinBox11stepEnabled(
    QQC2::QStyleOptionSpinBox *self,
    QQC2::QStyleOptionSpinBox::StepEnabledFlag value) {
  self->stepEnabled = value;
}

//  reads the data member bool QQC2::QStyleOptionSpinBox::frame
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC219QStyleOptionSpinBox5frame(
    QQC2::QStyleOptionSpinBox *self) {
  return self->frame;
}

//  writes the data member bool QQC2::QStyleOptionSpinBox::frame
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionSpinBox5frame(
    QQC2::QStyleOptionSpinBox *self,
    bool value) {
  self->frame = value;
}
