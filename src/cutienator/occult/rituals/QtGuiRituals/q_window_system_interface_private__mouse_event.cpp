//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QWindowSystemInterfacePrivate::MouseEvent::MouseEvent(QWindow *w, ulong
//      time, const QPointF &local, const QPointF &global, Qt::MouseButtons
//      state, Qt::KeyboardModifiers mods, Qt::MouseButton b, QEvent::Type
//      type, Qt::MouseEventSource src, bool frame, const QPointingDevice
//      *device, int evPtId)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::MouseEvent *ritual_ZN29QWindowSystemInterfacePrivate10MouseEventC1EP7QWindowmRK7QPointFS5_6QFlagsIN2Qt11MouseButtonEES6_INS7_16KeyboardModifierEES8_N6QEvent4TypeENS7_16MouseEventSourceEbPK15QPointingDevicei(
    QWindow *w,
    ulong time,
    const QPointF *local,
    const QPointF *global,
    int state,
    int mods,
    Qt::MouseButton b,
    QEvent::Type type,
    Qt::MouseEventSource src,
    bool frame,
    const QPointingDevice *device,
    int evPtId) {
  return new QWindowSystemInterfacePrivate::MouseEvent(
      w,
      time,
      *local,
      *global,
      QFlags<Qt::MouseButton>::fromInt(state),
      QFlags<Qt::KeyboardModifier>::fromInt(mods),
      b,
      type,
      src,
      frame,
      device,
      evPtId);
}

//  QWindowSystemInterfacePrivate::MouseEvent::~MouseEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate10MouseEventD1Ev(
    QWindowSystemInterfacePrivate::MouseEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::MouseEvent::MouseEvent(const
//      QWindowSystemInterfacePrivate::MouseEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::MouseEvent *ritual_ZN29QWindowSystemInterfacePrivate10MouseEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::MouseEvent *other) {
  return new QWindowSystemInterfacePrivate::MouseEvent(*other);
}

//  reads the data member QPointF
//      QWindowSystemInterfacePrivate::MouseEvent::localPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_29QWindowSystemInterfacePrivate10MouseEvent8localPos(
    QWindowSystemInterfacePrivate::MouseEvent *self) {
  return &self->localPos;
}

//  writes the data member QPointF
//      QWindowSystemInterfacePrivate::MouseEvent::localPos
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10MouseEvent8localPos(
    QWindowSystemInterfacePrivate::MouseEvent *self,
    const QPointF *value) {
  self->localPos = *value;
}

//  reads the data member QPointF
//      QWindowSystemInterfacePrivate::MouseEvent::globalPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_29QWindowSystemInterfacePrivate10MouseEvent9globalPos(
    QWindowSystemInterfacePrivate::MouseEvent *self) {
  return &self->globalPos;
}

//  writes the data member QPointF
//      QWindowSystemInterfacePrivate::MouseEvent::globalPos
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10MouseEvent9globalPos(
    QWindowSystemInterfacePrivate::MouseEvent *self,
    const QPointF *value) {
  self->globalPos = *value;
}

//  reads the data member Qt::MouseButtons
//      QWindowSystemInterfacePrivate::MouseEvent::buttons
extern "C" Q_DECL_EXPORT
int ritual_get_29QWindowSystemInterfacePrivate10MouseEvent7buttons(
    QWindowSystemInterfacePrivate::MouseEvent *self) {
  return static_cast<int>(self->buttons.toInt());
}

//  writes the data member Qt::MouseButtons
//      QWindowSystemInterfacePrivate::MouseEvent::buttons
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10MouseEvent7buttons(
    QWindowSystemInterfacePrivate::MouseEvent *self,
    int value) {
  self->buttons = QFlags<Qt::MouseButton>::fromInt(value);
}

//  reads the data member Qt::MouseEventSource
//      QWindowSystemInterfacePrivate::MouseEvent::source
extern "C" Q_DECL_EXPORT
Qt::MouseEventSource ritual_get_29QWindowSystemInterfacePrivate10MouseEvent6source(
    QWindowSystemInterfacePrivate::MouseEvent *self) {
  return self->source;
}

//  writes the data member Qt::MouseEventSource
//      QWindowSystemInterfacePrivate::MouseEvent::source
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10MouseEvent6source(
    QWindowSystemInterfacePrivate::MouseEvent *self,
    Qt::MouseEventSource value) {
  self->source = value;
}

//  reads the data member bool
//      QWindowSystemInterfacePrivate::MouseEvent::nonClientArea
extern "C" Q_DECL_EXPORT
bool ritual_get_29QWindowSystemInterfacePrivate10MouseEvent13nonClientArea(
    QWindowSystemInterfacePrivate::MouseEvent *self) {
  return self->nonClientArea;
}

//  writes the data member bool
//      QWindowSystemInterfacePrivate::MouseEvent::nonClientArea
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10MouseEvent13nonClientArea(
    QWindowSystemInterfacePrivate::MouseEvent *self,
    bool value) {
  self->nonClientArea = value;
}

//  reads the data member Qt::MouseButton
//      QWindowSystemInterfacePrivate::MouseEvent::button
extern "C" Q_DECL_EXPORT
Qt::MouseButton ritual_get_29QWindowSystemInterfacePrivate10MouseEvent6button(
    QWindowSystemInterfacePrivate::MouseEvent *self) {
  return self->button;
}

//  writes the data member Qt::MouseButton
//      QWindowSystemInterfacePrivate::MouseEvent::button
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10MouseEvent6button(
    QWindowSystemInterfacePrivate::MouseEvent *self,
    Qt::MouseButton value) {
  self->button = value;
}

//  reads the data member QEvent::Type
//      QWindowSystemInterfacePrivate::MouseEvent::buttonType
extern "C" Q_DECL_EXPORT
QEvent::Type ritual_get_29QWindowSystemInterfacePrivate10MouseEvent10buttonType(
    QWindowSystemInterfacePrivate::MouseEvent *self) {
  return self->buttonType;
}

//  writes the data member QEvent::Type
//      QWindowSystemInterfacePrivate::MouseEvent::buttonType
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10MouseEvent10buttonType(
    QWindowSystemInterfacePrivate::MouseEvent *self,
    QEvent::Type value) {
  self->buttonType = value;
}

//  reads the data member int
//      QWindowSystemInterfacePrivate::MouseEvent::eventPointId
extern "C" Q_DECL_EXPORT
int ritual_get_29QWindowSystemInterfacePrivate10MouseEvent12eventPointId(
    QWindowSystemInterfacePrivate::MouseEvent *self) {
  return self->eventPointId;
}

//  writes the data member int
//      QWindowSystemInterfacePrivate::MouseEvent::eventPointId
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10MouseEvent12eventPointId(
    QWindowSystemInterfacePrivate::MouseEvent *self,
    int value) {
  self->eventPointId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::MouseEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_MouseEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::MouseEvent>());
}
