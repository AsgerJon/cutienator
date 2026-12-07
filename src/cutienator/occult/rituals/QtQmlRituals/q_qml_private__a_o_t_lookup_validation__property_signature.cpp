//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::AOTLookupValidation::PropertySignature::~PropertySignature()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate19AOTLookupValidation17PropertySignatureD1Ev(
    QQmlPrivate::AOTLookupValidation::PropertySignature *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlPrivate::AOTLookupValidation::PropertySignature::PropertySignature()
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::PropertySignature *ritual_ZN11QQmlPrivate19AOTLookupValidation17PropertySignatureC1Ev() {
  return new QQmlPrivate::AOTLookupValidation::PropertySignature();
}

//  QQmlPrivate::AOTLookupValidation::PropertySignature::PropertySignature(co
//      nst QQmlPrivate::AOTLookupValidation::PropertySignature &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::PropertySignature *ritual_ZN11QQmlPrivate19AOTLookupValidation17PropertySignatureC1ERKS1_(
    const QQmlPrivate::AOTLookupValidation::PropertySignature *other) {
  return new QQmlPrivate::AOTLookupValidation::PropertySignature(*other);
}

//  reads the data member Type
//      QQmlPrivate::AOTLookupValidation::PropertySignature::type
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::Type *ritual_get_11QQmlPrivate19AOTLookupValidation17PropertySignature4type(
    QQmlPrivate::AOTLookupValidation::PropertySignature *self) {
  return &self->type;
}

//  writes the data member Type
//      QQmlPrivate::AOTLookupValidation::PropertySignature::type
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation17PropertySignature4type(
    QQmlPrivate::AOTLookupValidation::PropertySignature *self,
    const QQmlPrivate::AOTLookupValidation::Type *value) {
  self->type = *value;
}

//  reads the data member int
//      QQmlPrivate::AOTLookupValidation::PropertySignature::relativeIndex
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate19AOTLookupValidation17PropertySignature13relativeIndex(
    QQmlPrivate::AOTLookupValidation::PropertySignature *self) {
  return self->relativeIndex;
}

//  writes the data member int
//      QQmlPrivate::AOTLookupValidation::PropertySignature::relativeIndex
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation17PropertySignature13relativeIndex(
    QQmlPrivate::AOTLookupValidation::PropertySignature *self,
    int value) {
  self->relativeIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPrivate::AOTLookupValidation::PropertySignature, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_AOTLookupValidation_PropertySignature() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::AOTLookupValidation::PropertySignature>());
}
