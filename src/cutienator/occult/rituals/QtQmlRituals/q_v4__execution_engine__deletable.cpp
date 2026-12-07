//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4engine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4engine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::ExecutionEngine::Deletable::~Deletable()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV415ExecutionEngine9DeletableD1Ev(
    QV4::ExecutionEngine::Deletable *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QV4::ExecutionEngine::Deletable::Deletable()
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine::Deletable *ritual_ZN3QV415ExecutionEngine9DeletableC1Ev() {
  return new QV4::ExecutionEngine::Deletable();
}

//  QV4::ExecutionEngine::Deletable::Deletable(const
//      QV4::ExecutionEngine::Deletable &other)
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine::Deletable *ritual_ZN3QV415ExecutionEngine9DeletableC1ERKS1_(
    const QV4::ExecutionEngine::Deletable *other) {
  return new QV4::ExecutionEngine::Deletable(*other);
}

//  QList<QV4::ExecutionEngine::Deletable *>::QList()
extern "C" Q_DECL_EXPORT
QList<QV4::ExecutionEngine::Deletable *> *ritual_list_make_QV4__ExecutionEngine__Deletable_ptr() {
  return new QList<QV4::ExecutionEngine::Deletable *>();
}

//  void QList<QV4::ExecutionEngine::Deletable *>::append(const
//      QV4::ExecutionEngine::Deletable * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QV4__ExecutionEngine__Deletable_ptr(
    QList<QV4::ExecutionEngine::Deletable *> *self,
    QV4::ExecutionEngine::Deletable *element) {
  self->append(element);
}

//  qsizetype QList<QV4::ExecutionEngine::Deletable *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QV4__ExecutionEngine__Deletable_ptr(
    const QList<QV4::ExecutionEngine::Deletable *> *self) {
  return self->size();
}

//  const QV4::ExecutionEngine::Deletable *
//      &QList<QV4::ExecutionEngine::Deletable *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine::Deletable *ritual_list_at_QV4__ExecutionEngine__Deletable_ptr(
    const QList<QV4::ExecutionEngine::Deletable *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QV4::ExecutionEngine::Deletable *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QV4__ExecutionEngine__Deletable_ptr(
    QList<QV4::ExecutionEngine::Deletable *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::ExecutionEngine::Deletable, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_ExecutionEngine_Deletable() {
  return new QMetaType(QMetaType::fromType<QV4::ExecutionEngine::Deletable>());
}

//  the QMetaType of QList<QV4::ExecutionEngine::Deletable *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QV4__ExecutionEngine__Deletable_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QV4::ExecutionEngine::Deletable *>>());
}

//  the QMetaSequence of QList<QV4::ExecutionEngine::Deletable *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QV4__ExecutionEngine__Deletable_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QV4::ExecutionEngine::Deletable *>>());
}
