//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  bool operator==(const Lookup &lhs, const Lookup &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QQmlPrivate19AOTLookupValidationeqERKNS0_6LookupES3_(
    const QQmlPrivate::AOTLookupValidation::Lookup *lhs,
    const QQmlPrivate::AOTLookupValidation::Lookup *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const Lookup &lhs, const Lookup &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QQmlPrivate19AOTLookupValidationneERKNS0_6LookupES3_(
    const QQmlPrivate::AOTLookupValidation::Lookup *lhs,
    const QQmlPrivate::AOTLookupValidation::Lookup *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QQmlPrivate::AOTLookupValidation::Lookup::~Lookup()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate19AOTLookupValidation6LookupD1Ev(
    QQmlPrivate::AOTLookupValidation::Lookup *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QQmlPrivate::AOTLookupValidation::Lookup::Lookup()
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::Lookup *ritual_ZN11QQmlPrivate19AOTLookupValidation6LookupC1Ev() {
  return new QQmlPrivate::AOTLookupValidation::Lookup();
}

//  QQmlPrivate::AOTLookupValidation::Lookup::Lookup(const
//      QQmlPrivate::AOTLookupValidation::Lookup &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::Lookup *ritual_ZN11QQmlPrivate19AOTLookupValidation6LookupC1ERKS1_(
    const QQmlPrivate::AOTLookupValidation::Lookup *other) {
  return new QQmlPrivate::AOTLookupValidation::Lookup(*other);
}

//  reads the data member Type QQmlPrivate::AOTLookupValidation::Lookup::base
extern "C" Q_DECL_EXPORT
QQmlPrivate::AOTLookupValidation::Type *ritual_get_11QQmlPrivate19AOTLookupValidation6Lookup4base(
    QQmlPrivate::AOTLookupValidation::Lookup *self) {
  return &self->base;
}

//  writes the data member Type
//      QQmlPrivate::AOTLookupValidation::Lookup::base
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation6Lookup4base(
    QQmlPrivate::AOTLookupValidation::Lookup *self,
    const QQmlPrivate::AOTLookupValidation::Type *value) {
  self->base = *value;
}

//  reads the data member QString
//      QQmlPrivate::AOTLookupValidation::Lookup::member
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlPrivate19AOTLookupValidation6Lookup6member(
    QQmlPrivate::AOTLookupValidation::Lookup *self) {
  return new QString(self->member);
}

//  writes the data member QString
//      QQmlPrivate::AOTLookupValidation::Lookup::member
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation6Lookup6member(
    QQmlPrivate::AOTLookupValidation::Lookup *self,
    const QString *value) {
  self->member = *value;
}

//  reads the data member QString
//      QQmlPrivate::AOTLookupValidation::Lookup::enumName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlPrivate19AOTLookupValidation6Lookup8enumName(
    QQmlPrivate::AOTLookupValidation::Lookup *self) {
  return new QString(self->enumName);
}

//  writes the data member QString
//      QQmlPrivate::AOTLookupValidation::Lookup::enumName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate19AOTLookupValidation6Lookup8enumName(
    QQmlPrivate::AOTLookupValidation::Lookup *self,
    const QString *value) {
  self->enumName = *value;
}
