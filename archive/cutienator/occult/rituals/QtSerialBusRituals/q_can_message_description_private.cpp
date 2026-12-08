//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/6.12.0/QtSerialBus/private/qcanmessagedescription_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSerialBus/QtSerialBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/private/qcanmessagedescription_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/qcanmessagedescription.h>

//  bool QCanMessageDescriptionPrivate::isShared() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QCanMessageDescriptionPrivate8isSharedEv(
    const QCanMessageDescriptionPrivate *self) {
  return self->isShared();
}

//  QCanMessageDescriptionPrivate *QCanMessageDescriptionPrivate::get(const
//      QCanMessageDescription &desc)
extern "C" Q_DECL_EXPORT
QCanMessageDescriptionPrivate *ritual_ZN29QCanMessageDescriptionPrivate3getERK22QCanMessageDescription(
    const QCanMessageDescription *desc) {
  return QCanMessageDescriptionPrivate::get(*desc);
}

//  QCanMessageDescriptionPrivate::~QCanMessageDescriptionPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QCanMessageDescriptionPrivateD1Ev(
    QCanMessageDescriptionPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtSerialBus/qcansignaldescription.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QCanMessageDescriptionPrivate::QCanMessageDescriptionPrivate()
extern "C" Q_DECL_EXPORT
QCanMessageDescriptionPrivate *ritual_ZN29QCanMessageDescriptionPrivateC1Ev() {
  return new QCanMessageDescriptionPrivate();
}

//  QCanMessageDescriptionPrivate::QCanMessageDescriptionPrivate(const
//      QCanMessageDescriptionPrivate &other)
extern "C" Q_DECL_EXPORT
QCanMessageDescriptionPrivate *ritual_ZN29QCanMessageDescriptionPrivateC1ERKS_(
    const QCanMessageDescriptionPrivate *other) {
  return new QCanMessageDescriptionPrivate(*other);
}

//  reads the data member QString QCanMessageDescriptionPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QCanMessageDescriptionPrivate4name(
    QCanMessageDescriptionPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QCanMessageDescriptionPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_29QCanMessageDescriptionPrivate4name(
    QCanMessageDescriptionPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QCanMessageDescriptionPrivate::transmitter
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QCanMessageDescriptionPrivate11transmitter(
    QCanMessageDescriptionPrivate *self) {
  return new QString(self->transmitter);
}

//  writes the data member QString QCanMessageDescriptionPrivate::transmitter
extern "C" Q_DECL_EXPORT
void ritual_set_29QCanMessageDescriptionPrivate11transmitter(
    QCanMessageDescriptionPrivate *self,
    const QString *value) {
  self->transmitter = *value;
}

//  reads the data member QString QCanMessageDescriptionPrivate::comment
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QCanMessageDescriptionPrivate7comment(
    QCanMessageDescriptionPrivate *self) {
  return new QString(self->comment);
}

//  writes the data member QString QCanMessageDescriptionPrivate::comment
extern "C" Q_DECL_EXPORT
void ritual_set_29QCanMessageDescriptionPrivate7comment(
    QCanMessageDescriptionPrivate *self,
    const QString *value) {
  self->comment = *value;
}

//  reads the data member QtCanBus::UniqueId
//      QCanMessageDescriptionPrivate::id
extern "C" Q_DECL_EXPORT
QtCanBus::UniqueId ritual_get_29QCanMessageDescriptionPrivate2id(
    QCanMessageDescriptionPrivate *self) {
  return self->id;
}

//  writes the data member QtCanBus::UniqueId
//      QCanMessageDescriptionPrivate::id
extern "C" Q_DECL_EXPORT
void ritual_set_29QCanMessageDescriptionPrivate2id(
    QCanMessageDescriptionPrivate *self,
    QtCanBus::UniqueId value) {
  self->id = value;
}

//  reads the data member quint8 QCanMessageDescriptionPrivate::size
extern "C" Q_DECL_EXPORT
quint8 ritual_get_29QCanMessageDescriptionPrivate4size(
    QCanMessageDescriptionPrivate *self) {
  return self->size;
}

//  writes the data member quint8 QCanMessageDescriptionPrivate::size
extern "C" Q_DECL_EXPORT
void ritual_set_29QCanMessageDescriptionPrivate4size(
    QCanMessageDescriptionPrivate *self,
    quint8 value) {
  self->size = value;
}

//  reads the data member QHash<QString, QCanSignalDescription>
//      QCanMessageDescriptionPrivate::messageSignals
extern "C" Q_DECL_EXPORT
QHash<QString, QCanSignalDescription> *ritual_get_29QCanMessageDescriptionPrivate14messageSignals(
    QCanMessageDescriptionPrivate *self) {
  return &self->messageSignals;
}

//  writes the data member QHash<QString, QCanSignalDescription>
//      QCanMessageDescriptionPrivate::messageSignals
extern "C" Q_DECL_EXPORT
void ritual_set_29QCanMessageDescriptionPrivate14messageSignals(
    QCanMessageDescriptionPrivate *self,
    const QHash<QString, QCanSignalDescription> *value) {
  self->messageSignals = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanMessageDescriptionPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanMessageDescriptionPrivate() {
  return new QMetaType(QMetaType::fromType<QCanMessageDescriptionPrivate>());
}
