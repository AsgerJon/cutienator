//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qmenu_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(menu)
#if QT_CONFIG(menu)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qmenu_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMenuPrivate::QMenuCaused::~QMenuCaused()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QMenuPrivate11QMenuCausedD1Ev(
    QMenuPrivate::QMenuCaused *self) {
  delete self;
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(menu)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(menu)
#if QT_CONFIG(menu)

//  QMenuPrivate::QMenuCaused::QMenuCaused()
extern "C" Q_DECL_EXPORT
QMenuPrivate::QMenuCaused *ritual_ZN12QMenuPrivate11QMenuCausedC1Ev() {
  return new QMenuPrivate::QMenuCaused();
}

//  QMenuPrivate::QMenuCaused::QMenuCaused(const QMenuPrivate::QMenuCaused
//      &other)
extern "C" Q_DECL_EXPORT
QMenuPrivate::QMenuCaused *ritual_ZN12QMenuPrivate11QMenuCausedC1ERKS0_(
    const QMenuPrivate::QMenuCaused *other) {
  return new QMenuPrivate::QMenuCaused(*other);
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(menu)
