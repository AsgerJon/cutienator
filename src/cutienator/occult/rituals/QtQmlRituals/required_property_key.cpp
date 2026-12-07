//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlobjectcreator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  RequiredPropertyKey::RequiredPropertyKey()
extern "C" Q_DECL_EXPORT
RequiredPropertyKey *ritual_ZN19RequiredPropertyKeyC1Ev() {
  return new RequiredPropertyKey();
}

//  RequiredPropertyKey::RequiredPropertyKey(const QObject *object, const
//      QQmlPropertyData *data)
extern "C" Q_DECL_EXPORT
RequiredPropertyKey *ritual_ZN19RequiredPropertyKeyC1EPK7QObjectPK16QQmlPropertyData(
    const QObject *object,
    const QQmlPropertyData *data) {
  return new RequiredPropertyKey(object, data);
}

//  bool operator==(const RequiredPropertyKey &a, const RequiredPropertyKey
//      &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK19RequiredPropertyKeyS1_(
    const RequiredPropertyKey *a,
    const RequiredPropertyKey *b) {
  return operator==(*a, *b);
}

//  RequiredPropertyKey::~RequiredPropertyKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN19RequiredPropertyKeyD1Ev(RequiredPropertyKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  RequiredPropertyKey::RequiredPropertyKey(const RequiredPropertyKey
//      &other)
extern "C" Q_DECL_EXPORT
RequiredPropertyKey *ritual_ZN19RequiredPropertyKeyC1ERKS_(
    const RequiredPropertyKey *other) {
  return new RequiredPropertyKey(*other);
}

//  reads the data member const QObject * RequiredPropertyKey::object
extern "C" Q_DECL_EXPORT
const QObject *ritual_get_19RequiredPropertyKey6object(
    RequiredPropertyKey *self) {
  return self->object;
}

//  writes the data member const QObject * RequiredPropertyKey::object
extern "C" Q_DECL_EXPORT
void ritual_set_19RequiredPropertyKey6object(
    RequiredPropertyKey *self,
    const QObject *value) {
  self->object = value;
}

//  reads the data member const QQmlPropertyData * RequiredPropertyKey::data
extern "C" Q_DECL_EXPORT
const QQmlPropertyData *ritual_get_19RequiredPropertyKey4data(
    RequiredPropertyKey *self) {
  return self->data;
}

//  writes the data member const QQmlPropertyData * RequiredPropertyKey::data
extern "C" Q_DECL_EXPORT
void ritual_set_19RequiredPropertyKey4data(
    RequiredPropertyKey *self,
    const QQmlPropertyData *value) {
  self->data = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of RequiredPropertyKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_RequiredPropertyKey() {
  return new QMetaType(QMetaType::fromType<RequiredPropertyKey>());
}
