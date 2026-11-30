//  Written by dev_tooling.RitualGenerator from the records of QtQuickNativeS
//  tyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the include of the global header
//  'QtQuickNativeStyle/QtQuickNativeStyle' is taken out, no Qt installs
//  it. Qt builds the part for macOS and Windows only
//  (quickcontrols2-macos, quickcontrols2-windows), so the whole file
//  stands under that condition. Kept as it is when the generator runs
//  again.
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
#include <QtGui/qicon.h>
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 27, as _ZN4QQC212QStyleOptionD2Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption::~QStyleOption()
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 263, as _ZN4QQC219QStyleOptionComplexC2Eii
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionComplex::QStyleOptionComplex(int versionIn, int typeIn)
    : QStyleOption(versionIn, typeIn), subControls(QStyle::SC_All), activeSubControls(QStyle::SC_None)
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 338, as _ZN4QQC222QStyleOptionToolButtonC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionToolButton::QStyleOptionToolButton()
    : QStyleOptionComplex(Version, SO_ToolButton), features(None), arrowType(Qt::DownArrow)
    , toolButtonStyle(Qt::ToolButtonIconOnly)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 344, as _ZN4QQC222QStyleOptionToolButtonC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionToolButton::QStyleOptionToolButton(int versionIn)
    : QStyleOptionComplex(versionIn, SO_ToolButton), features(None), arrowType(Qt::DownArrow)
    , toolButtonStyle(Qt::ToolButtonIconOnly)

{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionToolButton &QQC2::QStyleOptionToolButton::operator=(const
//      QStyleOptionToolButton &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolButton *ritual_ZN4QQC222QStyleOptionToolButtonaSERKS0_(
    QQC2::QStyleOptionToolButton *self,
    const QQC2::QStyleOptionToolButton *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member ToolButtonFeatures
//      QQC2::QStyleOptionToolButton::features
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC222QStyleOptionToolButton8features(
    QQC2::QStyleOptionToolButton *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member ToolButtonFeatures
//      QQC2::QStyleOptionToolButton::features
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton8features(
    QQC2::QStyleOptionToolButton *self,
    int value) {
  self->features = QFlags<QQC2::QStyleOptionToolButton::ToolButtonFeature>::fromInt(value);
}

//  reads the data member QIcon QQC2::QStyleOptionToolButton::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC222QStyleOptionToolButton4icon(
    QQC2::QStyleOptionToolButton *self) {
  return &self->icon;
}

//  writes the data member QIcon QQC2::QStyleOptionToolButton::icon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton4icon(
    QQC2::QStyleOptionToolButton *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member QSize QQC2::QStyleOptionToolButton::iconSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC222QStyleOptionToolButton8iconSize(
    QQC2::QStyleOptionToolButton *self) {
  return &self->iconSize;
}

//  writes the data member QSize QQC2::QStyleOptionToolButton::iconSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton8iconSize(
    QQC2::QStyleOptionToolButton *self,
    const QSize *value) {
  self->iconSize = *value;
}

//  reads the data member QString QQC2::QStyleOptionToolButton::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC222QStyleOptionToolButton4text(
    QQC2::QStyleOptionToolButton *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionToolButton::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton4text(
    QQC2::QStyleOptionToolButton *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member Qt::ArrowType
//      QQC2::QStyleOptionToolButton::arrowType
extern "C" Q_DECL_EXPORT
Qt::ArrowType ritual_get_4QQC222QStyleOptionToolButton9arrowType(
    QQC2::QStyleOptionToolButton *self) {
  return self->arrowType;
}

//  writes the data member Qt::ArrowType
//      QQC2::QStyleOptionToolButton::arrowType
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton9arrowType(
    QQC2::QStyleOptionToolButton *self,
    Qt::ArrowType value) {
  self->arrowType = value;
}

//  reads the data member Qt::ToolButtonStyle
//      QQC2::QStyleOptionToolButton::toolButtonStyle
extern "C" Q_DECL_EXPORT
Qt::ToolButtonStyle ritual_get_4QQC222QStyleOptionToolButton15toolButtonStyle(
    QQC2::QStyleOptionToolButton *self) {
  return self->toolButtonStyle;
}

//  writes the data member Qt::ToolButtonStyle
//      QQC2::QStyleOptionToolButton::toolButtonStyle
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton15toolButtonStyle(
    QQC2::QStyleOptionToolButton *self,
    Qt::ToolButtonStyle value) {
  self->toolButtonStyle = value;
}

//  reads the data member QPoint QQC2::QStyleOptionToolButton::pos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_4QQC222QStyleOptionToolButton3pos(
    QQC2::QStyleOptionToolButton *self) {
  return &self->pos;
}

//  writes the data member QPoint QQC2::QStyleOptionToolButton::pos
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton3pos(
    QQC2::QStyleOptionToolButton *self,
    const QPoint *value) {
  self->pos = *value;
}

//  reads the data member QFont QQC2::QStyleOptionToolButton::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_4QQC222QStyleOptionToolButton4font(
    QQC2::QStyleOptionToolButton *self) {
  return &self->font;
}

//  writes the data member QFont QQC2::QStyleOptionToolButton::font
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton4font(
    QQC2::QStyleOptionToolButton *self,
    const QFont *value) {
  self->font = *value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionToolButton::QStyleOptionToolButton()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolButton *ritual_ZN4QQC222QStyleOptionToolButtonC1Ev() {
  return new QQC2::QStyleOptionToolButton();
}

//  QQC2::QStyleOptionToolButton::QStyleOptionToolButton(const
//      QStyleOptionToolButton &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolButton *ritual_ZN4QQC222QStyleOptionToolButtonC1ERKS0_(
    const QQC2::QStyleOptionToolButton *other) {
  return new QQC2::QStyleOptionToolButton(*other);
}

//  QQC2::QStyleOptionToolButton::QStyleOptionToolButton(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolButton *ritual_ZN4QQC222QStyleOptionToolButtonC1Ei(
    int version) {
  return new QQC2::QStyleOptionToolButton(version);
}

//  QQC2::QStyleOptionToolButton::~QStyleOptionToolButton()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC222QStyleOptionToolButtonD1Ev(
    QQC2::QStyleOptionToolButton *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
