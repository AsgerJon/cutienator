//  Written by dev_tooling.RitualGenerator from the records of QtQuickControl
//  s2Universal/6.12.0/QtQuickControls2Universal/private/qquickuniversaltheme
//  _p.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQuickControls2Universal/QtQuickControls2Universal>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2Universal/private/qquickuniversaltheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuickUniversalTheme::initialize(QQuickTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickUniversalTheme10initializeEP11QQuickTheme(
    QQuickTheme *theme) {
  QQuickUniversalTheme::initialize(theme);
}

//  void QQuickUniversalTheme::registerSystemStyle(QQuickUniversalStyle
//      *style)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickUniversalTheme19registerSystemStyleEP20QQuickUniversalStyle(
    QQuickUniversalStyle *style) {
  QQuickUniversalTheme::registerSystemStyle(style);
}

//  void QQuickUniversalTheme::unregisterSystemStyle(QQuickUniversalStyle
//      *style)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickUniversalTheme21unregisterSystemStyleEP20QQuickUniversalStyle(
    QQuickUniversalStyle *style) {
  QQuickUniversalTheme::unregisterSystemStyle(style);
}

//  void QQuickUniversalTheme::updateTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickUniversalTheme11updateThemeEv() {
  QQuickUniversalTheme::updateTheme();
}

//  QQuickUniversalTheme::~QQuickUniversalTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickUniversalThemeD1Ev(QQuickUniversalTheme *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickUniversalTheme::QQuickUniversalTheme()
extern "C" Q_DECL_EXPORT
QQuickUniversalTheme *ritual_ZN20QQuickUniversalThemeC1Ev() {
  return new QQuickUniversalTheme();
}

//  QQuickUniversalTheme::QQuickUniversalTheme(const QQuickUniversalTheme
//      &other)
extern "C" Q_DECL_EXPORT
QQuickUniversalTheme *ritual_ZN20QQuickUniversalThemeC1ERKS_(
    const QQuickUniversalTheme *other) {
  return new QQuickUniversalTheme(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickUniversalTheme, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickUniversalTheme() {
  return new QMetaType(QMetaType::fromType<QQuickUniversalTheme>());
}
