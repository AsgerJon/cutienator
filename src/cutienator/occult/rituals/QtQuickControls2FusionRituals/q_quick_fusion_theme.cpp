//  Written by dev_tooling.RitualGenerator from the records of QtQuickControl
//  s2Fusion/6.12.0/QtQuickControls2Fusion/private/qquickfusiontheme_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQuickControls2Fusion/QtQuickControls2Fusion>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2Fusion/private/qquickfusiontheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuickFusionTheme::initialize(QQuickTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickFusionTheme10initializeEP11QQuickTheme(
    QQuickTheme *theme) {
  QQuickFusionTheme::initialize(theme);
}

//  QQuickFusionTheme::~QQuickFusionTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickFusionThemeD1Ev(QQuickFusionTheme *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickFusionTheme::QQuickFusionTheme()
extern "C" Q_DECL_EXPORT
QQuickFusionTheme *ritual_ZN17QQuickFusionThemeC1Ev() {
  return new QQuickFusionTheme();
}

//  QQuickFusionTheme::QQuickFusionTheme(const QQuickFusionTheme &other)
extern "C" Q_DECL_EXPORT
QQuickFusionTheme *ritual_ZN17QQuickFusionThemeC1ERKS_(
    const QQuickFusionTheme *other) {
  return new QQuickFusionTheme(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickFusionTheme, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickFusionTheme() {
  return new QMetaType(QMetaType::fromType<QQuickFusionTheme>());
}
