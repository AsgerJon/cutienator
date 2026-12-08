//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qthread_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qthread_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPostEvent::QPostEvent()
extern "C" Q_DECL_EXPORT
QPostEvent *ritual_ZN10QPostEventC1Ev() {
  return new QPostEvent();
}

//  QPostEvent::QPostEvent(QObject *r, QEvent *e, int p)
extern "C" Q_DECL_EXPORT
QPostEvent *ritual_ZN10QPostEventC1EP7QObjectP6QEventi(
    QObject *r,
    QEvent *e,
    int p) {
  return new QPostEvent(r, e, p);
}

//  QPostEvent::~QPostEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPostEventD1Ev(QPostEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPostEvent::QPostEvent(const QPostEvent &other)
extern "C" Q_DECL_EXPORT
QPostEvent *ritual_ZN10QPostEventC1ERKS_(const QPostEvent *other) {
  return new QPostEvent(*other);
}

//  reads the data member QObject * QPostEvent::receiver
extern "C" Q_DECL_EXPORT
QObject *ritual_get_10QPostEvent8receiver(QPostEvent *self) {
  return self->receiver;
}

//  writes the data member QObject * QPostEvent::receiver
extern "C" Q_DECL_EXPORT
void ritual_set_10QPostEvent8receiver(QPostEvent *self, QObject *value) {
  self->receiver = value;
}

//  reads the data member QEvent * QPostEvent::event
extern "C" Q_DECL_EXPORT
QEvent *ritual_get_10QPostEvent5event(QPostEvent *self) {
  return self->event;
}

//  writes the data member QEvent * QPostEvent::event
extern "C" Q_DECL_EXPORT
void ritual_set_10QPostEvent5event(QPostEvent *self, QEvent *value) {
  self->event = value;
}

//  reads the data member int QPostEvent::priority
extern "C" Q_DECL_EXPORT
int ritual_get_10QPostEvent8priority(QPostEvent *self) {
  return self->priority;
}

//  writes the data member int QPostEvent::priority
extern "C" Q_DECL_EXPORT
void ritual_set_10QPostEvent8priority(QPostEvent *self, int value) {
  self->priority = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPostEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPostEvent() {
  return new QMetaType(QMetaType::fromType<QPostEvent>());
}
