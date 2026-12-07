//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlmetatypedata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlmetatypedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlMetaTypeData::CompositeMetaTypes::~CompositeMetaTypes()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlMetaTypeData18CompositeMetaTypesD1Ev(
    QQmlMetaTypeData::CompositeMetaTypes *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlMetaTypeData::CompositeMetaTypes::CompositeMetaTypes()
extern "C" Q_DECL_EXPORT
QQmlMetaTypeData::CompositeMetaTypes *ritual_ZN16QQmlMetaTypeData18CompositeMetaTypesC1Ev() {
  return new QQmlMetaTypeData::CompositeMetaTypes();
}

//  QQmlMetaTypeData::CompositeMetaTypes::CompositeMetaTypes(const
//      QQmlMetaTypeData::CompositeMetaTypes &other)
extern "C" Q_DECL_EXPORT
QQmlMetaTypeData::CompositeMetaTypes *ritual_ZN16QQmlMetaTypeData18CompositeMetaTypesC1ERKS0_(
    const QQmlMetaTypeData::CompositeMetaTypes *other) {
  return new QQmlMetaTypeData::CompositeMetaTypes(*other);
}

//  reads the data member QQmlMetaTypeInterface *
//      QQmlMetaTypeData::CompositeMetaTypes::type
extern "C" Q_DECL_EXPORT
QQmlMetaTypeInterface *ritual_get_16QQmlMetaTypeData18CompositeMetaTypes4type(
    QQmlMetaTypeData::CompositeMetaTypes *self) {
  return self->type;
}

//  writes the data member QQmlMetaTypeInterface *
//      QQmlMetaTypeData::CompositeMetaTypes::type
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlMetaTypeData18CompositeMetaTypes4type(
    QQmlMetaTypeData::CompositeMetaTypes *self,
    QQmlMetaTypeInterface *value) {
  self->type = value;
}

//  reads the data member QQmlListMetaTypeInterface *
//      QQmlMetaTypeData::CompositeMetaTypes::listType
extern "C" Q_DECL_EXPORT
QQmlListMetaTypeInterface *ritual_get_16QQmlMetaTypeData18CompositeMetaTypes8listType(
    QQmlMetaTypeData::CompositeMetaTypes *self) {
  return self->listType;
}

//  writes the data member QQmlListMetaTypeInterface *
//      QQmlMetaTypeData::CompositeMetaTypes::listType
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlMetaTypeData18CompositeMetaTypes8listType(
    QQmlMetaTypeData::CompositeMetaTypes *self,
    QQmlListMetaTypeInterface *value) {
  self->listType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlMetaTypeData::CompositeMetaTypes, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlMetaTypeData_CompositeMetaTypes() {
  return new QMetaType(QMetaType::fromType<QQmlMetaTypeData::CompositeMetaTypes>());
}
