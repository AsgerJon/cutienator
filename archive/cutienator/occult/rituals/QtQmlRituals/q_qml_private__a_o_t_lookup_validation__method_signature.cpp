//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::AOTLookupValidation::MethodSignature::~MethodSignature()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate19AOTLookupValidation15MethodSignatureD1Ev(
    QQmlPrivate::AOTLookupValidation::MethodSignature *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlPrivate::AOTLookupValidation::MethodSignature::MethodSignature()
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::MethodSignature *ritual_ZN11QQmlPrivate19AOTLookupValidation15MethodSignatureC1Ev() {
  return new QQmlPrivate::AOTLookupValidation::MethodSignature();
}

//  QQmlPrivate::AOTLookupValidation::MethodSignature::MethodSignature(const
//      QQmlPrivate::AOTLookupValidation::MethodSignature &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::MethodSignature *ritual_ZN11QQmlPrivate19AOTLookupValidation15MethodSignatureC1ERKS1_(
    const QQmlPrivate::AOTLookupValidation::MethodSignature *other) {
  return new QQmlPrivate::AOTLookupValidation::MethodSignature(*other);
}

//  reads the data member int
//      QQmlPrivate::AOTLookupValidation::MethodSignature::relativeIndex
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate19AOTLookupValidation15MethodSignature13relativeIndex(
    QQmlPrivate::AOTLookupValidation::MethodSignature *self) {
  return self->relativeIndex;
}

//  writes the data member int
//      QQmlPrivate::AOTLookupValidation::MethodSignature::relativeIndex
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation15MethodSignature13relativeIndex(
    QQmlPrivate::AOTLookupValidation::MethodSignature *self,
    int value) {
  self->relativeIndex = value;
}

//  reads the data member IsSignal
//      QQmlPrivate::AOTLookupValidation::MethodSignature::isSignal
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::IsSignal ritual_get_11QQmlPrivate19AOTLookupValidation15MethodSignature8isSignal(
    QQmlPrivate::AOTLookupValidation::MethodSignature *self) {
  return self->isSignal;
}

//  writes the data member IsSignal
//      QQmlPrivate::AOTLookupValidation::MethodSignature::isSignal
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation15MethodSignature8isSignal(
    QQmlPrivate::AOTLookupValidation::MethodSignature *self,
    QQmlPrivate::AOTLookupValidation::IsSignal value) {
  self->isSignal = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPrivate::AOTLookupValidation::MethodSignature, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_AOTLookupValidation_MethodSignature() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::AOTLookupValidation::MethodSignature>());
}
