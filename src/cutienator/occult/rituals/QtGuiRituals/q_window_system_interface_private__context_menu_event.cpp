//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_CONTEXTMENU)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QWindowSystemInterfacePrivate::ContextMenuEvent::ContextMenuEvent(QWindow
//      *w, bool mouseTriggered, const QPoint &pos, const QPoint &globalPos,
//      Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ContextMenuEvent *ritual_ZN29QWindowSystemInterfacePrivate16ContextMenuEventC1EP7QWindowbRK6QPointS5_6QFlagsIN2Qt16KeyboardModifierEE(
    QWindow *w,
    bool mouseTriggered,
    const QPoint *pos,
    const QPoint *globalPos,
    int modifiers) {
  return new QWindowSystemInterfacePrivate::ContextMenuEvent(
      w,
      mouseTriggered,
      *pos,
      *globalPos,
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers));
}

//  QWindowSystemInterfacePrivate::ContextMenuEvent::~ContextMenuEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate16ContextMenuEventD1Ev(
    QWindowSystemInterfacePrivate::ContextMenuEvent *self) {
  delete self;
}

#endif  // !defined(QT_NO_CONTEXTMENU)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_CONTEXTMENU)

//  QWindowSystemInterfacePrivate::ContextMenuEvent::ContextMenuEvent(const
//      QWindowSystemInterfacePrivate::ContextMenuEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ContextMenuEvent *ritual_ZN29QWindowSystemInterfacePrivate16ContextMenuEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::ContextMenuEvent *other) {
  return new QWindowSystemInterfacePrivate::ContextMenuEvent(*other);
}

//  reads the data member bool
//      QWindowSystemInterfacePrivate::ContextMenuEvent::mouseTriggered
extern "C" Q_DECL_EXPORT
bool ritual_get_29QWindowSystemInterfacePrivate16ContextMenuEvent14mouseTriggered(
    QWindowSystemInterfacePrivate::ContextMenuEvent *self) {
  return self->mouseTriggered;
}

//  writes the data member bool
//      QWindowSystemInterfacePrivate::ContextMenuEvent::mouseTriggered
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate16ContextMenuEvent14mouseTriggered(
    QWindowSystemInterfacePrivate::ContextMenuEvent *self,
    bool value) {
  self->mouseTriggered = value;
}

//  reads the data member QPoint
//      QWindowSystemInterfacePrivate::ContextMenuEvent::pos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_29QWindowSystemInterfacePrivate16ContextMenuEvent3pos(
    QWindowSystemInterfacePrivate::ContextMenuEvent *self) {
  return &self->pos;
}

//  writes the data member QPoint
//      QWindowSystemInterfacePrivate::ContextMenuEvent::pos
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate16ContextMenuEvent3pos(
    QWindowSystemInterfacePrivate::ContextMenuEvent *self,
    const QPoint *value) {
  self->pos = *value;
}

//  reads the data member QPoint
//      QWindowSystemInterfacePrivate::ContextMenuEvent::globalPos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_29QWindowSystemInterfacePrivate16ContextMenuEvent9globalPos(
    QWindowSystemInterfacePrivate::ContextMenuEvent *self) {
  return &self->globalPos;
}

//  writes the data member QPoint
//      QWindowSystemInterfacePrivate::ContextMenuEvent::globalPos
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate16ContextMenuEvent9globalPos(
    QWindowSystemInterfacePrivate::ContextMenuEvent *self,
    const QPoint *value) {
  self->globalPos = *value;
}

//  reads the data member Qt::KeyboardModifiers
//      QWindowSystemInterfacePrivate::ContextMenuEvent::modifiers
extern "C" Q_DECL_EXPORT
int ritual_get_29QWindowSystemInterfacePrivate16ContextMenuEvent9modifiers(
    QWindowSystemInterfacePrivate::ContextMenuEvent *self) {
  return static_cast<int>(self->modifiers.toInt());
}

//  writes the data member Qt::KeyboardModifiers
//      QWindowSystemInterfacePrivate::ContextMenuEvent::modifiers
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate16ContextMenuEvent9modifiers(
    QWindowSystemInterfacePrivate::ContextMenuEvent *self,
    int value) {
  self->modifiers = QFlags<Qt::KeyboardModifier>::fromInt(value);
}

#endif  // !defined(QT_NO_CONTEXTMENU)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>

#if !defined(QT_NO_CONTEXTMENU)

//  reads the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::ContextMenuEvent::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_29QWindowSystemInterfacePrivate16ContextMenuEvent6window(
    QWindowSystemInterfacePrivate::ContextMenuEvent *self) {
  return (self->window).data();
}

//  writes the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::ContextMenuEvent::window
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate16ContextMenuEvent6window(
    QWindowSystemInterfacePrivate::ContextMenuEvent *self,
    QWindow *value) {
  self->window = QPointer<QWindow>(value);
}

#endif  // !defined(QT_NO_CONTEXTMENU)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_CONTEXTMENU)

//  the QMetaType of QWindowSystemInterfacePrivate::ContextMenuEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_ContextMenuEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::ContextMenuEvent>());
}

#endif  // !defined(QT_NO_CONTEXTMENU)
