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
#include <QtGui/qcolor.h>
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 65, as _ZN4QQC221QStyleOptionFocusRectC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionFocusRect::QStyleOptionFocusRect()
    : QStyleOption(Version, SO_FocusRect)
{
    state |= QStyle::State_KeyboardFocusChange; // assume we had one, will be corrected in initFrom()
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 74, as _ZN4QQC221QStyleOptionFocusRectC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionFocusRect::QStyleOptionFocusRect(int versionIn)
    : QStyleOption(versionIn, SO_FocusRect)
{
    state |= QStyle::State_KeyboardFocusChange;  // assume we had one, will be corrected in initFrom()
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionFocusRect &QQC2::QStyleOptionFocusRect::operator=(const
//      QStyleOptionFocusRect &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionFocusRect *ritual_ZN4QQC221QStyleOptionFocusRectaSERKS0_(
    QQC2::QStyleOptionFocusRect *self,
    const QQC2::QStyleOptionFocusRect *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QColor QQC2::QStyleOptionFocusRect::backgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC221QStyleOptionFocusRect15backgroundColor(
    QQC2::QStyleOptionFocusRect *self) {
  return &self->backgroundColor;
}

//  writes the data member QColor
//      QQC2::QStyleOptionFocusRect::backgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC221QStyleOptionFocusRect15backgroundColor(
    QQC2::QStyleOptionFocusRect *self,
    const QColor *value) {
  self->backgroundColor = *value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionFocusRect::QStyleOptionFocusRect()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionFocusRect *ritual_ZN4QQC221QStyleOptionFocusRectC1Ev() {
  return new QQC2::QStyleOptionFocusRect();
}

//  QQC2::QStyleOptionFocusRect::QStyleOptionFocusRect(const
//      QStyleOptionFocusRect &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionFocusRect *ritual_ZN4QQC221QStyleOptionFocusRectC1ERKS0_(
    const QQC2::QStyleOptionFocusRect *other) {
  return new QQC2::QStyleOptionFocusRect(*other);
}

//  QQC2::QStyleOptionFocusRect::QStyleOptionFocusRect(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionFocusRect *ritual_ZN4QQC221QStyleOptionFocusRectC1Ei(
    int version) {
  return new QQC2::QStyleOptionFocusRect(version);
}

//  QQC2::QStyleOptionFocusRect::~QStyleOptionFocusRect()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC221QStyleOptionFocusRectD1Ev(
    QQC2::QStyleOptionFocusRect *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
