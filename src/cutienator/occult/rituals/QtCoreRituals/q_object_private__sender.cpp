//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qobject_p_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qobject_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QObjectPrivate::Sender::Sender(QObject *receiver, QObject *sender, int
//      signal, ConnectionData *receiverConnections)
extern "C" Q_DECL_EXPORT
QObjectPrivate::Sender *ritual_ZN14QObjectPrivate6SenderC1EP7QObjectS2_iPNS_14ConnectionDataE(
    QObject *receiver,
    QObject *sender,
    int signal,
    QObjectPrivate::ConnectionData *receiverConnections) {
  return new QObjectPrivate::Sender(
      receiver,
      sender,
      signal,
      receiverConnections);
}

//  QObjectPrivate::Sender::~Sender()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QObjectPrivate6SenderD1Ev(QObjectPrivate::Sender *self) {
  delete self;
}

//  void QObjectPrivate::Sender::receiverDeleted()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QObjectPrivate6Sender15receiverDeletedEv(
    QObjectPrivate::Sender *self) {
  self->receiverDeleted();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QObjectPrivate::Sender::Sender(const QObjectPrivate::Sender &other)
extern "C" Q_DECL_EXPORT
QObjectPrivate::Sender *ritual_ZN14QObjectPrivate6SenderC1ERKS0_(
    const QObjectPrivate::Sender *other) {
  return new QObjectPrivate::Sender(*other);
}

//  reads the data member Sender * QObjectPrivate::Sender::previous
extern "C" Q_DECL_EXPORT
QObjectPrivate::Sender *ritual_get_14QObjectPrivate6Sender8previous(
    QObjectPrivate::Sender *self) {
  return self->previous;
}

//  writes the data member Sender * QObjectPrivate::Sender::previous
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate6Sender8previous(
    QObjectPrivate::Sender *self,
    QObjectPrivate::Sender *value) {
  self->previous = value;
}

//  reads the data member QObject * QObjectPrivate::Sender::receiver
extern "C" Q_DECL_EXPORT
QObject *ritual_get_14QObjectPrivate6Sender8receiver(
    QObjectPrivate::Sender *self) {
  return self->receiver;
}

//  writes the data member QObject * QObjectPrivate::Sender::receiver
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate6Sender8receiver(
    QObjectPrivate::Sender *self,
    QObject *value) {
  self->receiver = value;
}

//  reads the data member QObject * QObjectPrivate::Sender::sender
extern "C" Q_DECL_EXPORT
QObject *ritual_get_14QObjectPrivate6Sender6sender(
    QObjectPrivate::Sender *self) {
  return self->sender;
}

//  writes the data member QObject * QObjectPrivate::Sender::sender
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate6Sender6sender(
    QObjectPrivate::Sender *self,
    QObject *value) {
  self->sender = value;
}

//  reads the data member int QObjectPrivate::Sender::signal
extern "C" Q_DECL_EXPORT
int ritual_get_14QObjectPrivate6Sender6signal(QObjectPrivate::Sender *self) {
  return self->signal;
}

//  writes the data member int QObjectPrivate::Sender::signal
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate6Sender6signal(
    QObjectPrivate::Sender *self,
    int value) {
  self->signal = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QObjectPrivate::Sender, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QObjectPrivate_Sender() {
  return new QMetaType(QMetaType::fromType<QObjectPrivate::Sender>());
}
