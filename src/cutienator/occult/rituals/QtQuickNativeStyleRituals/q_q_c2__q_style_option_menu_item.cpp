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
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtGui/qfont.h>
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 242, as _ZN4QQC220QStyleOptionMenuItemC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionMenuItem::QStyleOptionMenuItem()
    : QStyleOption(QStyleOptionMenuItem::Version, SO_MenuItem), menuItemType(Normal),
      checkType(NotCheckable), checked(false), menuHasCheckableItems(true), maxIconWidth(0), tabWidth(0)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 251, as _ZN4QQC220QStyleOptionMenuItemC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionMenuItem::QStyleOptionMenuItem(int versionIn)
    : QStyleOption(versionIn, SO_MenuItem), menuItemType(Normal),
      checkType(NotCheckable), checked(false), menuHasCheckableItems(true), maxIconWidth(0), tabWidth(0)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionMenuItem &QQC2::QStyleOptionMenuItem::operator=(const
//      QStyleOptionMenuItem &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionMenuItem *ritual_ZN4QQC220QStyleOptionMenuItemaSERKS0_(
    QQC2::QStyleOptionMenuItem *self,
    const QQC2::QStyleOptionMenuItem *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member MenuItemType
//      QQC2::QStyleOptionMenuItem::menuItemType
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionMenuItem::MenuItemType ritual_get_4QQC220QStyleOptionMenuItem12menuItemType(
    QQC2::QStyleOptionMenuItem *self) {
  return self->menuItemType;
}

//  writes the data member MenuItemType
//      QQC2::QStyleOptionMenuItem::menuItemType
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem12menuItemType(
    QQC2::QStyleOptionMenuItem *self,
    QQC2::QStyleOptionMenuItem::MenuItemType value) {
  self->menuItemType = value;
}

//  reads the data member CheckType QQC2::QStyleOptionMenuItem::checkType
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionMenuItem::CheckType ritual_get_4QQC220QStyleOptionMenuItem9checkType(
    QQC2::QStyleOptionMenuItem *self) {
  return self->checkType;
}

//  writes the data member CheckType QQC2::QStyleOptionMenuItem::checkType
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem9checkType(
    QQC2::QStyleOptionMenuItem *self,
    QQC2::QStyleOptionMenuItem::CheckType value) {
  self->checkType = value;
}

//  reads the data member bool QQC2::QStyleOptionMenuItem::checked
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC220QStyleOptionMenuItem7checked(
    QQC2::QStyleOptionMenuItem *self) {
  return self->checked;
}

//  writes the data member bool QQC2::QStyleOptionMenuItem::checked
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem7checked(
    QQC2::QStyleOptionMenuItem *self,
    bool value) {
  self->checked = value;
}

//  reads the data member bool
//      QQC2::QStyleOptionMenuItem::menuHasCheckableItems
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC220QStyleOptionMenuItem21menuHasCheckableItems(
    QQC2::QStyleOptionMenuItem *self) {
  return self->menuHasCheckableItems;
}

//  writes the data member bool
//      QQC2::QStyleOptionMenuItem::menuHasCheckableItems
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem21menuHasCheckableItems(
    QQC2::QStyleOptionMenuItem *self,
    bool value) {
  self->menuHasCheckableItems = value;
}

//  reads the data member QRect QQC2::QStyleOptionMenuItem::menuRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC220QStyleOptionMenuItem8menuRect(
    QQC2::QStyleOptionMenuItem *self) {
  return &self->menuRect;
}

//  writes the data member QRect QQC2::QStyleOptionMenuItem::menuRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem8menuRect(
    QQC2::QStyleOptionMenuItem *self,
    const QRect *value) {
  self->menuRect = *value;
}

//  reads the data member QString QQC2::QStyleOptionMenuItem::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC220QStyleOptionMenuItem4text(
    QQC2::QStyleOptionMenuItem *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionMenuItem::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem4text(
    QQC2::QStyleOptionMenuItem *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QIcon QQC2::QStyleOptionMenuItem::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC220QStyleOptionMenuItem4icon(
    QQC2::QStyleOptionMenuItem *self) {
  return &self->icon;
}

//  writes the data member QIcon QQC2::QStyleOptionMenuItem::icon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem4icon(
    QQC2::QStyleOptionMenuItem *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member int QQC2::QStyleOptionMenuItem::maxIconWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionMenuItem12maxIconWidth(
    QQC2::QStyleOptionMenuItem *self) {
  return self->maxIconWidth;
}

//  writes the data member int QQC2::QStyleOptionMenuItem::maxIconWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem12maxIconWidth(
    QQC2::QStyleOptionMenuItem *self,
    int value) {
  self->maxIconWidth = value;
}

//  reads the data member int QQC2::QStyleOptionMenuItem::tabWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QStyleOptionMenuItem8tabWidth(
    QQC2::QStyleOptionMenuItem *self) {
  return self->tabWidth;
}

//  writes the data member int QQC2::QStyleOptionMenuItem::tabWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem8tabWidth(
    QQC2::QStyleOptionMenuItem *self,
    int value) {
  self->tabWidth = value;
}

//  reads the data member QFont QQC2::QStyleOptionMenuItem::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_4QQC220QStyleOptionMenuItem4font(
    QQC2::QStyleOptionMenuItem *self) {
  return &self->font;
}

//  writes the data member QFont QQC2::QStyleOptionMenuItem::font
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionMenuItem4font(
    QQC2::QStyleOptionMenuItem *self,
    const QFont *value) {
  self->font = *value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionMenuItem::QStyleOptionMenuItem()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionMenuItem *ritual_ZN4QQC220QStyleOptionMenuItemC1Ev() {
  return new QQC2::QStyleOptionMenuItem();
}

//  QQC2::QStyleOptionMenuItem::QStyleOptionMenuItem(const
//      QStyleOptionMenuItem &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionMenuItem *ritual_ZN4QQC220QStyleOptionMenuItemC1ERKS0_(
    const QQC2::QStyleOptionMenuItem *other) {
  return new QQC2::QStyleOptionMenuItem(*other);
}

//  QQC2::QStyleOptionMenuItem::QStyleOptionMenuItem(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionMenuItem *ritual_ZN4QQC220QStyleOptionMenuItemC1Ei(
    int version) {
  return new QQC2::QStyleOptionMenuItem(version);
}

//  QQC2::QStyleOptionMenuItem::~QStyleOptionMenuItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC220QStyleOptionMenuItemD1Ev(
    QQC2::QStyleOptionMenuItem *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
