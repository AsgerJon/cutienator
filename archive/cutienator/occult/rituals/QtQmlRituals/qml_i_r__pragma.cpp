//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QmlIR::Pragma::~Pragma()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR6PragmaD1Ev(QmlIR::Pragma *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4compileddata_p.h>
#include <QtCore/qlist.h>

//  QmlIR::Pragma::Pragma()
extern "C" Q_DECL_EXPORT
QmlIR::Pragma *ritual_ZN5QmlIR6PragmaC1Ev() {
  return new QmlIR::Pragma();
}

//  QmlIR::Pragma::Pragma(const QmlIR::Pragma &other)
extern "C" Q_DECL_EXPORT
QmlIR::Pragma *ritual_ZN5QmlIR6PragmaC1ERKS0_(const QmlIR::Pragma *other) {
  return new QmlIR::Pragma(*other);
}

//  reads the data member PragmaType QmlIR::Pragma::type
extern "C" Q_DECL_EXPORT
QmlIR::Pragma::PragmaType ritual_get_5QmlIR6Pragma4type(
    QmlIR::Pragma *self) {
  return self->type;
}

//  writes the data member PragmaType QmlIR::Pragma::type
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR6Pragma4type(
    QmlIR::Pragma *self,
    QmlIR::Pragma::PragmaType value) {
  self->type = value;
}

//  reads the data member QV4::CompiledData::Location QmlIR::Pragma::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_5QmlIR6Pragma8location(
    QmlIR::Pragma *self) {
  return &self->location;
}

//  writes the data member QV4::CompiledData::Location
//      QmlIR::Pragma::location
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR6Pragma8location(
    QmlIR::Pragma *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  QList<QmlIR::Pragma *>::QList()
extern "C" Q_DECL_EXPORT
QList<QmlIR::Pragma *> *ritual_list_make_QmlIR__Pragma_ptr() {
  return new QList<QmlIR::Pragma *>();
}

//  void QList<QmlIR::Pragma *>::append(const QmlIR::Pragma * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QmlIR__Pragma_ptr(
    QList<QmlIR::Pragma *> *self,
    QmlIR::Pragma *element) {
  self->append(element);
}

//  qsizetype QList<QmlIR::Pragma *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QmlIR__Pragma_ptr(
    const QList<QmlIR::Pragma *> *self) {
  return self->size();
}

//  const QmlIR::Pragma * &QList<QmlIR::Pragma *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QmlIR::Pragma *ritual_list_at_QmlIR__Pragma_ptr(
    const QList<QmlIR::Pragma *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QmlIR::Pragma *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QmlIR__Pragma_ptr(QList<QmlIR::Pragma *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::Pragma, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_Pragma() {
  return new QMetaType(QMetaType::fromType<QmlIR::Pragma>());
}

//  the QMetaType of QList<QmlIR::Pragma *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QmlIR__Pragma_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QmlIR::Pragma *>>());
}

//  the QMetaSequence of QList<QmlIR::Pragma *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QmlIR__Pragma_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QmlIR::Pragma *>>());
}
