//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qgraphstheme_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qgraphstheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/qgraphstheme.h>
#include <QtGraphs/private/commonutils_p.h>
#include <QtGui/QGuiApplication>
#include <QtGui/QLinearGradient>
#include <QtQml/QQmlListProperty>
#include <QtGui/QStyleHints>
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/private/qgraphstheme_p.h>
#include <QtGraphs/private/qquickgraphscolor_p.h>
#include <QtQuick/private/qquickrectangle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/common/theme/qgraphstheme.cpp, line 2215, as _ZN18QGraphsLinePrivateC1Ev
inline QGraphsLinePrivate::QGraphsLinePrivate()
    : QSharedData()
    , m_mainColor(QColor())
    , m_subColor(QColor())
    , m_mainWidth(2.0f)
    , m_subWidth(1.0f)
    , m_labelTextColor(QColor())
    , m_mainThemeColor(QColor())
    , m_subThemeColor(QColor())
    , m_labelTextThemeColor(QColor())
    , m_bits(QGraphsLineCustomField())
{}

//  from ../qtgraphs/src/common/theme/qgraphstheme.cpp, line 2241, as _ZN18QGraphsLinePrivateD1Ev
inline QGraphsLinePrivate::~QGraphsLinePrivate()
    = default;

//  from ../qtgraphs/src/common/theme/qgraphstheme.cpp, line 2228, as _ZN18QGraphsLinePrivateC1ERKS_
inline QGraphsLinePrivate::QGraphsLinePrivate(const QGraphsLinePrivate &other)
    : QSharedData(other)
    , m_mainColor(other.m_mainColor)
    , m_subColor(other.m_subColor)
    , m_mainWidth(other.m_mainWidth)
    , m_subWidth(other.m_subWidth)
    , m_labelTextColor(other.m_labelTextColor)
    , m_mainThemeColor(other.m_mainThemeColor)
    , m_subThemeColor(other.m_subThemeColor)
    , m_labelTextThemeColor(other.m_labelTextThemeColor)
    , m_bits(other.m_bits)
{}

//  from ../qtgraphs/src/common/theme/qgraphstheme.cpp, line 2244, as _ZN18QGraphsLinePrivate15resetCustomBitsEv
inline void QGraphsLinePrivate::resetCustomBits()
{
    m_bits.mainColorCustom = false;
    m_bits.subColorCustom = false;
    m_bits.labelTextColorCustom = false;
}

//  from ../qtgraphs/src/common/theme/qgraphstheme.cpp, line 2254, as _Z13comparesEqualRK18QGraphsLinePrivateS1_
inline bool comparesEqual(const QGraphsLinePrivate &lhs, const QGraphsLinePrivate &rhs) noexcept
{
    bool ret = true;
    ret = ret && (lhs.m_bits.mainColorCustom == rhs.m_bits.mainColorCustom);
    if (!ret)
        return ret;
    ret = ret && (lhs.m_bits.subColorCustom == rhs.m_bits.subColorCustom);
    if (!ret)
        return ret;
    ret = ret && (lhs.m_bits.labelTextColorCustom == rhs.m_bits.labelTextColorCustom);
    if (!ret)
        return ret;
    ret = ret && (lhs.m_mainColor == rhs.m_mainColor);
    if (!ret)
        return ret;
    ret = ret && (lhs.m_subColor == rhs.m_subColor);
    if (!ret)
        return ret;
    ret = ret && QtPrivate::fuzzyCompare(lhs.m_mainWidth, rhs.m_mainWidth);
    if (!ret)
        return ret;
    ret = ret && QtPrivate::fuzzyCompare(lhs.m_subWidth, rhs.m_subWidth);
    if (!ret)
        return ret;
    ret = ret && (lhs.m_labelTextColor == rhs.m_labelTextColor);
    if (!ret)
        return ret;
    ret = ret && (lhs.m_mainThemeColor == rhs.m_mainThemeColor);
    if (!ret)
        return ret;
    ret = ret && (lhs.m_subThemeColor == rhs.m_subThemeColor);
    if (!ret)
        return ret;
    ret = ret && (lhs.m_labelTextThemeColor == rhs.m_labelTextThemeColor);
    if (!ret)
        return ret;

    return ret;
}
//  -----------------------------------------------------------------------

//  QGraphsLinePrivate::QGraphsLinePrivate()
extern "C" Q_DECL_EXPORT
QGraphsLinePrivate *ritual_ZN18QGraphsLinePrivateC1Ev() {
  return new QGraphsLinePrivate();
}

//  QGraphsLinePrivate::~QGraphsLinePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGraphsLinePrivateD1Ev(QGraphsLinePrivate *self) {
  delete self;
}

//  QGraphsLinePrivate::QGraphsLinePrivate(const QGraphsLinePrivate &other)
extern "C" Q_DECL_EXPORT
QGraphsLinePrivate *ritual_ZN18QGraphsLinePrivateC1ERKS_(
    const QGraphsLinePrivate *other) {
  return new QGraphsLinePrivate(*other);
}

//  void QGraphsLinePrivate::resetCustomBits()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGraphsLinePrivate15resetCustomBitsEv(
    QGraphsLinePrivate *self) {
  self->resetCustomBits();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>

//  reads the data member QColor QGraphsLinePrivate::m_mainColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18QGraphsLinePrivate11m_mainColor(
    QGraphsLinePrivate *self) {
  return &self->m_mainColor;
}

//  writes the data member QColor QGraphsLinePrivate::m_mainColor
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphsLinePrivate11m_mainColor(
    QGraphsLinePrivate *self,
    const QColor *value) {
  self->m_mainColor = *value;
}

//  reads the data member QColor QGraphsLinePrivate::m_subColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18QGraphsLinePrivate10m_subColor(
    QGraphsLinePrivate *self) {
  return &self->m_subColor;
}

//  writes the data member QColor QGraphsLinePrivate::m_subColor
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphsLinePrivate10m_subColor(
    QGraphsLinePrivate *self,
    const QColor *value) {
  self->m_subColor = *value;
}

//  reads the data member qreal QGraphsLinePrivate::m_mainWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QGraphsLinePrivate11m_mainWidth(
    QGraphsLinePrivate *self) {
  return self->m_mainWidth;
}

//  writes the data member qreal QGraphsLinePrivate::m_mainWidth
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphsLinePrivate11m_mainWidth(
    QGraphsLinePrivate *self,
    qreal value) {
  self->m_mainWidth = value;
}

//  reads the data member qreal QGraphsLinePrivate::m_subWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QGraphsLinePrivate10m_subWidth(QGraphsLinePrivate *self) {
  return self->m_subWidth;
}

//  writes the data member qreal QGraphsLinePrivate::m_subWidth
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphsLinePrivate10m_subWidth(
    QGraphsLinePrivate *self,
    qreal value) {
  self->m_subWidth = value;
}

//  reads the data member QColor QGraphsLinePrivate::m_labelTextColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18QGraphsLinePrivate16m_labelTextColor(
    QGraphsLinePrivate *self) {
  return &self->m_labelTextColor;
}

//  writes the data member QColor QGraphsLinePrivate::m_labelTextColor
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphsLinePrivate16m_labelTextColor(
    QGraphsLinePrivate *self,
    const QColor *value) {
  self->m_labelTextColor = *value;
}

//  reads the data member QColor QGraphsLinePrivate::m_mainThemeColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18QGraphsLinePrivate16m_mainThemeColor(
    QGraphsLinePrivate *self) {
  return &self->m_mainThemeColor;
}

//  writes the data member QColor QGraphsLinePrivate::m_mainThemeColor
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphsLinePrivate16m_mainThemeColor(
    QGraphsLinePrivate *self,
    const QColor *value) {
  self->m_mainThemeColor = *value;
}

//  reads the data member QColor QGraphsLinePrivate::m_subThemeColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18QGraphsLinePrivate15m_subThemeColor(
    QGraphsLinePrivate *self) {
  return &self->m_subThemeColor;
}

//  writes the data member QColor QGraphsLinePrivate::m_subThemeColor
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphsLinePrivate15m_subThemeColor(
    QGraphsLinePrivate *self,
    const QColor *value) {
  self->m_subThemeColor = *value;
}

//  reads the data member QColor QGraphsLinePrivate::m_labelTextThemeColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18QGraphsLinePrivate21m_labelTextThemeColor(
    QGraphsLinePrivate *self) {
  return &self->m_labelTextThemeColor;
}

//  writes the data member QColor QGraphsLinePrivate::m_labelTextThemeColor
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphsLinePrivate21m_labelTextThemeColor(
    QGraphsLinePrivate *self,
    const QColor *value) {
  self->m_labelTextThemeColor = *value;
}

//  reads the data member QGraphsLineCustomField QGraphsLinePrivate::m_bits
extern "C" Q_DECL_EXPORT
QGraphsLinePrivate::QGraphsLineCustomField *ritual_get_18QGraphsLinePrivate6m_bits(
    QGraphsLinePrivate *self) {
  return &self->m_bits;
}

//  writes the data member QGraphsLineCustomField QGraphsLinePrivate::m_bits
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphsLinePrivate6m_bits(
    QGraphsLinePrivate *self,
    const QGraphsLinePrivate::QGraphsLineCustomField *value) {
  self->m_bits = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool operator==(const QGraphsLinePrivate &lhs, const QGraphsLinePrivate
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK18QGraphsLinePrivateS1_(
    const QGraphsLinePrivate *lhs,
    const QGraphsLinePrivate *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QGraphsLinePrivate &lhs, const QGraphsLinePrivate
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK18QGraphsLinePrivateS1_(
    const QGraphsLinePrivate *lhs,
    const QGraphsLinePrivate *rhs) {
  return operator!=(*lhs, *rhs);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGraphsLinePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphsLinePrivate() {
  return new QMetaType(QMetaType::fromType<QGraphsLinePrivate>());
}
