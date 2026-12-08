//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlimport_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlimport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlImports::CompositeSingletonReference::~CompositeSingletonReference()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlImports27CompositeSingletonReferenceD1Ev(
    QQmlImports::CompositeSingletonReference *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qtyperevision.h>
#include <QtCore/qlist.h>

//  QQmlImports::CompositeSingletonReference::CompositeSingletonReference()
extern "C" Q_DECL_EXPORT
QQmlImports::CompositeSingletonReference *ritual_ZN11QQmlImports27CompositeSingletonReferenceC1Ev() {
  return new QQmlImports::CompositeSingletonReference();
}

//  QQmlImports::CompositeSingletonReference::CompositeSingletonReference(con
//      st QQmlImports::CompositeSingletonReference &other)
extern "C" Q_DECL_EXPORT
QQmlImports::CompositeSingletonReference *ritual_ZN11QQmlImports27CompositeSingletonReferenceC1ERKS0_(
    const QQmlImports::CompositeSingletonReference *other) {
  return new QQmlImports::CompositeSingletonReference(*other);
}

//  reads the data member QString
//      QQmlImports::CompositeSingletonReference::typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlImports27CompositeSingletonReference8typeName(
    QQmlImports::CompositeSingletonReference *self) {
  return new QString(self->typeName);
}

//  writes the data member QString
//      QQmlImports::CompositeSingletonReference::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlImports27CompositeSingletonReference8typeName(
    QQmlImports::CompositeSingletonReference *self,
    const QString *value) {
  self->typeName = *value;
}

//  reads the data member QString
//      QQmlImports::CompositeSingletonReference::prefix
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlImports27CompositeSingletonReference6prefix(
    QQmlImports::CompositeSingletonReference *self) {
  return new QString(self->prefix);
}

//  writes the data member QString
//      QQmlImports::CompositeSingletonReference::prefix
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlImports27CompositeSingletonReference6prefix(
    QQmlImports::CompositeSingletonReference *self,
    const QString *value) {
  self->prefix = *value;
}

//  reads the data member QTypeRevision
//      QQmlImports::CompositeSingletonReference::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlImports27CompositeSingletonReference7version(
    QQmlImports::CompositeSingletonReference *self) {
  return &self->version;
}

//  writes the data member QTypeRevision
//      QQmlImports::CompositeSingletonReference::version
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlImports27CompositeSingletonReference7version(
    QQmlImports::CompositeSingletonReference *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  QList<QQmlImports::CompositeSingletonReference>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlImports::CompositeSingletonReference> *ritual_list_make_QQmlImports__CompositeSingletonReference() {
  return new QList<QQmlImports::CompositeSingletonReference>();
}

//  void QList<QQmlImports::CompositeSingletonReference>::append(const
//      QQmlImports::CompositeSingletonReference &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlImports__CompositeSingletonReference(
    QList<QQmlImports::CompositeSingletonReference> *self,
    const QQmlImports::CompositeSingletonReference *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlImports::CompositeSingletonReference>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlImports__CompositeSingletonReference(
    const QList<QQmlImports::CompositeSingletonReference> *self) {
  return self->size();
}

//  const QQmlImports::CompositeSingletonReference
//      &QList<QQmlImports::CompositeSingletonReference>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlImports::CompositeSingletonReference *ritual_list_at_QQmlImports__CompositeSingletonReference(
    const QList<QQmlImports::CompositeSingletonReference> *self,
    long long index) {
  return new QQmlImports::CompositeSingletonReference(self->at(index));
}

//  QList<QQmlImports::CompositeSingletonReference>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlImports__CompositeSingletonReference(
    QList<QQmlImports::CompositeSingletonReference> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlImports::CompositeSingletonReference, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlImports_CompositeSingletonReference() {
  return new QMetaType(QMetaType::fromType<QQmlImports::CompositeSingletonReference>());
}

//  the QMetaType of QList<QQmlImports::CompositeSingletonReference>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlImports__CompositeSingletonReference() {
  return new QMetaType(QMetaType::fromType<QList<QQmlImports::CompositeSingletonReference>>());
}

//  the QMetaSequence of QList<QQmlImports::CompositeSingletonReference>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlImports__CompositeSingletonReference() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlImports::CompositeSingletonReference>>());
}
