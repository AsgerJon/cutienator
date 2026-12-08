//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qgraphstheme_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qgraphstheme.h>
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
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/common/theme/qgraphstheme.cpp, line 2253, as _ZN19QGraphsThemePrivateD1Ev
inline QGraphsThemePrivate::~QGraphsThemePrivate() {}

//  from ../qtgraphs/src/common/theme/qgraphstheme.cpp, line 2251, as _ZN19QGraphsThemePrivateC1Ev
inline QGraphsThemePrivate::QGraphsThemePrivate() {}
//  -----------------------------------------------------------------------

//  A QGraphsThemePrivate that Python can take functions over in. Every QGraphsThemePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGraphsThemePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGraphsThemePrivate : public QGraphsThemePrivate {
public:
  using QGraphsThemePrivate::QGraphsThemePrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGraphsThemePrivateCall0 cuteCall = reinterpret_cast<CuteQGraphsThemePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QGraphsThemePrivate::QGraphsThemePrivate()
extern "C" Q_DECL_EXPORT
QGraphsThemePrivate *ritual_ZN19QGraphsThemePrivateC1Ev() {
  return new CuteQGraphsThemePrivate();
}

//  QGraphsThemePrivate::~QGraphsThemePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphsThemePrivateD1Ev(QGraphsThemePrivate *self) {
  delete self;
}

//  QGraphsTheme *QGraphsThemePrivate::q_func()
extern "C" Q_DECL_EXPORT
QGraphsTheme *ritual_ZN19QGraphsThemePrivate6q_funcEv(
    QGraphsThemePrivate *self) {
  return self->q_func();
}

//  const QGraphsTheme *QGraphsThemePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGraphsTheme *ritual_ZNK19QGraphsThemePrivate6q_funcEv(
    const QGraphsThemePrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobjectdefs.h>
#include <QtCore/qobject.h>
#include <QtGui/qcolor.h>
#include <QtGui/qbrush.h>
#include <QtGui/qfont.h>
#include <QtGraphs/private/qquickgraphscolor_p.h>
#include <QtQuick/QtQuick>
#include <QtQuick/private/qquickrectangle_p.h>
#include <QtCore/qlist.h>

//  reads the data member QGraphsThemeDirtyBitField
//      QGraphsThemePrivate::m_dirtyBits
extern "C" Q_DECL_EXPORT
QGraphsThemeDirtyBitField *ritual_get_19QGraphsThemePrivate11m_dirtyBits(
    QGraphsThemePrivate *self) {
  return &self->m_dirtyBits;
}

//  writes the data member QGraphsThemeDirtyBitField
//      QGraphsThemePrivate::m_dirtyBits
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate11m_dirtyBits(
    QGraphsThemePrivate *self,
    const QGraphsThemeDirtyBitField *value) {
  self->m_dirtyBits = *value;
}

//  reads the data member QMetaObject::Connection
//      QGraphsThemePrivate::m_autoColorConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_19QGraphsThemePrivate21m_autoColorConnection(
    QGraphsThemePrivate *self) {
  return &self->m_autoColorConnection;
}

//  writes the data member QMetaObject::Connection
//      QGraphsThemePrivate::m_autoColorConnection
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate21m_autoColorConnection(
    QGraphsThemePrivate *self,
    const QMetaObject::Connection *value) {
  self->m_autoColorConnection = *value;
}

//  reads the data member bool QGraphsThemePrivate::m_themeDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGraphsThemePrivate12m_themeDirty(
    QGraphsThemePrivate *self) {
  return self->m_themeDirty;
}

//  writes the data member bool QGraphsThemePrivate::m_themeDirty
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate12m_themeDirty(
    QGraphsThemePrivate *self,
    bool value) {
  self->m_themeDirty = value;
}

//  reads the data member QGraphsTheme::ColorScheme
//      QGraphsThemePrivate::m_colorScheme
extern "C" Q_DECL_EXPORT
QGraphsTheme::ColorScheme ritual_get_19QGraphsThemePrivate13m_colorScheme(
    QGraphsThemePrivate *self) {
  return self->m_colorScheme;
}

//  writes the data member QGraphsTheme::ColorScheme
//      QGraphsThemePrivate::m_colorScheme
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate13m_colorScheme(
    QGraphsThemePrivate *self,
    QGraphsTheme::ColorScheme value) {
  self->m_colorScheme = value;
}

//  reads the data member QGraphsTheme::Theme QGraphsThemePrivate::m_theme
extern "C" Q_DECL_EXPORT
QGraphsTheme::Theme ritual_get_19QGraphsThemePrivate7m_theme(
    QGraphsThemePrivate *self) {
  return self->m_theme;
}

//  writes the data member QGraphsTheme::Theme QGraphsThemePrivate::m_theme
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate7m_theme(
    QGraphsThemePrivate *self,
    QGraphsTheme::Theme value) {
  self->m_theme = value;
}

//  reads the data member QGraphsTheme::ColorStyle
//      QGraphsThemePrivate::m_colorStyle
extern "C" Q_DECL_EXPORT
QGraphsTheme::ColorStyle ritual_get_19QGraphsThemePrivate12m_colorStyle(
    QGraphsThemePrivate *self) {
  return self->m_colorStyle;
}

//  writes the data member QGraphsTheme::ColorStyle
//      QGraphsThemePrivate::m_colorStyle
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate12m_colorStyle(
    QGraphsThemePrivate *self,
    QGraphsTheme::ColorStyle value) {
  self->m_colorStyle = value;
}

//  reads the data member QList<QObject *>
//      QGraphsThemePrivate::m_themeChildren
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_19QGraphsThemePrivate15m_themeChildren(
    QGraphsThemePrivate *self) {
  return &self->m_themeChildren;
}

//  writes the data member QList<QObject *>
//      QGraphsThemePrivate::m_themeChildren
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate15m_themeChildren(
    QGraphsThemePrivate *self,
    const QList<QObject *> *value) {
  self->m_themeChildren = *value;
}

//  reads the data member QColor
//      QGraphsThemePrivate::m_plotAreaBackgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QGraphsThemePrivate25m_plotAreaBackgroundColor(
    QGraphsThemePrivate *self) {
  return &self->m_plotAreaBackgroundColor;
}

//  writes the data member QColor
//      QGraphsThemePrivate::m_plotAreaBackgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate25m_plotAreaBackgroundColor(
    QGraphsThemePrivate *self,
    const QColor *value) {
  self->m_plotAreaBackgroundColor = *value;
}

//  reads the data member QColor
//      QGraphsThemePrivate::m_plotAreaBackgroundThemeColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QGraphsThemePrivate30m_plotAreaBackgroundThemeColor(
    QGraphsThemePrivate *self) {
  return &self->m_plotAreaBackgroundThemeColor;
}

//  writes the data member QColor
//      QGraphsThemePrivate::m_plotAreaBackgroundThemeColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate30m_plotAreaBackgroundThemeColor(
    QGraphsThemePrivate *self,
    const QColor *value) {
  self->m_plotAreaBackgroundThemeColor = *value;
}

//  reads the data member bool QGraphsThemePrivate::m_backgroundVisibility
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGraphsThemePrivate22m_backgroundVisibility(
    QGraphsThemePrivate *self) {
  return self->m_backgroundVisibility;
}

//  writes the data member bool QGraphsThemePrivate::m_backgroundVisibility
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate22m_backgroundVisibility(
    QGraphsThemePrivate *self,
    bool value) {
  self->m_backgroundVisibility = value;
}

//  reads the data member bool QGraphsThemePrivate::m_gridVisibility
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGraphsThemePrivate16m_gridVisibility(
    QGraphsThemePrivate *self) {
  return self->m_gridVisibility;
}

//  writes the data member bool QGraphsThemePrivate::m_gridVisibility
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate16m_gridVisibility(
    QGraphsThemePrivate *self,
    bool value) {
  self->m_gridVisibility = value;
}

//  reads the data member QColor QGraphsThemePrivate::m_backgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QGraphsThemePrivate17m_backgroundColor(
    QGraphsThemePrivate *self) {
  return &self->m_backgroundColor;
}

//  writes the data member QColor QGraphsThemePrivate::m_backgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate17m_backgroundColor(
    QGraphsThemePrivate *self,
    const QColor *value) {
  self->m_backgroundColor = *value;
}

//  reads the data member QColor QGraphsThemePrivate::m_backgroundThemeColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QGraphsThemePrivate22m_backgroundThemeColor(
    QGraphsThemePrivate *self) {
  return &self->m_backgroundThemeColor;
}

//  writes the data member QColor QGraphsThemePrivate::m_backgroundThemeColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate22m_backgroundThemeColor(
    QGraphsThemePrivate *self,
    const QColor *value) {
  self->m_backgroundThemeColor = *value;
}

//  reads the data member bool
//      QGraphsThemePrivate::m_plotAreaBackgroundVisibility
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGraphsThemePrivate30m_plotAreaBackgroundVisibility(
    QGraphsThemePrivate *self) {
  return self->m_plotAreaBackgroundVisibility;
}

//  writes the data member bool
//      QGraphsThemePrivate::m_plotAreaBackgroundVisibility
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate30m_plotAreaBackgroundVisibility(
    QGraphsThemePrivate *self,
    bool value) {
  self->m_plotAreaBackgroundVisibility = value;
}

//  reads the data member bool QGraphsThemePrivate::m_labelsVisibility
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGraphsThemePrivate18m_labelsVisibility(
    QGraphsThemePrivate *self) {
  return self->m_labelsVisibility;
}

//  writes the data member bool QGraphsThemePrivate::m_labelsVisibility
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate18m_labelsVisibility(
    QGraphsThemePrivate *self,
    bool value) {
  self->m_labelsVisibility = value;
}

//  reads the data member QColor QGraphsThemePrivate::m_labelBackgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QGraphsThemePrivate22m_labelBackgroundColor(
    QGraphsThemePrivate *self) {
  return &self->m_labelBackgroundColor;
}

//  writes the data member QColor QGraphsThemePrivate::m_labelBackgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate22m_labelBackgroundColor(
    QGraphsThemePrivate *self,
    const QColor *value) {
  self->m_labelBackgroundColor = *value;
}

//  reads the data member QColor
//      QGraphsThemePrivate::m_labelBackgroundThemeColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QGraphsThemePrivate27m_labelBackgroundThemeColor(
    QGraphsThemePrivate *self) {
  return &self->m_labelBackgroundThemeColor;
}

//  writes the data member QColor
//      QGraphsThemePrivate::m_labelBackgroundThemeColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate27m_labelBackgroundThemeColor(
    QGraphsThemePrivate *self,
    const QColor *value) {
  self->m_labelBackgroundThemeColor = *value;
}

//  reads the data member QColor QGraphsThemePrivate::m_labelTextColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QGraphsThemePrivate16m_labelTextColor(
    QGraphsThemePrivate *self) {
  return &self->m_labelTextColor;
}

//  writes the data member QColor QGraphsThemePrivate::m_labelTextColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate16m_labelTextColor(
    QGraphsThemePrivate *self,
    const QColor *value) {
  self->m_labelTextColor = *value;
}

//  reads the data member QColor QGraphsThemePrivate::m_labelTextThemeColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QGraphsThemePrivate21m_labelTextThemeColor(
    QGraphsThemePrivate *self) {
  return &self->m_labelTextThemeColor;
}

//  writes the data member QColor QGraphsThemePrivate::m_labelTextThemeColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate21m_labelTextThemeColor(
    QGraphsThemePrivate *self,
    const QColor *value) {
  self->m_labelTextThemeColor = *value;
}

//  reads the data member bool
//      QGraphsThemePrivate::m_labelBackgroundVisibility
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGraphsThemePrivate27m_labelBackgroundVisibility(
    QGraphsThemePrivate *self) {
  return self->m_labelBackgroundVisibility;
}

//  writes the data member bool
//      QGraphsThemePrivate::m_labelBackgroundVisibility
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate27m_labelBackgroundVisibility(
    QGraphsThemePrivate *self,
    bool value) {
  self->m_labelBackgroundVisibility = value;
}

//  reads the data member bool QGraphsThemePrivate::m_labelBorderVisibility
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGraphsThemePrivate23m_labelBorderVisibility(
    QGraphsThemePrivate *self) {
  return self->m_labelBorderVisibility;
}

//  writes the data member bool QGraphsThemePrivate::m_labelBorderVisibility
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate23m_labelBorderVisibility(
    QGraphsThemePrivate *self,
    bool value) {
  self->m_labelBorderVisibility = value;
}

//  reads the data member QColor QGraphsThemePrivate::m_singleHighlightColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QGraphsThemePrivate22m_singleHighlightColor(
    QGraphsThemePrivate *self) {
  return &self->m_singleHighlightColor;
}

//  writes the data member QColor QGraphsThemePrivate::m_singleHighlightColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate22m_singleHighlightColor(
    QGraphsThemePrivate *self,
    const QColor *value) {
  self->m_singleHighlightColor = *value;
}

//  reads the data member QColor
//      QGraphsThemePrivate::m_singleHighlightThemeColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QGraphsThemePrivate27m_singleHighlightThemeColor(
    QGraphsThemePrivate *self) {
  return &self->m_singleHighlightThemeColor;
}

//  writes the data member QColor
//      QGraphsThemePrivate::m_singleHighlightThemeColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate27m_singleHighlightThemeColor(
    QGraphsThemePrivate *self,
    const QColor *value) {
  self->m_singleHighlightThemeColor = *value;
}

//  reads the data member QColor QGraphsThemePrivate::m_multiHighlightColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QGraphsThemePrivate21m_multiHighlightColor(
    QGraphsThemePrivate *self) {
  return &self->m_multiHighlightColor;
}

//  writes the data member QColor QGraphsThemePrivate::m_multiHighlightColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate21m_multiHighlightColor(
    QGraphsThemePrivate *self,
    const QColor *value) {
  self->m_multiHighlightColor = *value;
}

//  reads the data member QColor
//      QGraphsThemePrivate::m_multiHighlightThemeColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QGraphsThemePrivate26m_multiHighlightThemeColor(
    QGraphsThemePrivate *self) {
  return &self->m_multiHighlightThemeColor;
}

//  writes the data member QColor
//      QGraphsThemePrivate::m_multiHighlightThemeColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate26m_multiHighlightThemeColor(
    QGraphsThemePrivate *self,
    const QColor *value) {
  self->m_multiHighlightThemeColor = *value;
}

//  reads the data member QLinearGradient
//      QGraphsThemePrivate::m_multiHighlightGradient
extern "C" Q_DECL_EXPORT
QLinearGradient *ritual_get_19QGraphsThemePrivate24m_multiHighlightGradient(
    QGraphsThemePrivate *self) {
  return &self->m_multiHighlightGradient;
}

//  writes the data member QLinearGradient
//      QGraphsThemePrivate::m_multiHighlightGradient
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate24m_multiHighlightGradient(
    QGraphsThemePrivate *self,
    const QLinearGradient *value) {
  self->m_multiHighlightGradient = *value;
}

//  reads the data member QLinearGradient
//      QGraphsThemePrivate::m_multiHighlightThemeGradient
extern "C" Q_DECL_EXPORT
QLinearGradient *ritual_get_19QGraphsThemePrivate29m_multiHighlightThemeGradient(
    QGraphsThemePrivate *self) {
  return &self->m_multiHighlightThemeGradient;
}

//  writes the data member QLinearGradient
//      QGraphsThemePrivate::m_multiHighlightThemeGradient
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate29m_multiHighlightThemeGradient(
    QGraphsThemePrivate *self,
    const QLinearGradient *value) {
  self->m_multiHighlightThemeGradient = *value;
}

//  reads the data member QLinearGradient
//      QGraphsThemePrivate::m_singleHighlightGradient
extern "C" Q_DECL_EXPORT
QLinearGradient *ritual_get_19QGraphsThemePrivate25m_singleHighlightGradient(
    QGraphsThemePrivate *self) {
  return &self->m_singleHighlightGradient;
}

//  writes the data member QLinearGradient
//      QGraphsThemePrivate::m_singleHighlightGradient
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate25m_singleHighlightGradient(
    QGraphsThemePrivate *self,
    const QLinearGradient *value) {
  self->m_singleHighlightGradient = *value;
}

//  reads the data member QLinearGradient
//      QGraphsThemePrivate::m_singleHighlightThemeGradient
extern "C" Q_DECL_EXPORT
QLinearGradient *ritual_get_19QGraphsThemePrivate30m_singleHighlightThemeGradient(
    QGraphsThemePrivate *self) {
  return &self->m_singleHighlightThemeGradient;
}

//  writes the data member QLinearGradient
//      QGraphsThemePrivate::m_singleHighlightThemeGradient
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate30m_singleHighlightThemeGradient(
    QGraphsThemePrivate *self,
    const QLinearGradient *value) {
  self->m_singleHighlightThemeGradient = *value;
}

//  reads the data member QFont QGraphsThemePrivate::m_labelFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_19QGraphsThemePrivate11m_labelFont(
    QGraphsThemePrivate *self) {
  return &self->m_labelFont;
}

//  writes the data member QFont QGraphsThemePrivate::m_labelFont
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate11m_labelFont(
    QGraphsThemePrivate *self,
    const QFont *value) {
  self->m_labelFont = *value;
}

//  reads the data member QList<QColor> QGraphsThemePrivate::m_seriesColors
extern "C" Q_DECL_EXPORT
QList<QColor> *ritual_get_19QGraphsThemePrivate14m_seriesColors(
    QGraphsThemePrivate *self) {
  return &self->m_seriesColors;
}

//  writes the data member QList<QColor> QGraphsThemePrivate::m_seriesColors
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate14m_seriesColors(
    QGraphsThemePrivate *self,
    const QList<QColor> *value) {
  self->m_seriesColors = *value;
}

//  reads the data member QList<QColor>
//      QGraphsThemePrivate::m_seriesThemeColors
extern "C" Q_DECL_EXPORT
QList<QColor> *ritual_get_19QGraphsThemePrivate19m_seriesThemeColors(
    QGraphsThemePrivate *self) {
  return &self->m_seriesThemeColors;
}

//  writes the data member QList<QColor>
//      QGraphsThemePrivate::m_seriesThemeColors
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate19m_seriesThemeColors(
    QGraphsThemePrivate *self,
    const QList<QColor> *value) {
  self->m_seriesThemeColors = *value;
}

//  reads the data member QList<QColor> QGraphsThemePrivate::m_borderColors
extern "C" Q_DECL_EXPORT
QList<QColor> *ritual_get_19QGraphsThemePrivate14m_borderColors(
    QGraphsThemePrivate *self) {
  return &self->m_borderColors;
}

//  writes the data member QList<QColor> QGraphsThemePrivate::m_borderColors
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate14m_borderColors(
    QGraphsThemePrivate *self,
    const QList<QColor> *value) {
  self->m_borderColors = *value;
}

//  reads the data member QList<QColor>
//      QGraphsThemePrivate::m_borderThemeColors
extern "C" Q_DECL_EXPORT
QList<QColor> *ritual_get_19QGraphsThemePrivate19m_borderThemeColors(
    QGraphsThemePrivate *self) {
  return &self->m_borderThemeColors;
}

//  writes the data member QList<QColor>
//      QGraphsThemePrivate::m_borderThemeColors
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate19m_borderThemeColors(
    QGraphsThemePrivate *self,
    const QList<QColor> *value) {
  self->m_borderThemeColors = *value;
}

//  reads the data member qreal QGraphsThemePrivate::m_borderWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_19QGraphsThemePrivate13m_borderWidth(
    QGraphsThemePrivate *self) {
  return self->m_borderWidth;
}

//  writes the data member qreal QGraphsThemePrivate::m_borderWidth
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate13m_borderWidth(
    QGraphsThemePrivate *self,
    qreal value) {
  self->m_borderWidth = value;
}

//  reads the data member QList<QLinearGradient>
//      QGraphsThemePrivate::m_seriesGradients
extern "C" Q_DECL_EXPORT
QList<QLinearGradient> *ritual_get_19QGraphsThemePrivate17m_seriesGradients(
    QGraphsThemePrivate *self) {
  return &self->m_seriesGradients;
}

//  writes the data member QList<QLinearGradient>
//      QGraphsThemePrivate::m_seriesGradients
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate17m_seriesGradients(
    QGraphsThemePrivate *self,
    const QList<QLinearGradient> *value) {
  self->m_seriesGradients = *value;
}

//  reads the data member QList<QLinearGradient>
//      QGraphsThemePrivate::m_seriesThemeGradients
extern "C" Q_DECL_EXPORT
QList<QLinearGradient> *ritual_get_19QGraphsThemePrivate22m_seriesThemeGradients(
    QGraphsThemePrivate *self) {
  return &self->m_seriesThemeGradients;
}

//  writes the data member QList<QLinearGradient>
//      QGraphsThemePrivate::m_seriesThemeGradients
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate22m_seriesThemeGradients(
    QGraphsThemePrivate *self,
    const QList<QLinearGradient> *value) {
  self->m_seriesThemeGradients = *value;
}

//  reads the data member QList<QQuickGraphsColor *>
//      QGraphsThemePrivate::m_colors
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsColor *> *ritual_get_19QGraphsThemePrivate8m_colors(
    QGraphsThemePrivate *self) {
  return &self->m_colors;
}

//  writes the data member QList<QQuickGraphsColor *>
//      QGraphsThemePrivate::m_colors
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate8m_colors(
    QGraphsThemePrivate *self,
    const QList<QQuickGraphsColor *> *value) {
  self->m_colors = *value;
}

//  reads the data member QList<QQuickGradient *>
//      QGraphsThemePrivate::m_gradients
extern "C" Q_DECL_EXPORT
QList<QQuickGradient *> *ritual_get_19QGraphsThemePrivate11m_gradients(
    QGraphsThemePrivate *self) {
  return &self->m_gradients;
}

//  writes the data member QList<QQuickGradient *>
//      QGraphsThemePrivate::m_gradients
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate11m_gradients(
    QGraphsThemePrivate *self,
    const QList<QQuickGradient *> *value) {
  self->m_gradients = *value;
}

//  reads the data member QQuickGradient *
//      QGraphsThemePrivate::m_singleHLQuickGradient
extern "C" Q_DECL_EXPORT
QQuickGradient *ritual_get_19QGraphsThemePrivate23m_singleHLQuickGradient(
    QGraphsThemePrivate *self) {
  return self->m_singleHLQuickGradient;
}

//  writes the data member QQuickGradient *
//      QGraphsThemePrivate::m_singleHLQuickGradient
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate23m_singleHLQuickGradient(
    QGraphsThemePrivate *self,
    QQuickGradient *value) {
  self->m_singleHLQuickGradient = value;
}

//  reads the data member QQuickGradient *
//      QGraphsThemePrivate::m_multiHLQuickGradient
extern "C" Q_DECL_EXPORT
QQuickGradient *ritual_get_19QGraphsThemePrivate22m_multiHLQuickGradient(
    QGraphsThemePrivate *self) {
  return self->m_multiHLQuickGradient;
}

//  writes the data member QQuickGradient *
//      QGraphsThemePrivate::m_multiHLQuickGradient
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate22m_multiHLQuickGradient(
    QGraphsThemePrivate *self,
    QQuickGradient *value) {
  self->m_multiHLQuickGradient = value;
}

//  reads the data member QFont QGraphsThemePrivate::m_axisXLabelFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_19QGraphsThemePrivate16m_axisXLabelFont(
    QGraphsThemePrivate *self) {
  return &self->m_axisXLabelFont;
}

//  writes the data member QFont QGraphsThemePrivate::m_axisXLabelFont
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate16m_axisXLabelFont(
    QGraphsThemePrivate *self,
    const QFont *value) {
  self->m_axisXLabelFont = *value;
}

//  reads the data member QFont QGraphsThemePrivate::m_axisYLabelFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_19QGraphsThemePrivate16m_axisYLabelFont(
    QGraphsThemePrivate *self) {
  return &self->m_axisYLabelFont;
}

//  writes the data member QFont QGraphsThemePrivate::m_axisYLabelFont
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate16m_axisYLabelFont(
    QGraphsThemePrivate *self,
    const QFont *value) {
  self->m_axisYLabelFont = *value;
}

//  reads the data member QFont QGraphsThemePrivate::m_axisZLabelFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_19QGraphsThemePrivate16m_axisZLabelFont(
    QGraphsThemePrivate *self) {
  return &self->m_axisZLabelFont;
}

//  writes the data member QFont QGraphsThemePrivate::m_axisZLabelFont
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate16m_axisZLabelFont(
    QGraphsThemePrivate *self,
    const QFont *value) {
  self->m_axisZLabelFont = *value;
}

//  reads the data member QGraphsLine QGraphsThemePrivate::m_grid
extern "C" Q_DECL_EXPORT
QGraphsLine *ritual_get_19QGraphsThemePrivate6m_grid(
    QGraphsThemePrivate *self) {
  return &self->m_grid;
}

//  writes the data member QGraphsLine QGraphsThemePrivate::m_grid
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate6m_grid(
    QGraphsThemePrivate *self,
    const QGraphsLine *value) {
  self->m_grid = *value;
}

//  reads the data member QGraphsLine QGraphsThemePrivate::m_axisX
extern "C" Q_DECL_EXPORT
QGraphsLine *ritual_get_19QGraphsThemePrivate7m_axisX(
    QGraphsThemePrivate *self) {
  return &self->m_axisX;
}

//  writes the data member QGraphsLine QGraphsThemePrivate::m_axisX
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate7m_axisX(
    QGraphsThemePrivate *self,
    const QGraphsLine *value) {
  self->m_axisX = *value;
}

//  reads the data member QGraphsLine QGraphsThemePrivate::m_axisY
extern "C" Q_DECL_EXPORT
QGraphsLine *ritual_get_19QGraphsThemePrivate7m_axisY(
    QGraphsThemePrivate *self) {
  return &self->m_axisY;
}

//  writes the data member QGraphsLine QGraphsThemePrivate::m_axisY
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate7m_axisY(
    QGraphsThemePrivate *self,
    const QGraphsLine *value) {
  self->m_axisY = *value;
}

//  reads the data member QGraphsLine QGraphsThemePrivate::m_axisZ
extern "C" Q_DECL_EXPORT
QGraphsLine *ritual_get_19QGraphsThemePrivate7m_axisZ(
    QGraphsThemePrivate *self) {
  return &self->m_axisZ;
}

//  writes the data member QGraphsLine QGraphsThemePrivate::m_axisZ
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate7m_axisZ(
    QGraphsThemePrivate *self,
    const QGraphsLine *value) {
  self->m_axisZ = *value;
}

//  reads the data member bool QGraphsThemePrivate::m_dummyColors
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGraphsThemePrivate13m_dummyColors(
    QGraphsThemePrivate *self) {
  return self->m_dummyColors;
}

//  writes the data member bool QGraphsThemePrivate::m_dummyColors
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate13m_dummyColors(
    QGraphsThemePrivate *self,
    bool value) {
  self->m_dummyColors = value;
}

//  reads the data member bool QGraphsThemePrivate::m_componentComplete
extern "C" Q_DECL_EXPORT
bool ritual_get_19QGraphsThemePrivate19m_componentComplete(
    QGraphsThemePrivate *self) {
  return self->m_componentComplete;
}

//  writes the data member bool QGraphsThemePrivate::m_componentComplete
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate19m_componentComplete(
    QGraphsThemePrivate *self,
    bool value) {
  self->m_componentComplete = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QGraphsCustomBitField
//      QGraphsThemePrivate::m_customBits
extern "C" Q_DECL_EXPORT
QGraphsThemePrivate::QGraphsCustomBitField *ritual_get_19QGraphsThemePrivate12m_customBits(
    QGraphsThemePrivate *self) {
  return &self->m_customBits;
}

//  writes the data member QGraphsCustomBitField
//      QGraphsThemePrivate::m_customBits
extern "C" Q_DECL_EXPORT
void ritual_set_19QGraphsThemePrivate12m_customBits(
    QGraphsThemePrivate *self,
    const QGraphsThemePrivate::QGraphsCustomBitField *value) {
  self->m_customBits = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQGraphsThemePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphsThemePrivate(
    QGraphsThemePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphsThemePrivate *>(self)->take(key, call);
}

//  the QMetaType of QGraphsThemePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphsThemePrivate() {
  return new QMetaType(QMetaType::fromType<QGraphsThemePrivate>());
}
