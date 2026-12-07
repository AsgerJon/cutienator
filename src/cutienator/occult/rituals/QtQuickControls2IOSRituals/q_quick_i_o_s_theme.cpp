//  Written by hand on 2026-11-25 from
//  QtQuickControls2IOS/6.12.0/QtQuickControls2IOS/private/
//  qquickiostheme_p.h, Qt 6.12.0, from Qt's source. Kept as it is
//  when the generator runs again.
//  Qt builds this part only with its feature 'quickcontrols2-ios',
//  for macOS and iOS. The class line has no export macro, but its one
//  function, 'initialize', carries Q_QUICKCONTROLS2IOS_EXPORT itself,
//  so Qt's library offers it by name.
//  Not written: nothing; the class has no other function.
#include <QtCore/qglobal.h>
#include <QtQuickControls2/private/qtquickcontrols2-config_p.h>
#if QT_CONFIG(quickcontrols2_ios)
#include <QtQuickControls2IOS/qtquickcontrols2iosexports.h>
#include <QtQuickControls2IOS/private/qquickiostheme_p.h>

//  void QQuickIOSTheme::initialize(QQuickTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickIOSTheme10initializeEP11QQuickTheme(
    QQuickTheme *theme) {
  QQuickIOSTheme::initialize(theme);
}

#endif  // QT_CONFIG(quickcontrols2_ios)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quickcontrols2_ios)
#include <QtQuickControls2IOS/QtQuickControls2IOS>

//  QQuickIOSTheme::QQuickIOSTheme()
extern "C" Q_DECL_EXPORT
QQuickIOSTheme *ritual_ZN14QQuickIOSThemeC1Ev() {
  return new QQuickIOSTheme();
}

//  QQuickIOSTheme::QQuickIOSTheme(const QQuickIOSTheme &other)
extern "C" Q_DECL_EXPORT
QQuickIOSTheme *ritual_ZN14QQuickIOSThemeC1ERKS_(
    const QQuickIOSTheme *other) {
  return new QQuickIOSTheme(*other);
}

#endif  // QT_CONFIG(quickcontrols2_ios)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(quickcontrols2_ios)

//  QQuickIOSTheme::~QQuickIOSTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickIOSThemeD1Ev(QQuickIOSTheme *self) {
  delete self;
}

#endif  // QT_CONFIG(quickcontrols2_ios)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickIOSTheme, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickIOSTheme() {
  return new QMetaType(QMetaType::fromType<QQuickIOSTheme>());
}
