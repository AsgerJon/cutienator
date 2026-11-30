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
#include <QtCore/qsize.h>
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 189, as _ZN4QQC215QStyleOptionTabC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionTab::QStyleOptionTab()
    : QStyleOption(QStyleOptionTab::Version, SO_Tab),
      row(0),
      position(Beginning),
      selectedPosition(NotAdjacent), cornerWidgets(QStyleOptionTab::NoCornerWidgets),
      documentMode(false),
      features(QStyleOptionTab::None)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 199, as _ZN4QQC215QStyleOptionTabC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionTab::QStyleOptionTab(int versionIn)
    : QStyleOption(versionIn, SO_Tab),
      row(0),
      position(Beginning),
      selectedPosition(NotAdjacent), cornerWidgets(QStyleOptionTab::NoCornerWidgets),
      documentMode(false),
      features(QStyleOptionTab::None)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionTab &QQC2::QStyleOptionTab::operator=(const QStyleOptionTab
//      &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTab *ritual_ZN4QQC215QStyleOptionTabaSERKS0_(
    QQC2::QStyleOptionTab *self,
    const QQC2::QStyleOptionTab *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QString QQC2::QStyleOptionTab::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC215QStyleOptionTab4text(
    QQC2::QStyleOptionTab *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionTab::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC215QStyleOptionTab4text(
    QQC2::QStyleOptionTab *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QIcon QQC2::QStyleOptionTab::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC215QStyleOptionTab4icon(QQC2::QStyleOptionTab *self) {
  return &self->icon;
}

//  writes the data member QIcon QQC2::QStyleOptionTab::icon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC215QStyleOptionTab4icon(
    QQC2::QStyleOptionTab *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member int QQC2::QStyleOptionTab::row
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC215QStyleOptionTab3row(QQC2::QStyleOptionTab *self) {
  return self->row;
}

//  writes the data member int QQC2::QStyleOptionTab::row
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC215QStyleOptionTab3row(
    QQC2::QStyleOptionTab *self,
    int value) {
  self->row = value;
}

//  reads the data member TabPosition QQC2::QStyleOptionTab::position
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTab::TabPosition ritual_get_4QQC215QStyleOptionTab8position(
    QQC2::QStyleOptionTab *self) {
  return self->position;
}

//  writes the data member TabPosition QQC2::QStyleOptionTab::position
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC215QStyleOptionTab8position(
    QQC2::QStyleOptionTab *self,
    QQC2::QStyleOptionTab::TabPosition value) {
  self->position = value;
}

//  reads the data member Shape QQC2::QStyleOptionTab::shape
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTab::Shape ritual_get_4QQC215QStyleOptionTab5shape(
    QQC2::QStyleOptionTab *self) {
  return self->shape;
}

//  writes the data member Shape QQC2::QStyleOptionTab::shape
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC215QStyleOptionTab5shape(
    QQC2::QStyleOptionTab *self,
    QQC2::QStyleOptionTab::Shape value) {
  self->shape = value;
}

//  reads the data member SelectedPosition
//      QQC2::QStyleOptionTab::selectedPosition
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTab::SelectedPosition ritual_get_4QQC215QStyleOptionTab16selectedPosition(
    QQC2::QStyleOptionTab *self) {
  return self->selectedPosition;
}

//  writes the data member SelectedPosition
//      QQC2::QStyleOptionTab::selectedPosition
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC215QStyleOptionTab16selectedPosition(
    QQC2::QStyleOptionTab *self,
    QQC2::QStyleOptionTab::SelectedPosition value) {
  self->selectedPosition = value;
}

//  reads the data member CornerWidgets QQC2::QStyleOptionTab::cornerWidgets
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC215QStyleOptionTab13cornerWidgets(
    QQC2::QStyleOptionTab *self) {
  return static_cast<int>(self->cornerWidgets.toInt());
}

//  writes the data member CornerWidgets QQC2::QStyleOptionTab::cornerWidgets
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC215QStyleOptionTab13cornerWidgets(
    QQC2::QStyleOptionTab *self,
    int value) {
  self->cornerWidgets = QFlags<QQC2::QStyleOptionTab::CornerWidget>::fromInt(value);
}

//  reads the data member QSize QQC2::QStyleOptionTab::iconSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC215QStyleOptionTab8iconSize(
    QQC2::QStyleOptionTab *self) {
  return &self->iconSize;
}

//  writes the data member QSize QQC2::QStyleOptionTab::iconSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC215QStyleOptionTab8iconSize(
    QQC2::QStyleOptionTab *self,
    const QSize *value) {
  self->iconSize = *value;
}

//  reads the data member bool QQC2::QStyleOptionTab::documentMode
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC215QStyleOptionTab12documentMode(
    QQC2::QStyleOptionTab *self) {
  return self->documentMode;
}

//  writes the data member bool QQC2::QStyleOptionTab::documentMode
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC215QStyleOptionTab12documentMode(
    QQC2::QStyleOptionTab *self,
    bool value) {
  self->documentMode = value;
}

//  reads the data member QSize QQC2::QStyleOptionTab::leftButtonSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC215QStyleOptionTab14leftButtonSize(
    QQC2::QStyleOptionTab *self) {
  return &self->leftButtonSize;
}

//  writes the data member QSize QQC2::QStyleOptionTab::leftButtonSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC215QStyleOptionTab14leftButtonSize(
    QQC2::QStyleOptionTab *self,
    const QSize *value) {
  self->leftButtonSize = *value;
}

//  reads the data member QSize QQC2::QStyleOptionTab::rightButtonSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC215QStyleOptionTab15rightButtonSize(
    QQC2::QStyleOptionTab *self) {
  return &self->rightButtonSize;
}

//  writes the data member QSize QQC2::QStyleOptionTab::rightButtonSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC215QStyleOptionTab15rightButtonSize(
    QQC2::QStyleOptionTab *self,
    const QSize *value) {
  self->rightButtonSize = *value;
}

//  reads the data member TabFeatures QQC2::QStyleOptionTab::features
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC215QStyleOptionTab8features(QQC2::QStyleOptionTab *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member TabFeatures QQC2::QStyleOptionTab::features
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC215QStyleOptionTab8features(
    QQC2::QStyleOptionTab *self,
    int value) {
  self->features = QFlags<QQC2::QStyleOptionTab::TabFeature>::fromInt(value);
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionTab::QStyleOptionTab()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTab *ritual_ZN4QQC215QStyleOptionTabC1Ev() {
  return new QQC2::QStyleOptionTab();
}

//  QQC2::QStyleOptionTab::QStyleOptionTab(const QStyleOptionTab &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTab *ritual_ZN4QQC215QStyleOptionTabC1ERKS0_(
    const QQC2::QStyleOptionTab *other) {
  return new QQC2::QStyleOptionTab(*other);
}

//  QQC2::QStyleOptionTab::QStyleOptionTab(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTab *ritual_ZN4QQC215QStyleOptionTabC1Ei(int version) {
  return new QQC2::QStyleOptionTab(version);
}

//  QQC2::QStyleOptionTab::~QStyleOptionTab()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC215QStyleOptionTabD1Ev(QQC2::QStyleOptionTab *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
