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
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 457, as _ZN4QQC226QStyleOptionTabWidgetFrameC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame()
    : QStyleOption(Version, SO_TabWidgetFrame), lineWidth(0), midLineWidth(0), shape(QStyleOptionTab::RoundedNorth)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 462, as _ZN4QQC226QStyleOptionTabWidgetFrameC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(int versionIn)
    : QStyleOption(versionIn, SO_TabWidgetFrame), lineWidth(0), midLineWidth(0)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionTabWidgetFrame
//      &QQC2::QStyleOptionTabWidgetFrame::operator=(const
//      QStyleOptionTabWidgetFrame &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTabWidgetFrame *ritual_ZN4QQC226QStyleOptionTabWidgetFrameaSERKS0_(
    QQC2::QStyleOptionTabWidgetFrame *self,
    const QQC2::QStyleOptionTabWidgetFrame *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member int QQC2::QStyleOptionTabWidgetFrame::lineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC226QStyleOptionTabWidgetFrame9lineWidth(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return self->lineWidth;
}

//  writes the data member int QQC2::QStyleOptionTabWidgetFrame::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame9lineWidth(
    QQC2::QStyleOptionTabWidgetFrame *self,
    int value) {
  self->lineWidth = value;
}

//  reads the data member int QQC2::QStyleOptionTabWidgetFrame::midLineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC226QStyleOptionTabWidgetFrame12midLineWidth(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return self->midLineWidth;
}

//  writes the data member int QQC2::QStyleOptionTabWidgetFrame::midLineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame12midLineWidth(
    QQC2::QStyleOptionTabWidgetFrame *self,
    int value) {
  self->midLineWidth = value;
}

//  reads the data member QStyleOptionTab::Shape
//      QQC2::QStyleOptionTabWidgetFrame::shape
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTab::Shape ritual_get_4QQC226QStyleOptionTabWidgetFrame5shape(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return self->shape;
}

//  writes the data member QStyleOptionTab::Shape
//      QQC2::QStyleOptionTabWidgetFrame::shape
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame5shape(
    QQC2::QStyleOptionTabWidgetFrame *self,
    QQC2::QStyleOptionTab::Shape value) {
  self->shape = value;
}

//  reads the data member QSize QQC2::QStyleOptionTabWidgetFrame::tabBarSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC226QStyleOptionTabWidgetFrame10tabBarSize(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return &self->tabBarSize;
}

//  writes the data member QSize QQC2::QStyleOptionTabWidgetFrame::tabBarSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame10tabBarSize(
    QQC2::QStyleOptionTabWidgetFrame *self,
    const QSize *value) {
  self->tabBarSize = *value;
}

//  reads the data member QSize
//      QQC2::QStyleOptionTabWidgetFrame::rightCornerWidgetSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC226QStyleOptionTabWidgetFrame21rightCornerWidgetSize(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return &self->rightCornerWidgetSize;
}

//  writes the data member QSize
//      QQC2::QStyleOptionTabWidgetFrame::rightCornerWidgetSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame21rightCornerWidgetSize(
    QQC2::QStyleOptionTabWidgetFrame *self,
    const QSize *value) {
  self->rightCornerWidgetSize = *value;
}

//  reads the data member QSize
//      QQC2::QStyleOptionTabWidgetFrame::leftCornerWidgetSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC226QStyleOptionTabWidgetFrame20leftCornerWidgetSize(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return &self->leftCornerWidgetSize;
}

//  writes the data member QSize
//      QQC2::QStyleOptionTabWidgetFrame::leftCornerWidgetSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame20leftCornerWidgetSize(
    QQC2::QStyleOptionTabWidgetFrame *self,
    const QSize *value) {
  self->leftCornerWidgetSize = *value;
}

//  reads the data member QRect QQC2::QStyleOptionTabWidgetFrame::tabBarRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC226QStyleOptionTabWidgetFrame10tabBarRect(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return &self->tabBarRect;
}

//  writes the data member QRect QQC2::QStyleOptionTabWidgetFrame::tabBarRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame10tabBarRect(
    QQC2::QStyleOptionTabWidgetFrame *self,
    const QRect *value) {
  self->tabBarRect = *value;
}

//  reads the data member QRect
//      QQC2::QStyleOptionTabWidgetFrame::selectedTabRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC226QStyleOptionTabWidgetFrame15selectedTabRect(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return &self->selectedTabRect;
}

//  writes the data member QRect
//      QQC2::QStyleOptionTabWidgetFrame::selectedTabRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame15selectedTabRect(
    QQC2::QStyleOptionTabWidgetFrame *self,
    const QRect *value) {
  self->selectedTabRect = *value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  QQC2::QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTabWidgetFrame *ritual_ZN4QQC226QStyleOptionTabWidgetFrameC1Ev() {
  return new QQC2::QStyleOptionTabWidgetFrame();
}

//  QQC2::QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(const
//      QStyleOptionTabWidgetFrame &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTabWidgetFrame *ritual_ZN4QQC226QStyleOptionTabWidgetFrameC1ERKS0_(
    const QQC2::QStyleOptionTabWidgetFrame *other) {
  return new QQC2::QStyleOptionTabWidgetFrame(*other);
}

//  QQC2::QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTabWidgetFrame *ritual_ZN4QQC226QStyleOptionTabWidgetFrameC1Ei(
    int version) {
  return new QQC2::QStyleOptionTabWidgetFrame(version);
}

//  QQC2::QStyleOptionTabWidgetFrame::~QStyleOptionTabWidgetFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC226QStyleOptionTabWidgetFrameD1Ev(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
