//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/qprotobufregistration.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtProtobuf/qprotobufregistration.h>

//  QtProtobuf::ProtoTypeRegistrar::ProtoTypeRegistrar(QtProtobuf::RegisterFu
//      nction initializer)
extern "C" Q_DECL_EXPORT
QtProtobuf::ProtoTypeRegistrar *ritual_ZN10QtProtobuf18ProtoTypeRegistrarC1EPFvvE(
    void *initializer) {
  return new QtProtobuf::ProtoTypeRegistrar(
      reinterpret_cast<QtProtobuf::RegisterFunction>(initializer));
}

//  QtProtobuf::ProtoTypeRegistrar::~ProtoTypeRegistrar()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtProtobuf18ProtoTypeRegistrarD1Ev(
    QtProtobuf::ProtoTypeRegistrar *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtProtobuf::ProtoTypeRegistrar::ProtoTypeRegistrar(const
//      QtProtobuf::ProtoTypeRegistrar &other)
extern "C" Q_DECL_EXPORT
QtProtobuf::ProtoTypeRegistrar *ritual_ZN10QtProtobuf18ProtoTypeRegistrarC1ERKS0_(
    const QtProtobuf::ProtoTypeRegistrar *other) {
  return new QtProtobuf::ProtoTypeRegistrar(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtProtobuf::ProtoTypeRegistrar, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtProtobuf_ProtoTypeRegistrar() {
  return new QMetaType(QMetaType::fromType<QtProtobuf::ProtoTypeRegistrar>());
}
