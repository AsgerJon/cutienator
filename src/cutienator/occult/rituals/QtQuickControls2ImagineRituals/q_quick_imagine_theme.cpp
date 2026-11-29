//  Written by dev_tooling.RitualGenerator from the records of QtQuickControl
//  s2Imagine/6.12.0/QtQuickControls2Imagine/private/qquickimaginetheme_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQuickControls2Imagine/QtQuickControls2Imagine>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2Imagine/6.12.0/QtQuickControls2Imagine/private/qquickimaginetheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuickImagineTheme::initialize(QQuickTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickImagineTheme10initializeEP11QQuickTheme(
    QQuickTheme *theme) {
  QQuickImagineTheme::initialize(theme);
}

//  QQuickImagineTheme::~QQuickImagineTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickImagineThemeD1Ev(QQuickImagineTheme *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickImagineTheme::QQuickImagineTheme()
extern "C" Q_DECL_EXPORT
QQuickImagineTheme *ritual_ZN18QQuickImagineThemeC1Ev() {
  return new QQuickImagineTheme();
}

//  QQuickImagineTheme::QQuickImagineTheme(const QQuickImagineTheme &other)
extern "C" Q_DECL_EXPORT
QQuickImagineTheme *ritual_ZN18QQuickImagineThemeC1ERKS_(
    const QQuickImagineTheme *other) {
  return new QQuickImagineTheme(*other);
}
