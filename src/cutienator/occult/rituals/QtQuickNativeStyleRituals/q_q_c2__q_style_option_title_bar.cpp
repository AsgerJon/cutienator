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
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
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
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionComplex::QStyleOptionComplex(int versionIn, int typeIn)
    : QStyleOption(versionIn, typeIn), subControls(QStyle::SC_All), activeSubControls(QStyle::SC_None)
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 417, as _ZN4QQC220QStyleOptionTitleBarC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionTitleBar::QStyleOptionTitleBar()
    : QStyleOptionComplex(Version, SO_TitleBar), titleBarState(0)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 422, as _ZN4QQC220QStyleOptionTitleBarC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionTitleBar::QStyleOptionTitleBar(int versionIn)
    : QStyleOptionComplex(versionIn, SO_TitleBar), titleBarState(0)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionTitleBar &QQC2::QStyleOptionTitleBar::operator=(const
//      QStyleOptionTitleBar &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTitleBar *ritual_ZN4QQC220QStyleOptionTitleBaraSERKS0_(
    QQC2::QStyleOptionTitleBar *self,
    const QQC2::QStyleOptionTitleBar *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QString QQC2::QStyleOptionTitleBar::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC220QStyleOptionTitleBar4text(
    QQC2::QStyleOptionTitleBar *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionTitleBar::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionTitleBar4text(
    QQC2::QStyleOptionTitleBar *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QIcon QQC2::QStyleOptionTitleBar::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC220QStyleOptionTitleBar4icon(
    QQC2::QStyleOptionTitleBar *self) {
  return &self->icon;
}

//  writes the data member QIcon QQC2::QStyleOptionTitleBar::icon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionTitleBar4icon(
    QQC2::QStyleOptionTitleBar *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member int QQC2::QStyleOptionTitleBar::titleBarState
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionTitleBar13titleBarState(
    QQC2::QStyleOptionTitleBar *self) {
  return self->titleBarState;
}

//  writes the data member int QQC2::QStyleOptionTitleBar::titleBarState
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionTitleBar13titleBarState(
    QQC2::QStyleOptionTitleBar *self,
    int value) {
  self->titleBarState = value;
}

//  reads the data member Qt::WindowFlags
//      QQC2::QStyleOptionTitleBar::titleBarFlags
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionTitleBar13titleBarFlags(
    QQC2::QStyleOptionTitleBar *self) {
  return static_cast<int>(self->titleBarFlags.toInt());
}

//  writes the data member Qt::WindowFlags
//      QQC2::QStyleOptionTitleBar::titleBarFlags
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionTitleBar13titleBarFlags(
    QQC2::QStyleOptionTitleBar *self,
    int value) {
  self->titleBarFlags = QFlags<Qt::WindowType>::fromInt(value);
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionTitleBar::QStyleOptionTitleBar()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTitleBar *ritual_ZN4QQC220QStyleOptionTitleBarC1Ev() {
  return new QQC2::QStyleOptionTitleBar();
}

//  QQC2::QStyleOptionTitleBar::QStyleOptionTitleBar(const
//      QStyleOptionTitleBar &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTitleBar *ritual_ZN4QQC220QStyleOptionTitleBarC1ERKS0_(
    const QQC2::QStyleOptionTitleBar *other) {
  return new QQC2::QStyleOptionTitleBar(*other);
}

//  QQC2::QStyleOptionTitleBar::QStyleOptionTitleBar(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTitleBar *ritual_ZN4QQC220QStyleOptionTitleBarC1Ei(
    int version) {
  return new QQC2::QStyleOptionTitleBar(version);
}

//  QQC2::QStyleOptionTitleBar::~QStyleOptionTitleBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC220QStyleOptionTitleBarD1Ev(
    QQC2::QStyleOptionTitleBar *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
