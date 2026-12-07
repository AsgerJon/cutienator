//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  bool operator==(const Type &lhs, const Type &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QQmlPrivate19AOTLookupValidationeqERKNS0_4TypeES3_(
    const QQmlPrivate::AOTLookupValidation::Type *lhs,
    const QQmlPrivate::AOTLookupValidation::Type *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const Type &lhs, const Type &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QQmlPrivate19AOTLookupValidationneERKNS0_4TypeES3_(
    const QQmlPrivate::AOTLookupValidation::Type *lhs,
    const QQmlPrivate::AOTLookupValidation::Type *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QQmlPrivate::AOTLookupValidation::Type::~Type()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate19AOTLookupValidation4TypeD1Ev(
    QQmlPrivate::AOTLookupValidation::Type *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QQmlPrivate::AOTLookupValidation::Type::Type()
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::Type *ritual_ZN11QQmlPrivate19AOTLookupValidation4TypeC1Ev() {
  return new QQmlPrivate::AOTLookupValidation::Type();
}

//  QQmlPrivate::AOTLookupValidation::Type::Type(const
//      QQmlPrivate::AOTLookupValidation::Type &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::Type *ritual_ZN11QQmlPrivate19AOTLookupValidation4TypeC1ERKS1_(
    const QQmlPrivate::AOTLookupValidation::Type *other) {
  return new QQmlPrivate::AOTLookupValidation::Type(*other);
}

//  reads the data member QString
//      QQmlPrivate::AOTLookupValidation::Type::module
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlPrivate19AOTLookupValidation4Type6module(
    QQmlPrivate::AOTLookupValidation::Type *self) {
  return new QString(self->module);
}

//  writes the data member QString
//      QQmlPrivate::AOTLookupValidation::Type::module
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation4Type6module(
    QQmlPrivate::AOTLookupValidation::Type *self,
    const QString *value) {
  self->module = *value;
}

//  reads the data member QString
//      QQmlPrivate::AOTLookupValidation::Type::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlPrivate19AOTLookupValidation4Type4name(
    QQmlPrivate::AOTLookupValidation::Type *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      QQmlPrivate::AOTLookupValidation::Type::name
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation4Type4name(
    QQmlPrivate::AOTLookupValidation::Type *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString
//      QQmlPrivate::AOTLookupValidation::Type::icNameOrExtensionTypeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlPrivate19AOTLookupValidation4Type25icNameOrExtensionTypeName(
    QQmlPrivate::AOTLookupValidation::Type *self) {
  return new QString(self->icNameOrExtensionTypeName);
}

//  writes the data member QString
//      QQmlPrivate::AOTLookupValidation::Type::icNameOrExtensionTypeName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation4Type25icNameOrExtensionTypeName(
    QQmlPrivate::AOTLookupValidation::Type *self,
    const QString *value) {
  self->icNameOrExtensionTypeName = *value;
}

//  reads the data member IsComposite
//      QQmlPrivate::AOTLookupValidation::Type::isComposite
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::IsComposite ritual_get_11QQmlPrivate19AOTLookupValidation4Type11isComposite(
    QQmlPrivate::AOTLookupValidation::Type *self) {
  return self->isComposite;
}

//  writes the data member IsComposite
//      QQmlPrivate::AOTLookupValidation::Type::isComposite
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation4Type11isComposite(
    QQmlPrivate::AOTLookupValidation::Type *self,
    QQmlPrivate::AOTLookupValidation::IsComposite value) {
  self->isComposite = value;
}

//  reads the data member IsIC
//      QQmlPrivate::AOTLookupValidation::Type::isInlineComponent
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::IsIC ritual_get_11QQmlPrivate19AOTLookupValidation4Type17isInlineComponent(
    QQmlPrivate::AOTLookupValidation::Type *self) {
  return self->isInlineComponent;
}

//  writes the data member IsIC
//      QQmlPrivate::AOTLookupValidation::Type::isInlineComponent
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation4Type17isInlineComponent(
    QQmlPrivate::AOTLookupValidation::Type *self,
    QQmlPrivate::AOTLookupValidation::IsIC value) {
  self->isInlineComponent = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPrivate::AOTLookupValidation::Type, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_AOTLookupValidation_Type() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::AOTLookupValidation::Type>());
}
