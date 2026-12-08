//  Written by dev_tooling.RitualGenerator from the records of QtQuickControl
//  s2FluentWinUI3/6.12.0/QtQuickControls2FluentWinUI3/private/qquickfluentwi
//  nui3theme_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQuickControls2FluentWinUI3/QtQuickControls2FluentWinUI3>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2FluentWinUI3/private/qquickfluentwinui3theme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpalette.h>

//  void QQuickFluentWinUI3Theme::initialize(QQuickTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickFluentWinUI3Theme10initializeEP11QQuickTheme(
    QQuickTheme *theme) {
  QQuickFluentWinUI3Theme::initialize(theme);
}

//  QPalette QQuickFluentWinUI3Theme::initializeDefaultPalette()
extern "C" Q_DECL_EXPORT
QPalette *ritual_ZN23QQuickFluentWinUI3Theme24initializeDefaultPaletteEv() {
  return new QPalette(QQuickFluentWinUI3Theme::initializeDefaultPalette());
}

//  QQuickFluentWinUI3Theme::~QQuickFluentWinUI3Theme()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickFluentWinUI3ThemeD1Ev(QQuickFluentWinUI3Theme *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickFluentWinUI3Theme::QQuickFluentWinUI3Theme()
extern "C" Q_DECL_EXPORT
QQuickFluentWinUI3Theme *ritual_ZN23QQuickFluentWinUI3ThemeC1Ev() {
  return new QQuickFluentWinUI3Theme();
}

//  QQuickFluentWinUI3Theme::QQuickFluentWinUI3Theme(const
//      QQuickFluentWinUI3Theme &other)
extern "C" Q_DECL_EXPORT
QQuickFluentWinUI3Theme *ritual_ZN23QQuickFluentWinUI3ThemeC1ERKS_(
    const QQuickFluentWinUI3Theme *other) {
  return new QQuickFluentWinUI3Theme(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickFluentWinUI3Theme, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickFluentWinUI3Theme() {
  return new QMetaType(QMetaType::fromType<QQuickFluentWinUI3Theme>());
}
