//  Written by dev_tooling.RitualGenerator from the records of QtQuickNativeS
//  tyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemscrollviewcorner_p.
//  h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the includes of the headers
//  'QtQuickNativeStyle/qtquicknativestyleexports.h' and
//  'QtQuickNativeStyle/QtQuickNativeStyle' are taken out, no Qt
//  installs them. Qt does not export this class, so what the generator
//  took from Qt's source (the bodies of 'paintEvent',
//  'calculateGeometry' and 'initStyleOption', which call functions of
//  Qt's library that are not exported), the 'own_' rituals and the
//  rituals of 'tr' and 'qt_metacast' are taken out: only the virtual
//  functions called through the object are left. The private
//  'initStyleOption' is no virtual function and goes with them.
//  Kept as it is when the generator runs again.
//  Edited again on 2026-11-29: the rituals added at the end (phase 2)
//  stand under the same condition, with the code of Qt's they need,
//  which Qt's library offers under no name, taken from Qt's source.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemscrollviewcorner_p.h>

//  const QMetaObject *QQuickStyleItemScrollViewCorner::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK31QQuickStyleItemScrollViewCorner10metaObjectEv(
    const QQuickStyleItemScrollViewCorner *self) {
  return self->metaObject();
}

//  QQuickStyleItemScrollViewCorner::~QQuickStyleItemScrollViewCorner()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuickStyleItemScrollViewCornerD1Ev(
    QQuickStyleItemScrollViewCorner *self) {
  delete self;
}

//  void QQuickStyleItemScrollViewCorner::paintEvent(QPainter *painter) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK31QQuickStyleItemScrollViewCorner10paintEventEP8QPainter(
    const QQuickStyleItemScrollViewCorner *self,
    QPainter *painter) {
  self->paintEvent(painter);
}

//  StyleItemGeometry QQuickStyleItemScrollViewCorner::calculateGeometry()
extern "C" Q_DECL_EXPORT
StyleItemGeometry *ritual_ZN31QQuickStyleItemScrollViewCorner17calculateGeometryEv(
    QQuickStyleItemScrollViewCorner *self) {
  return new StyleItemGeometry(self->calculateGeometry());
}

#endif  // defined(Q_OS_MACOS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_MACOS)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qquickstyleitemscrollviewcorner_p.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpainterpath.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitemscrollviewcorner.cpp, line 80, as _ZNK31QQuickStyleItemScrollViewCorner15initStyleOptionERN4QQC218QStyleOptionSliderE
inline void QQuickStyleItemScrollViewCorner::initStyleOption(QStyleOptionSlider &styleOption) const
{
    initStyleOptionBase(styleOption);

    styleOption.subControls = QStyle::SC_ScrollBarGroove;
    styleOption.activeSubControls = QStyle::SC_None;
    styleOption.pageStep = 1000;
    styleOption.minimum = 0;
    styleOption.maximum = 1;
    styleOption.sliderValue = 0;
}

//  -----------------------------------------------------------------------

//  QQuickStyleItemScrollViewCorner::QQuickStyleItemScrollViewCorner()
extern "C" Q_DECL_EXPORT
QQuickStyleItemScrollViewCorner *ritual_ZN31QQuickStyleItemScrollViewCornerC1Ev() {
  return new QQuickStyleItemScrollViewCorner();
}

#endif  // defined(Q_OS_MACOS)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS)
#include <QtCore/qstring.h>

//  QString QQuickStyleItemScrollViewCorner::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN31QQuickStyleItemScrollViewCorner2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickStyleItemScrollViewCorner::tr(s, c, n));
}

//  void QQuickStyleItemScrollViewCorner::initStyleOption(QStyleOptionSlider
//      &styleOption) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK31QQuickStyleItemScrollViewCorner15initStyleOptionERN4QQC218QStyleOptionSliderE(
    const QQuickStyleItemScrollViewCorner *self,
    QStyleOptionSlider *styleOption) {
  self->initStyleOption(*styleOption);
}

//  void QQuickStyleItemScrollViewCorner::paintEvent(QPainter *painter) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK31QQuickStyleItemScrollViewCorner10paintEventEP8QPainter(
    const QQuickStyleItemScrollViewCorner *self,
    QPainter *painter) {
  static_cast<const OwnQQuickStyleItemScrollViewCorner *>(self)->OwnQQuickStyleItemScrollViewCorner::paintEvent(
      painter);
}

#endif  // defined(Q_OS_MACOS)
