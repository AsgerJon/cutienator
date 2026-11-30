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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 223, as _ZN4QQC223QStyleOptionProgressBarC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionProgressBar::QStyleOptionProgressBar()
    : QStyleOption(QStyleOptionProgressBar::Version, SO_ProgressBar),
      minimum(0), maximum(0), progress(0), textAlignment(Qt::AlignLeft), textVisible(false),
      invertedAppearance(false), bottomToTop(false)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 230, as _ZN4QQC223QStyleOptionProgressBarC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionProgressBar::QStyleOptionProgressBar(int versionIn)
    : QStyleOption(versionIn, SO_ProgressBar),
      minimum(0), maximum(0), progress(0), textAlignment(Qt::AlignLeft), textVisible(false),
      invertedAppearance(false), bottomToTop(false)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionProgressBar &QQC2::QStyleOptionProgressBar::operator=(const
//      QStyleOptionProgressBar &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionProgressBar *ritual_ZN4QQC223QStyleOptionProgressBaraSERKS0_(
    QQC2::QStyleOptionProgressBar *self,
    const QQC2::QStyleOptionProgressBar *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member int QQC2::QStyleOptionProgressBar::minimum
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC223QStyleOptionProgressBar7minimum(
    QQC2::QStyleOptionProgressBar *self) {
  return self->minimum;
}

//  writes the data member int QQC2::QStyleOptionProgressBar::minimum
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar7minimum(
    QQC2::QStyleOptionProgressBar *self,
    int value) {
  self->minimum = value;
}

//  reads the data member int QQC2::QStyleOptionProgressBar::maximum
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC223QStyleOptionProgressBar7maximum(
    QQC2::QStyleOptionProgressBar *self) {
  return self->maximum;
}

//  writes the data member int QQC2::QStyleOptionProgressBar::maximum
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar7maximum(
    QQC2::QStyleOptionProgressBar *self,
    int value) {
  self->maximum = value;
}

//  reads the data member int QQC2::QStyleOptionProgressBar::progress
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC223QStyleOptionProgressBar8progress(
    QQC2::QStyleOptionProgressBar *self) {
  return self->progress;
}

//  writes the data member int QQC2::QStyleOptionProgressBar::progress
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar8progress(
    QQC2::QStyleOptionProgressBar *self,
    int value) {
  self->progress = value;
}

//  reads the data member QString QQC2::QStyleOptionProgressBar::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC223QStyleOptionProgressBar4text(
    QQC2::QStyleOptionProgressBar *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionProgressBar::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar4text(
    QQC2::QStyleOptionProgressBar *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member Qt::Alignment
//      QQC2::QStyleOptionProgressBar::textAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC223QStyleOptionProgressBar13textAlignment(
    QQC2::QStyleOptionProgressBar *self) {
  return static_cast<int>(self->textAlignment.toInt());
}

//  writes the data member Qt::Alignment
//      QQC2::QStyleOptionProgressBar::textAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar13textAlignment(
    QQC2::QStyleOptionProgressBar *self,
    int value) {
  self->textAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member bool QQC2::QStyleOptionProgressBar::textVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC223QStyleOptionProgressBar11textVisible(
    QQC2::QStyleOptionProgressBar *self) {
  return self->textVisible;
}

//  writes the data member bool QQC2::QStyleOptionProgressBar::textVisible
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar11textVisible(
    QQC2::QStyleOptionProgressBar *self,
    bool value) {
  self->textVisible = value;
}

//  reads the data member bool
//      QQC2::QStyleOptionProgressBar::invertedAppearance
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC223QStyleOptionProgressBar18invertedAppearance(
    QQC2::QStyleOptionProgressBar *self) {
  return self->invertedAppearance;
}

//  writes the data member bool
//      QQC2::QStyleOptionProgressBar::invertedAppearance
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar18invertedAppearance(
    QQC2::QStyleOptionProgressBar *self,
    bool value) {
  self->invertedAppearance = value;
}

//  reads the data member bool QQC2::QStyleOptionProgressBar::bottomToTop
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC223QStyleOptionProgressBar11bottomToTop(
    QQC2::QStyleOptionProgressBar *self) {
  return self->bottomToTop;
}

//  writes the data member bool QQC2::QStyleOptionProgressBar::bottomToTop
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC223QStyleOptionProgressBar11bottomToTop(
    QQC2::QStyleOptionProgressBar *self,
    bool value) {
  self->bottomToTop = value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionProgressBar::QStyleOptionProgressBar()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionProgressBar *ritual_ZN4QQC223QStyleOptionProgressBarC1Ev() {
  return new QQC2::QStyleOptionProgressBar();
}

//  QQC2::QStyleOptionProgressBar::QStyleOptionProgressBar(const
//      QStyleOptionProgressBar &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionProgressBar *ritual_ZN4QQC223QStyleOptionProgressBarC1ERKS0_(
    const QQC2::QStyleOptionProgressBar *other) {
  return new QQC2::QStyleOptionProgressBar(*other);
}

//  QQC2::QStyleOptionProgressBar::QStyleOptionProgressBar(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionProgressBar *ritual_ZN4QQC223QStyleOptionProgressBarC1Ei(
    int version) {
  return new QQC2::QStyleOptionProgressBar(version);
}

//  QQC2::QStyleOptionProgressBar::~QStyleOptionProgressBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC223QStyleOptionProgressBarD1Ev(
    QQC2::QStyleOptionProgressBar *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
