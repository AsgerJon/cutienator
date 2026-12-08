//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlscriptblob_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlscriptblob_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlScriptBlob::ScriptReference::~ScriptReference()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlScriptBlob15ScriptReferenceD1Ev(
    QQmlScriptBlob::ScriptReference *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4compileddata_p.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QQmlScriptBlob::ScriptReference::ScriptReference()
extern "C" Q_DECL_EXPORT
QQmlScriptBlob::ScriptReference *ritual_ZN14QQmlScriptBlob15ScriptReferenceC1Ev() {
  return new QQmlScriptBlob::ScriptReference();
}

//  QQmlScriptBlob::ScriptReference::ScriptReference(const
//      QQmlScriptBlob::ScriptReference &other)
extern "C" Q_DECL_EXPORT
QQmlScriptBlob::ScriptReference *ritual_ZN14QQmlScriptBlob15ScriptReferenceC1ERKS0_(
    const QQmlScriptBlob::ScriptReference *other) {
  return new QQmlScriptBlob::ScriptReference(*other);
}

//  reads the data member QV4::CompiledData::Location
//      QQmlScriptBlob::ScriptReference::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_14QQmlScriptBlob15ScriptReference8location(
    QQmlScriptBlob::ScriptReference *self) {
  return &self->location;
}

//  writes the data member QV4::CompiledData::Location
//      QQmlScriptBlob::ScriptReference::location
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlScriptBlob15ScriptReference8location(
    QQmlScriptBlob::ScriptReference *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  reads the data member QString QQmlScriptBlob::ScriptReference::qualifier
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQmlScriptBlob15ScriptReference9qualifier(
    QQmlScriptBlob::ScriptReference *self) {
  return new QString(self->qualifier);
}

//  writes the data member QString QQmlScriptBlob::ScriptReference::qualifier
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlScriptBlob15ScriptReference9qualifier(
    QQmlScriptBlob::ScriptReference *self,
    const QString *value) {
  self->qualifier = *value;
}

//  reads the data member QString QQmlScriptBlob::ScriptReference::nameSpace
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQmlScriptBlob15ScriptReference9nameSpace(
    QQmlScriptBlob::ScriptReference *self) {
  return new QString(self->nameSpace);
}

//  writes the data member QString QQmlScriptBlob::ScriptReference::nameSpace
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlScriptBlob15ScriptReference9nameSpace(
    QQmlScriptBlob::ScriptReference *self,
    const QString *value) {
  self->nameSpace = *value;
}

//  QList<QQmlScriptBlob::ScriptReference>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlScriptBlob::ScriptReference> *ritual_list_make_QQmlScriptBlob__ScriptReference() {
  return new QList<QQmlScriptBlob::ScriptReference>();
}

//  void QList<QQmlScriptBlob::ScriptReference>::append(const
//      QQmlScriptBlob::ScriptReference &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlScriptBlob__ScriptReference(
    QList<QQmlScriptBlob::ScriptReference> *self,
    const QQmlScriptBlob::ScriptReference *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlScriptBlob::ScriptReference>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlScriptBlob__ScriptReference(
    const QList<QQmlScriptBlob::ScriptReference> *self) {
  return self->size();
}

//  const QQmlScriptBlob::ScriptReference
//      &QList<QQmlScriptBlob::ScriptReference>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlScriptBlob::ScriptReference *ritual_list_at_QQmlScriptBlob__ScriptReference(
    const QList<QQmlScriptBlob::ScriptReference> *self,
    long long index) {
  return new QQmlScriptBlob::ScriptReference(self->at(index));
}

//  QList<QQmlScriptBlob::ScriptReference>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlScriptBlob__ScriptReference(
    QList<QQmlScriptBlob::ScriptReference> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlScriptBlob::ScriptReference, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlScriptBlob_ScriptReference() {
  return new QMetaType(QMetaType::fromType<QQmlScriptBlob::ScriptReference>());
}

//  the QMetaType of QList<QQmlScriptBlob::ScriptReference>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlScriptBlob__ScriptReference() {
  return new QMetaType(QMetaType::fromType<QList<QQmlScriptBlob::ScriptReference>>());
}

//  the QMetaSequence of QList<QQmlScriptBlob::ScriptReference>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlScriptBlob__ScriptReference() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlScriptBlob::ScriptReference>>());
}
