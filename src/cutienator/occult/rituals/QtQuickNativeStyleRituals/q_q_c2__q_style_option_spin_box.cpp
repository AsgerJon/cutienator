//  Edited by hand on 2026-11-25: the compiler found no file
//  'QtQuickNativeStyle/QtQuickNativeStyle' in Qt's Linux kit, as Qt
//  builds QtQuickNativeStyle for macOS and Windows only, so the file
//  stands under that condition and includes the header directly.
//  The class is not exported by Qt and has no virtual function: its
//  constructors and copy constructor call functions Qt's library
//  does not offer, so no ritual is written. Kept as it is when the
//  generator runs again.
//  Edited again on 2026-11-29: the rituals added at the end (phase 2)
//  stand under the same condition, with the code of Qt's they need,
//  which Qt's library offers under no name, taken from Qt's source.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/QtQuickNativeStyle>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmath.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 263, as _ZN4QQC219QStyleOptionComplexC2Eii
namespace QQC2 {
inline QStyleOptionComplex::QStyleOptionComplex(int versionIn, int typeIn)
    : QStyleOption(versionIn, typeIn), subControls(QStyle::SC_All), activeSubControls(QStyle::SC_None)
{
}
}  // namespace QQC2

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 27, as _ZN4QQC212QStyleOptionD2Ev
namespace QQC2 {
inline QStyleOption::~QStyleOption()
{
}
}  // namespace QQC2

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 47, as _ZN4QQC212QStyleOptionaSERKS0_
namespace QQC2 {
inline QStyleOption &QStyleOption::operator=(const QStyleOption &other)
{
    control = other.control;
    window = other.window;
    state = other.state;
    direction = other.direction;
    rect = other.rect;
    fontMetrics = other.fontMetrics;
    palette = other.palette;
    styleObject = other.styleObject;
    return *this;
}
}  // namespace QQC2

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 16, as _ZN4QQC212QStyleOptionC2Eii
namespace QQC2 {
inline QStyleOption::QStyleOption(int version, int type)
    : version(version), type(type), state(QStyle::State_None),
      direction(QGuiApplication::layoutDirection()), fontMetrics(QFont()),
      styleObject(nullptr), control(nullptr), window(nullptr)
{
}
}  // namespace QQC2

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 298, as _ZN4QQC219QStyleOptionSpinBoxC1Ev
namespace QQC2 {
inline QStyleOptionSpinBox::QStyleOptionSpinBox()
    : QStyleOptionComplex(Version, SO_SpinBox), buttonSymbols(UpDownArrows),
      stepEnabled(StepNone), frame(false)
{
}
}  // namespace QQC2

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 307, as _ZN4QQC219QStyleOptionSpinBoxC1Ei
namespace QQC2 {
inline QStyleOptionSpinBox::QStyleOptionSpinBox(int versionIn)
    : QStyleOptionComplex(versionIn, SO_SpinBox), buttonSymbols(UpDownArrows),
      stepEnabled(StepNone), frame(false)
{
}
}  // namespace QQC2

//  -----------------------------------------------------------------------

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

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
