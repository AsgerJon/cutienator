//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
//  Qt 6.12.0. Edited by hand on 2026-11-25:
//  the whole file stands under macOS and Windows, the systems Qt
//  builds QuickNativeStyle for, and the header is included by its
//  own path, with no module header of QtQuickNativeStyle before it.
//  Qt does not export the class and declares no inline function of
//  it, so no ritual is left.
//  Kept as it is when the generator runs again.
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
#include <QtGui/qregion.h>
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 546, as _ZN4QQC216QStyleHintReturnC2Eii
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleHintReturn::QStyleHintReturn(int versionIn, int type)
    : version(versionIn), type(type)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 555, as _ZN4QQC216QStyleHintReturnD2Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleHintReturn::~QStyleHintReturn()
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 564, as _ZN4QQC220QStyleHintReturnMaskC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleHintReturnMask::QStyleHintReturnMask() : QStyleHintReturn(Version, Type)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 568, as _ZN4QQC220QStyleHintReturnMaskD1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleHintReturnMask::~QStyleHintReturnMask()
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QQC2::QStyleHintReturnMask::QStyleHintReturnMask(const
//      QQC2::QStyleHintReturnMask &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleHintReturnMask *ritual_ZN4QQC220QStyleHintReturnMaskC1ERKS0_(
    const QQC2::QStyleHintReturnMask *other) {
  return new QQC2::QStyleHintReturnMask(*other);
}

//  reads the data member QRegion QQC2::QStyleHintReturnMask::region
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_4QQC220QStyleHintReturnMask6region(
    QQC2::QStyleHintReturnMask *self) {
  return &self->region;
}

//  writes the data member QRegion QQC2::QStyleHintReturnMask::region
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleHintReturnMask6region(
    QQC2::QStyleHintReturnMask *self,
    const QRegion *value) {
  self->region = *value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleHintReturnMask::QStyleHintReturnMask()
extern "C" Q_DECL_EXPORT
QQC2::QStyleHintReturnMask *ritual_ZN4QQC220QStyleHintReturnMaskC1Ev() {
  return new QQC2::QStyleHintReturnMask();
}

//  QQC2::QStyleHintReturnMask::~QStyleHintReturnMask()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC220QStyleHintReturnMaskD1Ev(
    QQC2::QStyleHintReturnMask *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
