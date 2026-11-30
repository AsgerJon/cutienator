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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 386, as _ZN4QQC219QStyleOptionToolBoxC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionToolBox::QStyleOptionToolBox()
    : QStyleOption(Version, SO_ToolBox), position(Beginning), selectedPosition(NotAdjacent)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 391, as _ZN4QQC219QStyleOptionToolBoxC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionToolBox::QStyleOptionToolBox(int versionIn)
    : QStyleOption(versionIn, SO_ToolBox), position(Beginning), selectedPosition(NotAdjacent)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionToolBox &QQC2::QStyleOptionToolBox::operator=(const
//      QStyleOptionToolBox &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBox *ritual_ZN4QQC219QStyleOptionToolBoxaSERKS0_(
    QQC2::QStyleOptionToolBox *self,
    const QQC2::QStyleOptionToolBox *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QString QQC2::QStyleOptionToolBox::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC219QStyleOptionToolBox4text(
    QQC2::QStyleOptionToolBox *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionToolBox::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBox4text(
    QQC2::QStyleOptionToolBox *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QIcon QQC2::QStyleOptionToolBox::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC219QStyleOptionToolBox4icon(
    QQC2::QStyleOptionToolBox *self) {
  return &self->icon;
}

//  writes the data member QIcon QQC2::QStyleOptionToolBox::icon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBox4icon(
    QQC2::QStyleOptionToolBox *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member TabPosition QQC2::QStyleOptionToolBox::position
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBox::TabPosition ritual_get_4QQC219QStyleOptionToolBox8position(
    QQC2::QStyleOptionToolBox *self) {
  return self->position;
}

//  writes the data member TabPosition QQC2::QStyleOptionToolBox::position
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBox8position(
    QQC2::QStyleOptionToolBox *self,
    QQC2::QStyleOptionToolBox::TabPosition value) {
  self->position = value;
}

//  reads the data member SelectedPosition
//      QQC2::QStyleOptionToolBox::selectedPosition
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBox::SelectedPosition ritual_get_4QQC219QStyleOptionToolBox16selectedPosition(
    QQC2::QStyleOptionToolBox *self) {
  return self->selectedPosition;
}

//  writes the data member SelectedPosition
//      QQC2::QStyleOptionToolBox::selectedPosition
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBox16selectedPosition(
    QQC2::QStyleOptionToolBox *self,
    QQC2::QStyleOptionToolBox::SelectedPosition value) {
  self->selectedPosition = value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionToolBox::QStyleOptionToolBox()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBox *ritual_ZN4QQC219QStyleOptionToolBoxC1Ev() {
  return new QQC2::QStyleOptionToolBox();
}

//  QQC2::QStyleOptionToolBox::QStyleOptionToolBox(const QStyleOptionToolBox
//      &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBox *ritual_ZN4QQC219QStyleOptionToolBoxC1ERKS0_(
    const QQC2::QStyleOptionToolBox *other) {
  return new QQC2::QStyleOptionToolBox(*other);
}

//  QQC2::QStyleOptionToolBox::QStyleOptionToolBox(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBox *ritual_ZN4QQC219QStyleOptionToolBoxC1Ei(
    int version) {
  return new QQC2::QStyleOptionToolBox(version);
}

//  QQC2::QStyleOptionToolBox::~QStyleOptionToolBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC219QStyleOptionToolBoxD1Ev(
    QQC2::QStyleOptionToolBox *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
