//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/6.12.0/QtProtobuf/private/qprotobufregistration_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtProtobuf/QtProtobuf>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtProtobuf/private/qprotobufregistration_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtProtobufPrivate::SerializationHandler::~SerializationHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtProtobufPrivate20SerializationHandlerD1Ev(
    QtProtobufPrivate::SerializationHandler *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtProtobufPrivate::SerializationHandler::SerializationHandler()
extern "C" Q_DECL_EXPORT
QtProtobufPrivate::SerializationHandler *ritual_ZN17QtProtobufPrivate20SerializationHandlerC1Ev() {
  return new QtProtobufPrivate::SerializationHandler();
}

//  QtProtobufPrivate::SerializationHandler::SerializationHandler(const
//      QtProtobufPrivate::SerializationHandler &other)
extern "C" Q_DECL_EXPORT
QtProtobufPrivate::SerializationHandler *ritual_ZN17QtProtobufPrivate20SerializationHandlerC1ERKS0_(
    const QtProtobufPrivate::SerializationHandler *other) {
  return new QtProtobufPrivate::SerializationHandler(*other);
}

//  reads the data member Serializer
//      QtProtobufPrivate::SerializationHandler::serializer
extern "C" Q_DECL_EXPORT
void *ritual_get_17QtProtobufPrivate20SerializationHandler10serializer(
    QtProtobufPrivate::SerializationHandler *self) {
  return reinterpret_cast<void *>(self->serializer);
}

//  writes the data member Serializer
//      QtProtobufPrivate::SerializationHandler::serializer
extern "C" Q_DECL_EXPORT
void ritual_set_17QtProtobufPrivate20SerializationHandler10serializer(
    QtProtobufPrivate::SerializationHandler *self,
    void *value) {
  self->serializer = reinterpret_cast<QtProtobufPrivate::Serializer>(value);
}

//  reads the data member Deserializer
//      QtProtobufPrivate::SerializationHandler::deserializer
extern "C" Q_DECL_EXPORT
void *ritual_get_17QtProtobufPrivate20SerializationHandler12deserializer(
    QtProtobufPrivate::SerializationHandler *self) {
  return reinterpret_cast<void *>(self->deserializer);
}

//  writes the data member Deserializer
//      QtProtobufPrivate::SerializationHandler::deserializer
extern "C" Q_DECL_EXPORT
void ritual_set_17QtProtobufPrivate20SerializationHandler12deserializer(
    QtProtobufPrivate::SerializationHandler *self,
    void *value) {
  self->deserializer = reinterpret_cast<QtProtobufPrivate::Deserializer>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtProtobufPrivate::SerializationHandler, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtProtobufPrivate_SerializationHandler() {
  return new QMetaType(QMetaType::fromType<QtProtobufPrivate::SerializationHandler>());
}
