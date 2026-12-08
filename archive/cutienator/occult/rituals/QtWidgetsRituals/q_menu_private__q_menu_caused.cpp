//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qmenu_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(menu)
#if QT_CONFIG(menu)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qmenu_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

#if QT_CONFIG(menu)
#if QT_CONFIG(menu)

//  reads the data member QPointer<QWidget> QMenuPrivate::QMenuCaused::widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_12QMenuPrivate11QMenuCaused6widget(
    QMenuPrivate::QMenuCaused *self) {
  return (self->widget).data();
}

//  writes the data member QPointer<QWidget>
//      QMenuPrivate::QMenuCaused::widget
extern "C" Q_DECL_EXPORT
void ritual_set_12QMenuPrivate11QMenuCaused6widget(
    QMenuPrivate::QMenuCaused *self,
    QWidget *value) {
  self->widget = QPointer<QWidget>(value);
}

//  reads the data member QPointer<QAction> QMenuPrivate::QMenuCaused::action
extern "C" Q_DECL_EXPORT
QAction *ritual_get_12QMenuPrivate11QMenuCaused6action(
    QMenuPrivate::QMenuCaused *self) {
  return (self->action).data();
}

//  writes the data member QPointer<QAction>
//      QMenuPrivate::QMenuCaused::action
extern "C" Q_DECL_EXPORT
void ritual_set_12QMenuPrivate11QMenuCaused6action(
    QMenuPrivate::QMenuCaused *self,
    QAction *value) {
  self->action = QPointer<QAction>(value);
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(menu)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(menu)
#if QT_CONFIG(menu)

//  the QMetaType of QMenuPrivate::QMenuCaused, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMenuPrivate_QMenuCaused() {
  return new QMetaType(QMetaType::fromType<QMenuPrivate::QMenuCaused>());
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(menu)
