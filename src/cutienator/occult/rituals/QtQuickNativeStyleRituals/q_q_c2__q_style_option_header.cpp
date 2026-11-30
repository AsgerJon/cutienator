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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 122, as _ZN4QQC218QStyleOptionHeaderC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionHeader::QStyleOptionHeader()
    : QStyleOption(QStyleOptionHeader::Version, SO_Header),
      section(0), textAlignment(Qt::AlignLeft), iconAlignment(Qt::AlignLeft),
      position(QStyleOptionHeader::Beginning),
      selectedPosition(QStyleOptionHeader::NotAdjacent), sortIndicator(None),
      orientation(Qt::Horizontal)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 134, as _ZN4QQC218QStyleOptionHeaderC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionHeader::QStyleOptionHeader(int versionIn)
    : QStyleOption(versionIn, SO_Header),
      section(0), textAlignment(Qt::AlignLeft), iconAlignment(Qt::AlignLeft),
      position(QStyleOptionHeader::Beginning),
      selectedPosition(QStyleOptionHeader::NotAdjacent), sortIndicator(None),
      orientation(Qt::Horizontal)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionHeader &QQC2::QStyleOptionHeader::operator=(const
//      QStyleOptionHeader &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionHeader *ritual_ZN4QQC218QStyleOptionHeaderaSERKS0_(
    QQC2::QStyleOptionHeader *self,
    const QQC2::QStyleOptionHeader *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member int QQC2::QStyleOptionHeader::section
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionHeader7section(
    QQC2::QStyleOptionHeader *self) {
  return self->section;
}

//  writes the data member int QQC2::QStyleOptionHeader::section
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionHeader7section(
    QQC2::QStyleOptionHeader *self,
    int value) {
  self->section = value;
}

//  reads the data member QString QQC2::QStyleOptionHeader::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC218QStyleOptionHeader4text(
    QQC2::QStyleOptionHeader *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionHeader::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionHeader4text(
    QQC2::QStyleOptionHeader *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member Qt::Alignment
//      QQC2::QStyleOptionHeader::textAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionHeader13textAlignment(
    QQC2::QStyleOptionHeader *self) {
  return static_cast<int>(self->textAlignment.toInt());
}

//  writes the data member Qt::Alignment
//      QQC2::QStyleOptionHeader::textAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionHeader13textAlignment(
    QQC2::QStyleOptionHeader *self,
    int value) {
  self->textAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member QIcon QQC2::QStyleOptionHeader::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC218QStyleOptionHeader4icon(
    QQC2::QStyleOptionHeader *self) {
  return &self->icon;
}

//  writes the data member QIcon QQC2::QStyleOptionHeader::icon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionHeader4icon(
    QQC2::QStyleOptionHeader *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member Qt::Alignment
//      QQC2::QStyleOptionHeader::iconAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionHeader13iconAlignment(
    QQC2::QStyleOptionHeader *self) {
  return static_cast<int>(self->iconAlignment.toInt());
}

//  writes the data member Qt::Alignment
//      QQC2::QStyleOptionHeader::iconAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionHeader13iconAlignment(
    QQC2::QStyleOptionHeader *self,
    int value) {
  self->iconAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member SectionPosition QQC2::QStyleOptionHeader::position
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionHeader::SectionPosition ritual_get_4QQC218QStyleOptionHeader8position(
    QQC2::QStyleOptionHeader *self) {
  return self->position;
}

//  writes the data member SectionPosition QQC2::QStyleOptionHeader::position
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionHeader8position(
    QQC2::QStyleOptionHeader *self,
    QQC2::QStyleOptionHeader::SectionPosition value) {
  self->position = value;
}

//  reads the data member SelectedPosition
//      QQC2::QStyleOptionHeader::selectedPosition
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionHeader::SelectedPosition ritual_get_4QQC218QStyleOptionHeader16selectedPosition(
    QQC2::QStyleOptionHeader *self) {
  return self->selectedPosition;
}

//  writes the data member SelectedPosition
//      QQC2::QStyleOptionHeader::selectedPosition
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionHeader16selectedPosition(
    QQC2::QStyleOptionHeader *self,
    QQC2::QStyleOptionHeader::SelectedPosition value) {
  self->selectedPosition = value;
}

//  reads the data member SortIndicator
//      QQC2::QStyleOptionHeader::sortIndicator
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionHeader::SortIndicator ritual_get_4QQC218QStyleOptionHeader13sortIndicator(
    QQC2::QStyleOptionHeader *self) {
  return self->sortIndicator;
}

//  writes the data member SortIndicator
//      QQC2::QStyleOptionHeader::sortIndicator
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionHeader13sortIndicator(
    QQC2::QStyleOptionHeader *self,
    QQC2::QStyleOptionHeader::SortIndicator value) {
  self->sortIndicator = value;
}

//  reads the data member Qt::Orientation
//      QQC2::QStyleOptionHeader::orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_4QQC218QStyleOptionHeader11orientation(
    QQC2::QStyleOptionHeader *self) {
  return self->orientation;
}

//  writes the data member Qt::Orientation
//      QQC2::QStyleOptionHeader::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionHeader11orientation(
    QQC2::QStyleOptionHeader *self,
    Qt::Orientation value) {
  self->orientation = value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionHeader::QStyleOptionHeader()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionHeader *ritual_ZN4QQC218QStyleOptionHeaderC1Ev() {
  return new QQC2::QStyleOptionHeader();
}

//  QQC2::QStyleOptionHeader::QStyleOptionHeader(const QStyleOptionHeader
//      &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionHeader *ritual_ZN4QQC218QStyleOptionHeaderC1ERKS0_(
    const QQC2::QStyleOptionHeader *other) {
  return new QQC2::QStyleOptionHeader(*other);
}

//  QQC2::QStyleOptionHeader::QStyleOptionHeader(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionHeader *ritual_ZN4QQC218QStyleOptionHeaderC1Ei(
    int version) {
  return new QQC2::QStyleOptionHeader(version);
}

//  QQC2::QStyleOptionHeader::~QStyleOptionHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC218QStyleOptionHeaderD1Ev(QQC2::QStyleOptionHeader *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
