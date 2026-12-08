//  Written by dev_tooling.RitualGenerator from the records of QtQuickControl
//  s2Material/6.12.0/QtQuickControls2Material/private/qquickmaterialtheme_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQuickControls2Material/QtQuickControls2Material>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2Material/private/qquickmaterialtheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuickMaterialTheme::initialize(QQuickTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickMaterialTheme10initializeEP11QQuickTheme(
    QQuickTheme *theme) {
  QQuickMaterialTheme::initialize(theme);
}

//  void QQuickMaterialTheme::registerSystemStyle(QQuickMaterialStyle *style)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickMaterialTheme19registerSystemStyleEP19QQuickMaterialStyle(
    QQuickMaterialStyle *style) {
  QQuickMaterialTheme::registerSystemStyle(style);
}

//  void QQuickMaterialTheme::unregisterSystemStyle(QQuickMaterialStyle
//      *style)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickMaterialTheme21unregisterSystemStyleEP19QQuickMaterialStyle(
    QQuickMaterialStyle *style) {
  QQuickMaterialTheme::unregisterSystemStyle(style);
}

//  void QQuickMaterialTheme::updateTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickMaterialTheme11updateThemeEv() {
  QQuickMaterialTheme::updateTheme();
}

//  QQuickMaterialTheme::~QQuickMaterialTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickMaterialThemeD1Ev(QQuickMaterialTheme *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickMaterialTheme::QQuickMaterialTheme()
extern "C" Q_DECL_EXPORT
QQuickMaterialTheme *ritual_ZN19QQuickMaterialThemeC1Ev() {
  return new QQuickMaterialTheme();
}

//  QQuickMaterialTheme::QQuickMaterialTheme(const QQuickMaterialTheme
//      &other)
extern "C" Q_DECL_EXPORT
QQuickMaterialTheme *ritual_ZN19QQuickMaterialThemeC1ERKS_(
    const QQuickMaterialTheme *other) {
  return new QQuickMaterialTheme(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickMaterialTheme, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickMaterialTheme() {
  return new QMetaType(QMetaType::fromType<QQuickMaterialTheme>());
}
