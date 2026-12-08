//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlimport_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlimport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlImports::ScriptReference::~ScriptReference()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlImports15ScriptReferenceD1Ev(
    QQmlImports::ScriptReference *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qlist.h>

//  QQmlImports::ScriptReference::ScriptReference()
extern "C" Q_DECL_EXPORT
QQmlImports::ScriptReference *ritual_ZN11QQmlImports15ScriptReferenceC1Ev() {
  return new QQmlImports::ScriptReference();
}

//  QQmlImports::ScriptReference::ScriptReference(const
//      QQmlImports::ScriptReference &other)
extern "C" Q_DECL_EXPORT
QQmlImports::ScriptReference *ritual_ZN11QQmlImports15ScriptReferenceC1ERKS0_(
    const QQmlImports::ScriptReference *other) {
  return new QQmlImports::ScriptReference(*other);
}

//  reads the data member QString QQmlImports::ScriptReference::nameSpace
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlImports15ScriptReference9nameSpace(
    QQmlImports::ScriptReference *self) {
  return new QString(self->nameSpace);
}

//  writes the data member QString QQmlImports::ScriptReference::nameSpace
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlImports15ScriptReference9nameSpace(
    QQmlImports::ScriptReference *self,
    const QString *value) {
  self->nameSpace = *value;
}

//  reads the data member QString QQmlImports::ScriptReference::qualifier
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlImports15ScriptReference9qualifier(
    QQmlImports::ScriptReference *self) {
  return new QString(self->qualifier);
}

//  writes the data member QString QQmlImports::ScriptReference::qualifier
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlImports15ScriptReference9qualifier(
    QQmlImports::ScriptReference *self,
    const QString *value) {
  self->qualifier = *value;
}

//  reads the data member QUrl QQmlImports::ScriptReference::fileName
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_11QQmlImports15ScriptReference8fileName(
    QQmlImports::ScriptReference *self) {
  return &self->fileName;
}

//  writes the data member QUrl QQmlImports::ScriptReference::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlImports15ScriptReference8fileName(
    QQmlImports::ScriptReference *self,
    const QUrl *value) {
  self->fileName = *value;
}

//  reads the data member QUrl QQmlImports::ScriptReference::location
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_11QQmlImports15ScriptReference8location(
    QQmlImports::ScriptReference *self) {
  return &self->location;
}

//  writes the data member QUrl QQmlImports::ScriptReference::location
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlImports15ScriptReference8location(
    QQmlImports::ScriptReference *self,
    const QUrl *value) {
  self->location = *value;
}

//  QList<QQmlImports::ScriptReference>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlImports::ScriptReference> *ritual_list_make_QQmlImports__ScriptReference() {
  return new QList<QQmlImports::ScriptReference>();
}

//  void QList<QQmlImports::ScriptReference>::append(const
//      QQmlImports::ScriptReference &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlImports__ScriptReference(
    QList<QQmlImports::ScriptReference> *self,
    const QQmlImports::ScriptReference *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlImports::ScriptReference>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlImports__ScriptReference(
    const QList<QQmlImports::ScriptReference> *self) {
  return self->size();
}

//  const QQmlImports::ScriptReference
//      &QList<QQmlImports::ScriptReference>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlImports::ScriptReference *ritual_list_at_QQmlImports__ScriptReference(
    const QList<QQmlImports::ScriptReference> *self,
    long long index) {
  return new QQmlImports::ScriptReference(self->at(index));
}

//  QList<QQmlImports::ScriptReference>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlImports__ScriptReference(
    QList<QQmlImports::ScriptReference> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlImports::ScriptReference, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlImports_ScriptReference() {
  return new QMetaType(QMetaType::fromType<QQmlImports::ScriptReference>());
}

//  the QMetaType of QList<QQmlImports::ScriptReference>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlImports__ScriptReference() {
  return new QMetaType(QMetaType::fromType<QList<QQmlImports::ScriptReference>>());
}

//  the QMetaSequence of QList<QQmlImports::ScriptReference>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlImports__ScriptReference() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlImports::ScriptReference>>());
}
