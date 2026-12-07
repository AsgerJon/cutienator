//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlmetatypedata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlmetatypedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlMetaTypeData::Type::~Type()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlMetaTypeData4TypeD1Ev(QQmlMetaTypeData::Type *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmltype_p.h>
#include <QtCore/qlist.h>

//  QQmlMetaTypeData::Type::Type()
extern "C" Q_DECL_EXPORT
QQmlMetaTypeData::Type *ritual_ZN16QQmlMetaTypeData4TypeC1Ev() {
  return new QQmlMetaTypeData::Type();
}

//  QQmlMetaTypeData::Type::Type(const QQmlMetaTypeData::Type &other)
extern "C" Q_DECL_EXPORT
QQmlMetaTypeData::Type *ritual_ZN16QQmlMetaTypeData4TypeC1ERKS0_(
    const QQmlMetaTypeData::Type *other) {
  return new QQmlMetaTypeData::Type(*other);
}

//  reads the data member QQmlType QQmlMetaTypeData::Type::type
extern "C" Q_DECL_EXPORT
QQmlType *ritual_get_16QQmlMetaTypeData4Type4type(
    QQmlMetaTypeData::Type *self) {
  return &self->type;
}

//  writes the data member QQmlType QQmlMetaTypeData::Type::type
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlMetaTypeData4Type4type(
    QQmlMetaTypeData::Type *self,
    const QQmlType *value) {
  self->type = *value;
}

//  QList<QQmlMetaTypeData::Type>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlMetaTypeData::Type> *ritual_list_make_QQmlMetaTypeData__Type() {
  return new QList<QQmlMetaTypeData::Type>();
}

//  void QList<QQmlMetaTypeData::Type>::append(const QQmlMetaTypeData::Type
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlMetaTypeData__Type(
    QList<QQmlMetaTypeData::Type> *self,
    const QQmlMetaTypeData::Type *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlMetaTypeData::Type>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlMetaTypeData__Type(
    const QList<QQmlMetaTypeData::Type> *self) {
  return self->size();
}

//  const QQmlMetaTypeData::Type &QList<QQmlMetaTypeData::Type>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQmlMetaTypeData::Type *ritual_list_at_QQmlMetaTypeData__Type(
    const QList<QQmlMetaTypeData::Type> *self,
    long long index) {
  return new QQmlMetaTypeData::Type(self->at(index));
}

//  QList<QQmlMetaTypeData::Type>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlMetaTypeData__Type(
    QList<QQmlMetaTypeData::Type> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlMetaTypeData::Type, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlMetaTypeData_Type() {
  return new QMetaType(QMetaType::fromType<QQmlMetaTypeData::Type>());
}

//  the QMetaType of QList<QQmlMetaTypeData::Type>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlMetaTypeData__Type() {
  return new QMetaType(QMetaType::fromType<QList<QQmlMetaTypeData::Type>>());
}

//  the QMetaSequence of QList<QQmlMetaTypeData::Type>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlMetaTypeData__Type() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlMetaTypeData::Type>>());
}
