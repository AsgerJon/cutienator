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

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 500, as _ZN4QQC224QStyleOptionGraphicsItemC1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionGraphicsItem::QStyleOptionGraphicsItem()
    : QStyleOption(Version, Type), levelOfDetail(1)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 523, as _ZN4QQC224QStyleOptionGraphicsItem26levelOfDetailFromTransformERK10QTransform
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline qreal QStyleOptionGraphicsItem::levelOfDetailFromTransform(const QTransform &worldTransform)
{
    if (worldTransform.type() <= QTransform::TxTranslate)
        return 1; // Translation only? The LOD is 1.

    // Two unit vectors.
    QLineF v1(0, 0, 1, 0);
    QLineF v2(0, 0, 0, 1);
    // LOD is the transformed area of a 1x1 rectangle.
    return qSqrt(worldTransform.map(v1).length() * worldTransform.map(v2).length());
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 505, as _ZN4QQC224QStyleOptionGraphicsItemC1Ei
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOptionGraphicsItem::QStyleOptionGraphicsItem(int versionIn)
    : QStyleOption(versionIn, Type), levelOfDetail(1)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QStyleOptionGraphicsItem &QQC2::QStyleOptionGraphicsItem::operator=(const
//      QStyleOptionGraphicsItem &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionGraphicsItem *ritual_ZN4QQC224QStyleOptionGraphicsItemaSERKS0_(
    QQC2::QStyleOptionGraphicsItem *self,
    const QQC2::QStyleOptionGraphicsItem *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QRectF QQC2::QStyleOptionGraphicsItem::exposedRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_4QQC224QStyleOptionGraphicsItem11exposedRect(
    QQC2::QStyleOptionGraphicsItem *self) {
  return &self->exposedRect;
}

//  writes the data member QRectF QQC2::QStyleOptionGraphicsItem::exposedRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC224QStyleOptionGraphicsItem11exposedRect(
    QQC2::QStyleOptionGraphicsItem *self,
    const QRectF *value) {
  self->exposedRect = *value;
}

//  reads the data member qreal QQC2::QStyleOptionGraphicsItem::levelOfDetail
extern "C" Q_DECL_EXPORT
qreal ritual_get_4QQC224QStyleOptionGraphicsItem13levelOfDetail(
    QQC2::QStyleOptionGraphicsItem *self) {
  return self->levelOfDetail;
}

//  writes the data member qreal
//      QQC2::QStyleOptionGraphicsItem::levelOfDetail
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC224QStyleOptionGraphicsItem13levelOfDetail(
    QQC2::QStyleOptionGraphicsItem *self,
    qreal value) {
  self->levelOfDetail = value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtGui/qtransform.h>

//  QQC2::QStyleOptionGraphicsItem::QStyleOptionGraphicsItem()
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionGraphicsItem *ritual_ZN4QQC224QStyleOptionGraphicsItemC1Ev() {
  return new QQC2::QStyleOptionGraphicsItem();
}

//  QQC2::QStyleOptionGraphicsItem::QStyleOptionGraphicsItem(const
//      QStyleOptionGraphicsItem &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionGraphicsItem *ritual_ZN4QQC224QStyleOptionGraphicsItemC1ERKS0_(
    const QQC2::QStyleOptionGraphicsItem *other) {
  return new QQC2::QStyleOptionGraphicsItem(*other);
}

//  qreal QQC2::QStyleOptionGraphicsItem::levelOfDetailFromTransform(const
//      QTransform &worldTransform)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN4QQC224QStyleOptionGraphicsItem26levelOfDetailFromTransformERK10QTransform(
    const QTransform *worldTransform) {
  return QQC2::QStyleOptionGraphicsItem::levelOfDetailFromTransform(
      *worldTransform);
}

//  QQC2::QStyleOptionGraphicsItem::QStyleOptionGraphicsItem(int version)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionGraphicsItem *ritual_ZN4QQC224QStyleOptionGraphicsItemC1Ei(
    int version) {
  return new QQC2::QStyleOptionGraphicsItem(version);
}

//  QQC2::QStyleOptionGraphicsItem::~QStyleOptionGraphicsItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC224QStyleOptionGraphicsItemD1Ev(
    QQC2::QStyleOptionGraphicsItem *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
