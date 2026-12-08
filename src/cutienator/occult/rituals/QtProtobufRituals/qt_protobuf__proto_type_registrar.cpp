//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/qprotobufregistration.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtProtobuf/qprotobufregistration.h>
#include <QtCore/qmetatype.h>

//  QtProtobuf::ProtoTypeRegistrar::ProtoTypeRegistrar(QtProtobuf::RegisterFu
//      nction initializer)
extern "C" Q_DECL_EXPORT
QtProtobuf::ProtoTypeRegistrar *ritual_ZN10QtProtobuf18ProtoTypeRegistrarC1EPFvvE(
    void *initializer) {
  return new QtProtobuf::ProtoTypeRegistrar(
      reinterpret_cast<QtProtobuf::RegisterFunction>(initializer));
}

//  QtProtobuf::ProtoTypeRegistrar::ProtoTypeRegistrar(const
//      QtProtobuf::ProtoTypeRegistrar &other)
extern "C" Q_DECL_EXPORT
QtProtobuf::ProtoTypeRegistrar *ritual_ZN10QtProtobuf18ProtoTypeRegistrarC1ERKS0_(
    const QtProtobuf::ProtoTypeRegistrar *other) {
  return new QtProtobuf::ProtoTypeRegistrar(*other);
}

//  QtProtobuf::ProtoTypeRegistrar::~ProtoTypeRegistrar()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtProtobuf18ProtoTypeRegistrarD1Ev(
    QtProtobuf::ProtoTypeRegistrar *self) {
  delete self;
}

//  the QMetaType of QtProtobuf::ProtoTypeRegistrar, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtProtobuf_ProtoTypeRegistrar() {
  return new QMetaType(QMetaType::fromType<QtProtobuf::ProtoTypeRegistrar>());
}
