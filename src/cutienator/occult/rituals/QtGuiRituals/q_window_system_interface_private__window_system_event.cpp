//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::WindowSystemEvent::WindowSystemEvent(Event
//      Type t)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::WindowSystemEvent *ritual_ZN29QWindowSystemInterfacePrivate17WindowSystemEventC1ENS_9EventTypeE(
    QWindowSystemInterfacePrivate::EventType t) {
  return new QWindowSystemInterfacePrivate::WindowSystemEvent(t);
}

//  QWindowSystemInterfacePrivate::WindowSystemEvent::~WindowSystemEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate17WindowSystemEventD1Ev(
    QWindowSystemInterfacePrivate::WindowSystemEvent *self) {
  delete self;
}

//  bool QWindowSystemInterfacePrivate::WindowSystemEvent::synthetic() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QWindowSystemInterfacePrivate17WindowSystemEvent9syntheticEv(
    const QWindowSystemInterfacePrivate::WindowSystemEvent *self) {
  return self->synthetic();
}

//  bool QWindowSystemInterfacePrivate::WindowSystemEvent::nullWindow() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QWindowSystemInterfacePrivate17WindowSystemEvent10nullWindowEv(
    const QWindowSystemInterfacePrivate::WindowSystemEvent *self) {
  return self->nullWindow();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QWindowSystemInterfacePrivate::WindowSystemEvent::WindowSystemEvent(const
//      QWindowSystemInterfacePrivate::WindowSystemEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::WindowSystemEvent *ritual_ZN29QWindowSystemInterfacePrivate17WindowSystemEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::WindowSystemEvent *other) {
  return new QWindowSystemInterfacePrivate::WindowSystemEvent(*other);
}

//  reads the data member EventType
//      QWindowSystemInterfacePrivate::WindowSystemEvent::type
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::EventType ritual_get_29QWindowSystemInterfacePrivate17WindowSystemEvent4type(
    QWindowSystemInterfacePrivate::WindowSystemEvent *self) {
  return self->type;
}

//  writes the data member EventType
//      QWindowSystemInterfacePrivate::WindowSystemEvent::type
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate17WindowSystemEvent4type(
    QWindowSystemInterfacePrivate::WindowSystemEvent *self,
    QWindowSystemInterfacePrivate::EventType value) {
  self->type = value;
}

//  reads the data member int
//      QWindowSystemInterfacePrivate::WindowSystemEvent::flags
extern "C" Q_DECL_EXPORT
int ritual_get_29QWindowSystemInterfacePrivate17WindowSystemEvent5flags(
    QWindowSystemInterfacePrivate::WindowSystemEvent *self) {
  return self->flags;
}

//  writes the data member int
//      QWindowSystemInterfacePrivate::WindowSystemEvent::flags
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate17WindowSystemEvent5flags(
    QWindowSystemInterfacePrivate::WindowSystemEvent *self,
    int value) {
  self->flags = value;
}

//  reads the data member bool
//      QWindowSystemInterfacePrivate::WindowSystemEvent::eventAccepted
extern "C" Q_DECL_EXPORT
bool ritual_get_29QWindowSystemInterfacePrivate17WindowSystemEvent13eventAccepted(
    QWindowSystemInterfacePrivate::WindowSystemEvent *self) {
  return self->eventAccepted;
}

//  writes the data member bool
//      QWindowSystemInterfacePrivate::WindowSystemEvent::eventAccepted
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate17WindowSystemEvent13eventAccepted(
    QWindowSystemInterfacePrivate::WindowSystemEvent *self,
    bool value) {
  self->eventAccepted = value;
}

//  QList<QWindowSystemInterfacePrivate::WindowSystemEvent *>::QList()
extern "C" Q_DECL_EXPORT
QList<QWindowSystemInterfacePrivate::WindowSystemEvent *> *ritual_list_make_QWindowSystemInterfacePrivate__WindowSystemEvent_ptr() {
  return new QList<QWindowSystemInterfacePrivate::WindowSystemEvent *>();
}

//  void QList<QWindowSystemInterfacePrivate::WindowSystemEvent
//      *>::append(const QWindowSystemInterfacePrivate::WindowSystemEvent *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QWindowSystemInterfacePrivate__WindowSystemEvent_ptr(
    QList<QWindowSystemInterfacePrivate::WindowSystemEvent *> *self,
    QWindowSystemInterfacePrivate::WindowSystemEvent *element) {
  self->append(element);
}

//  qsizetype QList<QWindowSystemInterfacePrivate::WindowSystemEvent
//      *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QWindowSystemInterfacePrivate__WindowSystemEvent_ptr(
    const QList<QWindowSystemInterfacePrivate::WindowSystemEvent *> *self) {
  return self->size();
}

//  const QWindowSystemInterfacePrivate::WindowSystemEvent *
//      &QList<QWindowSystemInterfacePrivate::WindowSystemEvent
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::WindowSystemEvent *ritual_list_at_QWindowSystemInterfacePrivate__WindowSystemEvent_ptr(
    const QList<QWindowSystemInterfacePrivate::WindowSystemEvent *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QWindowSystemInterfacePrivate::WindowSystemEvent *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QWindowSystemInterfacePrivate__WindowSystemEvent_ptr(
    QList<QWindowSystemInterfacePrivate::WindowSystemEvent *> *self) {
  delete self;
}
