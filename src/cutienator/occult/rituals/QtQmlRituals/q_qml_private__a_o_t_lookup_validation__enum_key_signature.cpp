//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::AOTLookupValidation::EnumKeySignature::~EnumKeySignature()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate19AOTLookupValidation16EnumKeySignatureD1Ev(
    QQmlPrivate::AOTLookupValidation::EnumKeySignature *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlPrivate::AOTLookupValidation::EnumKeySignature::EnumKeySignature()
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::EnumKeySignature *ritual_ZN11QQmlPrivate19AOTLookupValidation16EnumKeySignatureC1Ev() {
  return new QQmlPrivate::AOTLookupValidation::EnumKeySignature();
}

//  QQmlPrivate::AOTLookupValidation::EnumKeySignature::EnumKeySignature(cons
//      t QQmlPrivate::AOTLookupValidation::EnumKeySignature &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::EnumKeySignature *ritual_ZN11QQmlPrivate19AOTLookupValidation16EnumKeySignatureC1ERKS1_(
    const QQmlPrivate::AOTLookupValidation::EnumKeySignature *other) {
  return new QQmlPrivate::AOTLookupValidation::EnumKeySignature(*other);
}

//  reads the data member quint64
//      QQmlPrivate::AOTLookupValidation::EnumKeySignature::value
extern "C" Q_DECL_EXPORT
quint64 ritual_get_11QQmlPrivate19AOTLookupValidation16EnumKeySignature5value(
    QQmlPrivate::AOTLookupValidation::EnumKeySignature *self) {
  return self->value;
}

//  writes the data member quint64
//      QQmlPrivate::AOTLookupValidation::EnumKeySignature::value
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation16EnumKeySignature5value(
    QQmlPrivate::AOTLookupValidation::EnumKeySignature *self,
    quint64 value) {
  self->value = value;
}

//  reads the data member IsFlag
//      QQmlPrivate::AOTLookupValidation::EnumKeySignature::isFlag
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::IsFlag ritual_get_11QQmlPrivate19AOTLookupValidation16EnumKeySignature6isFlag(
    QQmlPrivate::AOTLookupValidation::EnumKeySignature *self) {
  return self->isFlag;
}

//  writes the data member IsFlag
//      QQmlPrivate::AOTLookupValidation::EnumKeySignature::isFlag
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation16EnumKeySignature6isFlag(
    QQmlPrivate::AOTLookupValidation::EnumKeySignature *self,
    QQmlPrivate::AOTLookupValidation::IsFlag value) {
  self->isFlag = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPrivate::AOTLookupValidation::EnumKeySignature, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_AOTLookupValidation_EnumKeySignature() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::AOTLookupValidation::EnumKeySignature>());
}
