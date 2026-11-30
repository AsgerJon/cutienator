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
#include <QtCore/qrect.h>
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 356, as _ZN4QQC220QStyleOptionComboBoxC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionComboBox::QStyleOptionComboBox()
    : QStyleOptionComplex(Version, SO_ComboBox), editable(false), frame(true)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 361, as _ZN4QQC220QStyleOptionComboBoxC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionComboBox::QStyleOptionComboBox(int versionIn)
    : QStyleOptionComplex(versionIn, SO_ComboBox), editable(false), frame(true)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionComboBox &QQC2::QStyleOptionComboBox::operator=(const
//      QStyleOptionComboBox &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionComboBox *ritual_ZN4QQC220QStyleOptionComboBoxaSERKS0_(
    QQC2::QStyleOptionComboBox *self,
    const QQC2::QStyleOptionComboBox *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member bool QQC2::QStyleOptionComboBox::editable
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC220QStyleOptionComboBox8editable(
    QQC2::QStyleOptionComboBox *self) {
  return self->editable;
}

//  writes the data member bool QQC2::QStyleOptionComboBox::editable
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionComboBox8editable(
    QQC2::QStyleOptionComboBox *self,
    bool value) {
  self->editable = value;
}

//  reads the data member QRect QQC2::QStyleOptionComboBox::popupRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC220QStyleOptionComboBox9popupRect(
    QQC2::QStyleOptionComboBox *self) {
  return &self->popupRect;
}

//  writes the data member QRect QQC2::QStyleOptionComboBox::popupRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionComboBox9popupRect(
    QQC2::QStyleOptionComboBox *self,
    const QRect *value) {
  self->popupRect = *value;
}

//  reads the data member bool QQC2::QStyleOptionComboBox::frame
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC220QStyleOptionComboBox5frame(
    QQC2::QStyleOptionComboBox *self) {
  return self->frame;
}

//  writes the data member bool QQC2::QStyleOptionComboBox::frame
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionComboBox5frame(
    QQC2::QStyleOptionComboBox *self,
    bool value) {
  self->frame = value;
}

//  reads the data member QString QQC2::QStyleOptionComboBox::currentText
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC220QStyleOptionComboBox11currentText(
    QQC2::QStyleOptionComboBox *self) {
  return new QString(self->currentText);
}

//  writes the data member QString QQC2::QStyleOptionComboBox::currentText
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionComboBox11currentText(
    QQC2::QStyleOptionComboBox *self,
    const QString *value) {
  self->currentText = *value;
}

//  reads the data member QIcon QQC2::QStyleOptionComboBox::currentIcon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC220QStyleOptionComboBox11currentIcon(
    QQC2::QStyleOptionComboBox *self) {
  return &self->currentIcon;
}

//  writes the data member QIcon QQC2::QStyleOptionComboBox::currentIcon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionComboBox11currentIcon(
    QQC2::QStyleOptionComboBox *self,
    const QIcon *value) {
  self->currentIcon = *value;
}

//  reads the data member QSize QQC2::QStyleOptionComboBox::iconSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC220QStyleOptionComboBox8iconSize(
    QQC2::QStyleOptionComboBox *self) {
  return &self->iconSize;
}

//  writes the data member QSize QQC2::QStyleOptionComboBox::iconSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QStyleOptionComboBox8iconSize(
    QQC2::QStyleOptionComboBox *self,
    const QSize *value) {
  self->iconSize = *value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionComboBox::QStyleOptionComboBox()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionComboBox *ritual_ZN4QQC220QStyleOptionComboBoxC1Ev() {
  return new QQC2::QStyleOptionComboBox();
}

//  QQC2::QStyleOptionComboBox::QStyleOptionComboBox(const
//      QStyleOptionComboBox &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionComboBox *ritual_ZN4QQC220QStyleOptionComboBoxC1ERKS0_(
    const QQC2::QStyleOptionComboBox *other) {
  return new QQC2::QStyleOptionComboBox(*other);
}

//  QQC2::QStyleOptionComboBox::QStyleOptionComboBox(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionComboBox *ritual_ZN4QQC220QStyleOptionComboBoxC1Ei(
    int version) {
  return new QQC2::QStyleOptionComboBox(version);
}

//  QQC2::QStyleOptionComboBox::~QStyleOptionComboBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC220QStyleOptionComboBoxD1Ev(
    QQC2::QStyleOptionComboBox *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
