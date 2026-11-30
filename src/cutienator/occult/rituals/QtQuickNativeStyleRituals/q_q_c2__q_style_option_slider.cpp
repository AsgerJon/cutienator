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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 274, as _ZN4QQC218QStyleOptionSliderC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionSlider::QStyleOptionSlider()
    : QStyleOptionComplex(Version, SO_Slider), orientation(Qt::Horizontal), minimum(0), maximum(0),
      tickPosition(NoTicks), tickInterval(0), upsideDown(false),
      sliderPosition(0), sliderValue(0), singleStep(0), pageStep(0), notchTarget(0.0),
      dialWrapping(false)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 285, as _ZN4QQC218QStyleOptionSliderC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionSlider::QStyleOptionSlider(int versionIn)
    : QStyleOptionComplex(versionIn, SO_Slider), orientation(Qt::Horizontal), minimum(0), maximum(0),
      tickPosition(NoTicks), tickInterval(0), upsideDown(false),
      sliderPosition(0), sliderValue(0), singleStep(0), pageStep(0), notchTarget(0.0),
      dialWrapping(false)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionSlider &QQC2::QStyleOptionSlider::operator=(const
//      QStyleOptionSlider &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionSlider *ritual_ZN4QQC218QStyleOptionSlideraSERKS0_(
    QQC2::QStyleOptionSlider *self,
    const QQC2::QStyleOptionSlider *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member Qt::Orientation
//      QQC2::QStyleOptionSlider::orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_4QQC218QStyleOptionSlider11orientation(
    QQC2::QStyleOptionSlider *self) {
  return self->orientation;
}

//  writes the data member Qt::Orientation
//      QQC2::QStyleOptionSlider::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider11orientation(
    QQC2::QStyleOptionSlider *self,
    Qt::Orientation value) {
  self->orientation = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::minimum
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider7minimum(
    QQC2::QStyleOptionSlider *self) {
  return self->minimum;
}

//  writes the data member int QQC2::QStyleOptionSlider::minimum
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider7minimum(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->minimum = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::maximum
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider7maximum(
    QQC2::QStyleOptionSlider *self) {
  return self->maximum;
}

//  writes the data member int QQC2::QStyleOptionSlider::maximum
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider7maximum(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->maximum = value;
}

//  reads the data member TickPosition QQC2::QStyleOptionSlider::tickPosition
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionSlider::TickPosition ritual_get_4QQC218QStyleOptionSlider12tickPosition(
    QQC2::QStyleOptionSlider *self) {
  return self->tickPosition;
}

//  writes the data member TickPosition
//      QQC2::QStyleOptionSlider::tickPosition
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider12tickPosition(
    QQC2::QStyleOptionSlider *self,
    QQC2::QStyleOptionSlider::TickPosition value) {
  self->tickPosition = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::tickInterval
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider12tickInterval(
    QQC2::QStyleOptionSlider *self) {
  return self->tickInterval;
}

//  writes the data member int QQC2::QStyleOptionSlider::tickInterval
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider12tickInterval(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->tickInterval = value;
}

//  reads the data member bool QQC2::QStyleOptionSlider::upsideDown
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC218QStyleOptionSlider10upsideDown(
    QQC2::QStyleOptionSlider *self) {
  return self->upsideDown;
}

//  writes the data member bool QQC2::QStyleOptionSlider::upsideDown
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider10upsideDown(
    QQC2::QStyleOptionSlider *self,
    bool value) {
  self->upsideDown = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::sliderPosition
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider14sliderPosition(
    QQC2::QStyleOptionSlider *self) {
  return self->sliderPosition;
}

//  writes the data member int QQC2::QStyleOptionSlider::sliderPosition
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider14sliderPosition(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->sliderPosition = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::sliderValue
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider11sliderValue(
    QQC2::QStyleOptionSlider *self) {
  return self->sliderValue;
}

//  writes the data member int QQC2::QStyleOptionSlider::sliderValue
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider11sliderValue(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->sliderValue = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::singleStep
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider10singleStep(
    QQC2::QStyleOptionSlider *self) {
  return self->singleStep;
}

//  writes the data member int QQC2::QStyleOptionSlider::singleStep
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider10singleStep(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->singleStep = value;
}

//  reads the data member int QQC2::QStyleOptionSlider::pageStep
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC218QStyleOptionSlider8pageStep(
    QQC2::QStyleOptionSlider *self) {
  return self->pageStep;
}

//  writes the data member int QQC2::QStyleOptionSlider::pageStep
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider8pageStep(
    QQC2::QStyleOptionSlider *self,
    int value) {
  self->pageStep = value;
}

//  reads the data member qreal QQC2::QStyleOptionSlider::notchTarget
extern "C" Q_DECL_EXPORT
qreal ritual_get_4QQC218QStyleOptionSlider11notchTarget(
    QQC2::QStyleOptionSlider *self) {
  return self->notchTarget;
}

//  writes the data member qreal QQC2::QStyleOptionSlider::notchTarget
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider11notchTarget(
    QQC2::QStyleOptionSlider *self,
    qreal value) {
  self->notchTarget = value;
}

//  reads the data member bool QQC2::QStyleOptionSlider::dialWrapping
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC218QStyleOptionSlider12dialWrapping(
    QQC2::QStyleOptionSlider *self) {
  return self->dialWrapping;
}

//  writes the data member bool QQC2::QStyleOptionSlider::dialWrapping
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider12dialWrapping(
    QQC2::QStyleOptionSlider *self,
    bool value) {
  self->dialWrapping = value;
}

//  reads the data member qreal QQC2::QStyleOptionSlider::startAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_4QQC218QStyleOptionSlider10startAngle(
    QQC2::QStyleOptionSlider *self) {
  return self->startAngle;
}

//  writes the data member qreal QQC2::QStyleOptionSlider::startAngle
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider10startAngle(
    QQC2::QStyleOptionSlider *self,
    qreal value) {
  self->startAngle = value;
}

//  reads the data member qreal QQC2::QStyleOptionSlider::endAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_4QQC218QStyleOptionSlider8endAngle(
    QQC2::QStyleOptionSlider *self) {
  return self->endAngle;
}

//  writes the data member qreal QQC2::QStyleOptionSlider::endAngle
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC218QStyleOptionSlider8endAngle(
    QQC2::QStyleOptionSlider *self,
    qreal value) {
  self->endAngle = value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionSlider::QStyleOptionSlider()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionSlider *ritual_ZN4QQC218QStyleOptionSliderC1Ev() {
  return new QQC2::QStyleOptionSlider();
}

//  QQC2::QStyleOptionSlider::QStyleOptionSlider(const QStyleOptionSlider
//      &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionSlider *ritual_ZN4QQC218QStyleOptionSliderC1ERKS0_(
    const QQC2::QStyleOptionSlider *other) {
  return new QQC2::QStyleOptionSlider(*other);
}

//  QQC2::QStyleOptionSlider::QStyleOptionSlider(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionSlider *ritual_ZN4QQC218QStyleOptionSliderC1Ei(
    int version) {
  return new QQC2::QStyleOptionSlider(version);
}

//  QQC2::QStyleOptionSlider::~QStyleOptionSlider()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC218QStyleOptionSliderD1Ev(QQC2::QStyleOptionSlider *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
