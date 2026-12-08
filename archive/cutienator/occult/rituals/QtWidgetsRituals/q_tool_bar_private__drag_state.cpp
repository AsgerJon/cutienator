//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qtoolbar_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qtoolbar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QToolBarPrivate::DragState::~DragState()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QToolBarPrivate9DragStateD1Ev(
    QToolBarPrivate::DragState *self) {
  delete self;
}

#endif  // QT_CONFIG(toolbar)
#endif  // QT_CONFIG(toolbar)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
#include <QtCore/qpoint.h>

//  QToolBarPrivate::DragState::DragState()
extern "C" Q_DECL_EXPORT
QToolBarPrivate::DragState *ritual_ZN15QToolBarPrivate9DragStateC1Ev() {
  return new QToolBarPrivate::DragState();
}

//  QToolBarPrivate::DragState::DragState(const QToolBarPrivate::DragState
//      &other)
extern "C" Q_DECL_EXPORT
QToolBarPrivate::DragState *ritual_ZN15QToolBarPrivate9DragStateC1ERKS0_(
    const QToolBarPrivate::DragState *other) {
  return new QToolBarPrivate::DragState(*other);
}

//  reads the data member QPoint QToolBarPrivate::DragState::pressPos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_15QToolBarPrivate9DragState8pressPos(
    QToolBarPrivate::DragState *self) {
  return &self->pressPos;
}

//  writes the data member QPoint QToolBarPrivate::DragState::pressPos
extern "C" Q_DECL_EXPORT
void ritual_set_15QToolBarPrivate9DragState8pressPos(
    QToolBarPrivate::DragState *self,
    const QPoint *value) {
  self->pressPos = *value;
}

//  reads the data member bool QToolBarPrivate::DragState::dragging
extern "C" Q_DECL_EXPORT
bool ritual_get_15QToolBarPrivate9DragState8dragging(
    QToolBarPrivate::DragState *self) {
  return self->dragging;
}

//  writes the data member bool QToolBarPrivate::DragState::dragging
extern "C" Q_DECL_EXPORT
void ritual_set_15QToolBarPrivate9DragState8dragging(
    QToolBarPrivate::DragState *self,
    bool value) {
  self->dragging = value;
}

//  reads the data member bool QToolBarPrivate::DragState::moving
extern "C" Q_DECL_EXPORT
bool ritual_get_15QToolBarPrivate9DragState6moving(
    QToolBarPrivate::DragState *self) {
  return self->moving;
}

//  writes the data member bool QToolBarPrivate::DragState::moving
extern "C" Q_DECL_EXPORT
void ritual_set_15QToolBarPrivate9DragState6moving(
    QToolBarPrivate::DragState *self,
    bool value) {
  self->moving = value;
}

//  reads the data member QLayoutItem *
//      QToolBarPrivate::DragState::widgetItem
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_get_15QToolBarPrivate9DragState10widgetItem(
    QToolBarPrivate::DragState *self) {
  return self->widgetItem;
}

//  writes the data member QLayoutItem *
//      QToolBarPrivate::DragState::widgetItem
extern "C" Q_DECL_EXPORT
void ritual_set_15QToolBarPrivate9DragState10widgetItem(
    QToolBarPrivate::DragState *self,
    QLayoutItem *value) {
  self->widgetItem = value;
}

#endif  // QT_CONFIG(toolbar)
#endif  // QT_CONFIG(toolbar)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)

//  the QMetaType of QToolBarPrivate::DragState, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QToolBarPrivate_DragState() {
  return new QMetaType(QMetaType::fromType<QToolBarPrivate::DragState>());
}

#endif  // QT_CONFIG(toolbar)
#endif  // QT_CONFIG(toolbar)
