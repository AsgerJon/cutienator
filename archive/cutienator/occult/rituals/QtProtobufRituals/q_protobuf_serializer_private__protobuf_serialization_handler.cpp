//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/6.12.0/QtProtobuf/private/qprotobufserializer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtProtobuf/QtProtobuf>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtProtobuf/private/qprotobufserializer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QProtobufSerializerPrivate::ProtobufSerializationHandler::~ProtobufSerial
//      izationHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QProtobufSerializerPrivate28ProtobufSerializationHandlerD1Ev(
    QProtobufSerializerPrivate::ProtobufSerializationHandler *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qmetatype.h>

//  QProtobufSerializerPrivate::ProtobufSerializationHandler::ProtobufSeriali
//      zationHandler()
extern "C" Q_DECL_EXPORT
QProtobufSerializerPrivate::ProtobufSerializationHandler *ritual_ZN26QProtobufSerializerPrivate28ProtobufSerializationHandlerC1Ev() {
  return new QProtobufSerializerPrivate::ProtobufSerializationHandler();
}

//  QProtobufSerializerPrivate::ProtobufSerializationHandler::ProtobufSeriali
//      zationHandler(const
//      QProtobufSerializerPrivate::ProtobufSerializationHandler &other)
extern "C" Q_DECL_EXPORT
QProtobufSerializerPrivate::ProtobufSerializationHandler *ritual_ZN26QProtobufSerializerPrivate28ProtobufSerializationHandlerC1ERKS0_(
    const QProtobufSerializerPrivate::ProtobufSerializationHandler *other) {
  return new QProtobufSerializerPrivate::ProtobufSerializationHandler(
      *other);
}

//  reads the data member QMetaType
//      QProtobufSerializerPrivate::ProtobufSerializationHandler::metaType
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_26QProtobufSerializerPrivate28ProtobufSerializationHandler8metaType(
    QProtobufSerializerPrivate::ProtobufSerializationHandler *self) {
  return &self->metaType;
}

//  writes the data member QMetaType
//      QProtobufSerializerPrivate::ProtobufSerializationHandler::metaType
extern "C" Q_DECL_EXPORT
void ritual_set_26QProtobufSerializerPrivate28ProtobufSerializationHandler8metaType(
    QProtobufSerializerPrivate::ProtobufSerializationHandler *self,
    const QMetaType *value) {
  self->metaType = *value;
}

//  reads the data member Serializer
//      QProtobufSerializerPrivate::ProtobufSerializationHandler::serializer
extern "C" Q_DECL_EXPORT
void *ritual_get_26QProtobufSerializerPrivate28ProtobufSerializationHandler10serializer(
    QProtobufSerializerPrivate::ProtobufSerializationHandler *self) {
  return reinterpret_cast<void *>(self->serializer);
}

//  writes the data member Serializer
//      QProtobufSerializerPrivate::ProtobufSerializationHandler::serializer
extern "C" Q_DECL_EXPORT
void ritual_set_26QProtobufSerializerPrivate28ProtobufSerializationHandler10serializer(
    QProtobufSerializerPrivate::ProtobufSerializationHandler *self,
    void *value) {
  self->serializer = reinterpret_cast<QProtobufSerializerPrivate::Serializer>(value);
}

//  reads the data member Deserializer
//      QProtobufSerializerPrivate::ProtobufSerializationHandler::deserialize
//      r
extern "C" Q_DECL_EXPORT
void *ritual_get_26QProtobufSerializerPrivate28ProtobufSerializationHandler12deserializer(
    QProtobufSerializerPrivate::ProtobufSerializationHandler *self) {
  return reinterpret_cast<void *>(self->deserializer);
}

//  writes the data member Deserializer
//      QProtobufSerializerPrivate::ProtobufSerializationHandler::deserialize
//      r
extern "C" Q_DECL_EXPORT
void ritual_set_26QProtobufSerializerPrivate28ProtobufSerializationHandler12deserializer(
    QProtobufSerializerPrivate::ProtobufSerializationHandler *self,
    void *value) {
  self->deserializer = reinterpret_cast<QProtobufSerializerPrivate::Deserializer>(value);
}

//  reads the data member ProtobufFieldPresenceChecker::Function
//      QProtobufSerializerPrivate::ProtobufSerializationHandler::isPresent
extern "C" Q_DECL_EXPORT
void *ritual_get_26QProtobufSerializerPrivate28ProtobufSerializationHandler9isPresent(
    QProtobufSerializerPrivate::ProtobufSerializationHandler *self) {
  return reinterpret_cast<void *>(self->isPresent);
}

//  writes the data member ProtobufFieldPresenceChecker::Function
//      QProtobufSerializerPrivate::ProtobufSerializationHandler::isPresent
extern "C" Q_DECL_EXPORT
void ritual_set_26QProtobufSerializerPrivate28ProtobufSerializationHandler9isPresent(
    QProtobufSerializerPrivate::ProtobufSerializationHandler *self,
    void *value) {
  self->isPresent = reinterpret_cast<ProtobufFieldPresenceChecker::Function>(value);
}

//  reads the data member QtProtobuf::WireTypes
//      QProtobufSerializerPrivate::ProtobufSerializationHandler::wireType
extern "C" Q_DECL_EXPORT
QtProtobuf::WireTypes ritual_get_26QProtobufSerializerPrivate28ProtobufSerializationHandler8wireType(
    QProtobufSerializerPrivate::ProtobufSerializationHandler *self) {
  return self->wireType;
}

//  writes the data member QtProtobuf::WireTypes
//      QProtobufSerializerPrivate::ProtobufSerializationHandler::wireType
extern "C" Q_DECL_EXPORT
void ritual_set_26QProtobufSerializerPrivate28ProtobufSerializationHandler8wireType(
    QProtobufSerializerPrivate::ProtobufSerializationHandler *self,
    QtProtobuf::WireTypes value) {
  self->wireType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of
//      QProtobufSerializerPrivate::ProtobufSerializationHandler, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProtobufSerializerPrivate_ProtobufSerializationHandler() {
  return new QMetaType(QMetaType::fromType<QProtobufSerializerPrivate::ProtobufSerializationHandler>());
}
