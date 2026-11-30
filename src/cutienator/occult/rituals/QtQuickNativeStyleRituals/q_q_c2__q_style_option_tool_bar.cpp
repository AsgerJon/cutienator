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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 166, as _ZN4QQC219QStyleOptionToolBarC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionToolBar::QStyleOptionToolBar()
    : QStyleOption(Version, SO_ToolBar), positionOfLine(OnlyOne), positionWithinLine(OnlyOne),
      toolBarArea(Qt::TopToolBarArea), features(None), lineWidth(0), midLineWidth(0)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 177, as _ZN4QQC219QStyleOptionToolBarC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionToolBar::QStyleOptionToolBar(int versionIn)
: QStyleOption(versionIn, SO_ToolBar), positionOfLine(OnlyOne), positionWithinLine(OnlyOne),
  toolBarArea(Qt::TopToolBarArea), features(None), lineWidth(0), midLineWidth(0)
{

}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionToolBar &QQC2::QStyleOptionToolBar::operator=(const
//      QStyleOptionToolBar &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBar *ritual_ZN4QQC219QStyleOptionToolBaraSERKS0_(
    QQC2::QStyleOptionToolBar *self,
    const QQC2::QStyleOptionToolBar *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member ToolBarPosition
//      QQC2::QStyleOptionToolBar::positionOfLine
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBar::ToolBarPosition ritual_get_4QQC219QStyleOptionToolBar14positionOfLine(
    QQC2::QStyleOptionToolBar *self) {
  return self->positionOfLine;
}

//  writes the data member ToolBarPosition
//      QQC2::QStyleOptionToolBar::positionOfLine
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBar14positionOfLine(
    QQC2::QStyleOptionToolBar *self,
    QQC2::QStyleOptionToolBar::ToolBarPosition value) {
  self->positionOfLine = value;
}

//  reads the data member ToolBarPosition
//      QQC2::QStyleOptionToolBar::positionWithinLine
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBar::ToolBarPosition ritual_get_4QQC219QStyleOptionToolBar18positionWithinLine(
    QQC2::QStyleOptionToolBar *self) {
  return self->positionWithinLine;
}

//  writes the data member ToolBarPosition
//      QQC2::QStyleOptionToolBar::positionWithinLine
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBar18positionWithinLine(
    QQC2::QStyleOptionToolBar *self,
    QQC2::QStyleOptionToolBar::ToolBarPosition value) {
  self->positionWithinLine = value;
}

//  reads the data member Qt::ToolBarArea
//      QQC2::QStyleOptionToolBar::toolBarArea
extern "C" Q_DECL_EXPORT
Qt::ToolBarArea ritual_get_4QQC219QStyleOptionToolBar11toolBarArea(
    QQC2::QStyleOptionToolBar *self) {
  return self->toolBarArea;
}

//  writes the data member Qt::ToolBarArea
//      QQC2::QStyleOptionToolBar::toolBarArea
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBar11toolBarArea(
    QQC2::QStyleOptionToolBar *self,
    Qt::ToolBarArea value) {
  self->toolBarArea = value;
}

//  reads the data member ToolBarFeatures QQC2::QStyleOptionToolBar::features
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC219QStyleOptionToolBar8features(
    QQC2::QStyleOptionToolBar *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member ToolBarFeatures
//      QQC2::QStyleOptionToolBar::features
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBar8features(
    QQC2::QStyleOptionToolBar *self,
    int value) {
  self->features = QFlags<QQC2::QStyleOptionToolBar::ToolBarFeature>::fromInt(value);
}

//  reads the data member int QQC2::QStyleOptionToolBar::lineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC219QStyleOptionToolBar9lineWidth(
    QQC2::QStyleOptionToolBar *self) {
  return self->lineWidth;
}

//  writes the data member int QQC2::QStyleOptionToolBar::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBar9lineWidth(
    QQC2::QStyleOptionToolBar *self,
    int value) {
  self->lineWidth = value;
}

//  reads the data member int QQC2::QStyleOptionToolBar::midLineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC219QStyleOptionToolBar12midLineWidth(
    QQC2::QStyleOptionToolBar *self) {
  return self->midLineWidth;
}

//  writes the data member int QQC2::QStyleOptionToolBar::midLineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBar12midLineWidth(
    QQC2::QStyleOptionToolBar *self,
    int value) {
  self->midLineWidth = value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionToolBar::QStyleOptionToolBar()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBar *ritual_ZN4QQC219QStyleOptionToolBarC1Ev() {
  return new QQC2::QStyleOptionToolBar();
}

//  QQC2::QStyleOptionToolBar::QStyleOptionToolBar(const QStyleOptionToolBar
//      &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBar *ritual_ZN4QQC219QStyleOptionToolBarC1ERKS0_(
    const QQC2::QStyleOptionToolBar *other) {
  return new QQC2::QStyleOptionToolBar(*other);
}

//  QQC2::QStyleOptionToolBar::QStyleOptionToolBar(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBar *ritual_ZN4QQC219QStyleOptionToolBarC1Ei(
    int version) {
  return new QQC2::QStyleOptionToolBar(version);
}

//  QQC2::QStyleOptionToolBar::~QStyleOptionToolBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC219QStyleOptionToolBarD1Ev(
    QQC2::QStyleOptionToolBar *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
