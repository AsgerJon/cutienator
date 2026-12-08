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

//  QMenuPrivate::DelayState::DelayState()
extern "C" Q_DECL_EXPORT
QMenuPrivate::DelayState *ritual_ZN12QMenuPrivate10DelayStateC1Ev() {
  return new QMenuPrivate::DelayState();
}

//  void QMenuPrivate::DelayState::initialize(QMenu *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QMenuPrivate10DelayState10initializeEP5QMenu(
    QMenuPrivate::DelayState *self,
    QMenu *parent) {
  self->initialize(parent);
}

//  void QMenuPrivate::DelayState::start(int timeout, QAction *toStartAction)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QMenuPrivate10DelayState5startEiP7QAction(
    QMenuPrivate::DelayState *self,
    int timeout,
    QAction *toStartAction) {
  self->start(timeout, toStartAction);
}

//  void QMenuPrivate::DelayState::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QMenuPrivate10DelayState4stopEv(
    QMenuPrivate::DelayState *self) {
  self->stop();
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(menu)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(menu)
#if QT_CONFIG(menu)

//  reads the data member QMenu * QMenuPrivate::DelayState::parent
extern "C" Q_DECL_EXPORT
QMenu *ritual_get_12QMenuPrivate10DelayState6parent(
    QMenuPrivate::DelayState *self) {
  return self->parent;
}

//  writes the data member QMenu * QMenuPrivate::DelayState::parent
extern "C" Q_DECL_EXPORT
void ritual_set_12QMenuPrivate10DelayState6parent(
    QMenuPrivate::DelayState *self,
    QMenu *value) {
  self->parent = value;
}

//  reads the data member QAction * QMenuPrivate::DelayState::action
extern "C" Q_DECL_EXPORT
QAction *ritual_get_12QMenuPrivate10DelayState6action(
    QMenuPrivate::DelayState *self) {
  return self->action;
}

//  writes the data member QAction * QMenuPrivate::DelayState::action
extern "C" Q_DECL_EXPORT
void ritual_set_12QMenuPrivate10DelayState6action(
    QMenuPrivate::DelayState *self,
    QAction *value) {
  self->action = value;
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(menu)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(menu)
#if QT_CONFIG(menu)

//  the QMetaType of QMenuPrivate::DelayState, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMenuPrivate_DelayState() {
  return new QMetaType(QMetaType::fromType<QMenuPrivate::DelayState>());
}

#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(menu)
