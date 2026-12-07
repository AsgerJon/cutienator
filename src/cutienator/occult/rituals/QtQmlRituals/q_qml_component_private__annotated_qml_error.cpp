//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlcomponent_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlcomponent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/qqmlerror.h>

//  QQmlComponentPrivate::AnnotatedQmlError::AnnotatedQmlError()
extern "C" Q_DECL_EXPORT
QQmlComponentPrivate::AnnotatedQmlError *ritual_ZN20QQmlComponentPrivate17AnnotatedQmlErrorC1Ev() {
  return new QQmlComponentPrivate::AnnotatedQmlError();
}

//  QQmlComponentPrivate::AnnotatedQmlError::AnnotatedQmlError(QQmlError
//      error)
extern "C" Q_DECL_EXPORT
QQmlComponentPrivate::AnnotatedQmlError *ritual_ZN20QQmlComponentPrivate17AnnotatedQmlErrorC1E9QQmlError(
    const QQmlError *error) {
  return new QQmlComponentPrivate::AnnotatedQmlError(*error);
}

//  QQmlComponentPrivate::AnnotatedQmlError::AnnotatedQmlError(QQmlError
//      error, bool transient)
extern "C" Q_DECL_EXPORT
QQmlComponentPrivate::AnnotatedQmlError *ritual_ZN20QQmlComponentPrivate17AnnotatedQmlErrorC1E9QQmlErrorb(
    const QQmlError *error,
    bool transient) {
  return new QQmlComponentPrivate::AnnotatedQmlError(*error, transient);
}

//  QQmlComponentPrivate::AnnotatedQmlError::~AnnotatedQmlError()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlComponentPrivate17AnnotatedQmlErrorD1Ev(
    QQmlComponentPrivate::AnnotatedQmlError *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlComponentPrivate::AnnotatedQmlError::AnnotatedQmlError(const
//      QQmlComponentPrivate::AnnotatedQmlError &other)
extern "C" Q_DECL_EXPORT
QQmlComponentPrivate::AnnotatedQmlError *ritual_ZN20QQmlComponentPrivate17AnnotatedQmlErrorC1ERKS0_(
    const QQmlComponentPrivate::AnnotatedQmlError *other) {
  return new QQmlComponentPrivate::AnnotatedQmlError(*other);
}

//  reads the data member QQmlError
//      QQmlComponentPrivate::AnnotatedQmlError::error
extern "C" Q_DECL_EXPORT
QQmlError *ritual_get_20QQmlComponentPrivate17AnnotatedQmlError5error(
    QQmlComponentPrivate::AnnotatedQmlError *self) {
  return &self->error;
}

//  writes the data member QQmlError
//      QQmlComponentPrivate::AnnotatedQmlError::error
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlComponentPrivate17AnnotatedQmlError5error(
    QQmlComponentPrivate::AnnotatedQmlError *self,
    const QQmlError *value) {
  self->error = *value;
}

//  reads the data member bool
//      QQmlComponentPrivate::AnnotatedQmlError::isTransient
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQmlComponentPrivate17AnnotatedQmlError11isTransient(
    QQmlComponentPrivate::AnnotatedQmlError *self) {
  return self->isTransient;
}

//  writes the data member bool
//      QQmlComponentPrivate::AnnotatedQmlError::isTransient
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlComponentPrivate17AnnotatedQmlError11isTransient(
    QQmlComponentPrivate::AnnotatedQmlError *self,
    bool value) {
  self->isTransient = value;
}

//  QList<QQmlComponentPrivate::AnnotatedQmlError>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlComponentPrivate::AnnotatedQmlError> *ritual_list_make_QQmlComponentPrivate__AnnotatedQmlError() {
  return new QList<QQmlComponentPrivate::AnnotatedQmlError>();
}

//  void QList<QQmlComponentPrivate::AnnotatedQmlError>::append(const
//      QQmlComponentPrivate::AnnotatedQmlError &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlComponentPrivate__AnnotatedQmlError(
    QList<QQmlComponentPrivate::AnnotatedQmlError> *self,
    const QQmlComponentPrivate::AnnotatedQmlError *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlComponentPrivate::AnnotatedQmlError>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlComponentPrivate__AnnotatedQmlError(
    const QList<QQmlComponentPrivate::AnnotatedQmlError> *self) {
  return self->size();
}

//  const QQmlComponentPrivate::AnnotatedQmlError
//      &QList<QQmlComponentPrivate::AnnotatedQmlError>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlComponentPrivate::AnnotatedQmlError *ritual_list_at_QQmlComponentPrivate__AnnotatedQmlError(
    const QList<QQmlComponentPrivate::AnnotatedQmlError> *self,
    long long index) {
  return new QQmlComponentPrivate::AnnotatedQmlError(self->at(index));
}

//  QList<QQmlComponentPrivate::AnnotatedQmlError>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlComponentPrivate__AnnotatedQmlError(
    QList<QQmlComponentPrivate::AnnotatedQmlError> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlComponentPrivate::AnnotatedQmlError, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlComponentPrivate_AnnotatedQmlError() {
  return new QMetaType(QMetaType::fromType<QQmlComponentPrivate::AnnotatedQmlError>());
}

//  the QMetaType of QList<QQmlComponentPrivate::AnnotatedQmlError>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlComponentPrivate__AnnotatedQmlError() {
  return new QMetaType(QMetaType::fromType<QList<QQmlComponentPrivate::AnnotatedQmlError>>());
}

//  the QMetaSequence of QList<QQmlComponentPrivate::AnnotatedQmlError>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlComponentPrivate__AnnotatedQmlError() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlComponentPrivate::AnnotatedQmlError>>());
}
