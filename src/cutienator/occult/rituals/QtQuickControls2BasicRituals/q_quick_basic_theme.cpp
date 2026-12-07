//  Written by dev_tooling.RitualGenerator from the records of QtQuickControl
//  s2Basic/6.12.0/QtQuickControls2Basic/private/qquickbasictheme_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQuickControls2Basic/QtQuickControls2Basic>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2Basic/private/qquickbasictheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuickBasicTheme::initialize(QQuickTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickBasicTheme10initializeEP11QQuickTheme(
    QQuickTheme *theme) {
  QQuickBasicTheme::initialize(theme);
}

//  void QQuickBasicTheme::updateTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickBasicTheme11updateThemeEv() {
  QQuickBasicTheme::updateTheme();
}

//  QQuickBasicTheme::~QQuickBasicTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickBasicThemeD1Ev(QQuickBasicTheme *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickBasicTheme::QQuickBasicTheme()
extern "C" Q_DECL_EXPORT
QQuickBasicTheme *ritual_ZN16QQuickBasicThemeC1Ev() {
  return new QQuickBasicTheme();
}

//  QQuickBasicTheme::QQuickBasicTheme(const QQuickBasicTheme &other)
extern "C" Q_DECL_EXPORT
QQuickBasicTheme *ritual_ZN16QQuickBasicThemeC1ERKS_(
    const QQuickBasicTheme *other) {
  return new QQuickBasicTheme(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickBasicTheme, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickBasicTheme() {
  return new QMetaType(QMetaType::fromType<QQuickBasicTheme>());
}
