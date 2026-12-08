//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qdockwidget_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qdockwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QDockWidgetPrivate::DragState::DragState()
extern "C" Q_DECL_EXPORT
QDockWidgetPrivate::DragState *ritual_ZN18QDockWidgetPrivate9DragStateC1Ev() {
  return new QDockWidgetPrivate::DragState();
}

//  reads the data member QPoint QDockWidgetPrivate::DragState::pressPos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18QDockWidgetPrivate9DragState8pressPos(
    QDockWidgetPrivate::DragState *self) {
  return &self->pressPos;
}

//  writes the data member QPoint QDockWidgetPrivate::DragState::pressPos
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate9DragState8pressPos(
    QDockWidgetPrivate::DragState *self,
    const QPoint *value) {
  self->pressPos = *value;
}

//  reads the data member QPoint
//      QDockWidgetPrivate::DragState::globalPressPos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18QDockWidgetPrivate9DragState14globalPressPos(
    QDockWidgetPrivate::DragState *self) {
  return &self->globalPressPos;
}

//  writes the data member QPoint
//      QDockWidgetPrivate::DragState::globalPressPos
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate9DragState14globalPressPos(
    QDockWidgetPrivate::DragState *self,
    const QPoint *value) {
  self->globalPressPos = *value;
}

//  reads the data member QPoint
//      QDockWidgetPrivate::DragState::widgetInitialPos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18QDockWidgetPrivate9DragState16widgetInitialPos(
    QDockWidgetPrivate::DragState *self) {
  return &self->widgetInitialPos;
}

//  writes the data member QPoint
//      QDockWidgetPrivate::DragState::widgetInitialPos
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate9DragState16widgetInitialPos(
    QDockWidgetPrivate::DragState *self,
    const QPoint *value) {
  self->widgetInitialPos = *value;
}

//  reads the data member bool QDockWidgetPrivate::DragState::dragging
extern "C" Q_DECL_EXPORT
bool ritual_get_18QDockWidgetPrivate9DragState8dragging(
    QDockWidgetPrivate::DragState *self) {
  return self->dragging;
}

//  writes the data member bool QDockWidgetPrivate::DragState::dragging
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate9DragState8dragging(
    QDockWidgetPrivate::DragState *self,
    bool value) {
  self->dragging = value;
}

//  reads the data member QLayoutItem *
//      QDockWidgetPrivate::DragState::widgetItem
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_get_18QDockWidgetPrivate9DragState10widgetItem(
    QDockWidgetPrivate::DragState *self) {
  return self->widgetItem;
}

//  writes the data member QLayoutItem *
//      QDockWidgetPrivate::DragState::widgetItem
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate9DragState10widgetItem(
    QDockWidgetPrivate::DragState *self,
    QLayoutItem *value) {
  self->widgetItem = value;
}

//  reads the data member bool QDockWidgetPrivate::DragState::ownWidgetItem
extern "C" Q_DECL_EXPORT
bool ritual_get_18QDockWidgetPrivate9DragState13ownWidgetItem(
    QDockWidgetPrivate::DragState *self) {
  return self->ownWidgetItem;
}

//  writes the data member bool QDockWidgetPrivate::DragState::ownWidgetItem
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate9DragState13ownWidgetItem(
    QDockWidgetPrivate::DragState *self,
    bool value) {
  self->ownWidgetItem = value;
}

//  reads the data member bool QDockWidgetPrivate::DragState::nca
extern "C" Q_DECL_EXPORT
bool ritual_get_18QDockWidgetPrivate9DragState3nca(
    QDockWidgetPrivate::DragState *self) {
  return self->nca;
}

//  writes the data member bool QDockWidgetPrivate::DragState::nca
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate9DragState3nca(
    QDockWidgetPrivate::DragState *self,
    bool value) {
  self->nca = value;
}

//  reads the data member bool QDockWidgetPrivate::DragState::ctrlDrag
extern "C" Q_DECL_EXPORT
bool ritual_get_18QDockWidgetPrivate9DragState8ctrlDrag(
    QDockWidgetPrivate::DragState *self) {
  return self->ctrlDrag;
}

//  writes the data member bool QDockWidgetPrivate::DragState::ctrlDrag
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate9DragState8ctrlDrag(
    QDockWidgetPrivate::DragState *self,
    bool value) {
  self->ctrlDrag = value;
}

#endif  // QT_CONFIG(dockwidget)
#endif  // QT_CONFIG(dockwidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)

//  QDockWidgetPrivate::DragState::~DragState()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDockWidgetPrivate9DragStateD1Ev(
    QDockWidgetPrivate::DragState *self) {
  delete self;
}

#endif  // QT_CONFIG(dockwidget)
#endif  // QT_CONFIG(dockwidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)

//  the QMetaType of QDockWidgetPrivate::DragState, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDockWidgetPrivate_DragState() {
  return new QMetaType(QMetaType::fromType<QDockWidgetPrivate::DragState>());
}

#endif  // QT_CONFIG(dockwidget)
#endif  // QT_CONFIG(dockwidget)
