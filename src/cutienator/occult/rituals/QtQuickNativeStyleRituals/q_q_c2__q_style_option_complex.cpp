//  Written by dev_tooling.RitualGenerator from the records of QtQuickNativeS
//  tyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file now stands under
//  the condition Qt builds this module under (macOS and Windows
//  only, as quickcontrols/CMakeLists.txt says), as the module
//  and its global header are not there on Linux. Kept as it is
//  when the generator runs again.
//  Edited again on 2026-11-29: the rituals added at the end (phase 2)
//  stand under the same condition, with the code of Qt's they need,
//  which Qt's library offers under no name, taken from Qt's source.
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

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 16, as _ZN4QQC212QStyleOptionC2Eii
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption::QStyleOption(int version, int type)
    : version(version), type(type), state(QStyle::State_None),
      direction(QGuiApplication::layoutDirection()), fontMetrics(QFont()),
      styleObject(nullptr), control(nullptr), window(nullptr)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 27, as _ZN4QQC212QStyleOptionD2Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption::~QStyleOption()
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 47, as _ZN4QQC212QStyleOptionaSERKS0_
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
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
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 263, as _ZN4QQC219QStyleOptionComplexC1Eii
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionComplex::QStyleOptionComplex(int versionIn, int typeIn)
    : QStyleOption(versionIn, typeIn), subControls(QStyle::SC_All), activeSubControls(QStyle::SC_None)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionComplex &QQC2::QStyleOptionComplex::operator=(const
//      QStyleOptionComplex &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionComplex *ritual_ZN4QQC219QStyleOptionComplexaSERKS0_(
    QQC2::QStyleOptionComplex *self,
    const QQC2::QStyleOptionComplex *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QStyle::SubControls
//      QQC2::QStyleOptionComplex::subControls
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC219QStyleOptionComplex11subControls(
    QQC2::QStyleOptionComplex *self) {
  return static_cast<int>(self->subControls.toInt());
}

//  writes the data member QStyle::SubControls
//      QQC2::QStyleOptionComplex::subControls
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionComplex11subControls(
    QQC2::QStyleOptionComplex *self,
    int value) {
  self->subControls = QFlags<QQC2::QStyle::SubControl>::fromInt(value);
}

//  reads the data member QStyle::SubControls
//      QQC2::QStyleOptionComplex::activeSubControls
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC219QStyleOptionComplex17activeSubControls(
    QQC2::QStyleOptionComplex *self) {
  return static_cast<int>(self->activeSubControls.toInt());
}

//  writes the data member QStyle::SubControls
//      QQC2::QStyleOptionComplex::activeSubControls
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionComplex17activeSubControls(
    QQC2::QStyleOptionComplex *self,
    int value) {
  self->activeSubControls = QFlags<QQC2::QStyle::SubControl>::fromInt(value);
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionComplex::QStyleOptionComplex(int version, int type)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionComplex *ritual_ZN4QQC219QStyleOptionComplexC1Eii(
    int version,
    int type) {
  return new QQC2::QStyleOptionComplex(version, type);
}

//  QQC2::QStyleOptionComplex::QStyleOptionComplex(const QStyleOptionComplex
//      &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionComplex *ritual_ZN4QQC219QStyleOptionComplexC1ERKS0_(
    const QQC2::QStyleOptionComplex *other) {
  return new QQC2::QStyleOptionComplex(*other);
}

//  QQC2::QStyleOptionComplex::~QStyleOptionComplex()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC219QStyleOptionComplexD1Ev(
    QQC2::QStyleOptionComplex *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
