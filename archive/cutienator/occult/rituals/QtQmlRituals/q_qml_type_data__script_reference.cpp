//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypedata_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: QQmlRefPointer needs the complete
//  'QQmlScriptBlob', so its header is included. The compiler refused the
//  file for the incomplete type. Kept as it is when the generator runs
//  again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#include <QtQml/private/qqmlscriptblob_p.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlTypeData::ScriptReference::~ScriptReference()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlTypeData15ScriptReferenceD1Ev(
    QQmlTypeData::ScriptReference *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtQml/private/qv4compileddata_p.h>
#include <QtCore/qlist.h>

//  QQmlTypeData::ScriptReference::ScriptReference()
extern "C" Q_DECL_EXPORT
QQmlTypeData::ScriptReference *ritual_ZN12QQmlTypeData15ScriptReferenceC1Ev() {
  return new QQmlTypeData::ScriptReference();
}

//  QQmlTypeData::ScriptReference::ScriptReference(const
//      QQmlTypeData::ScriptReference &other)
extern "C" Q_DECL_EXPORT
QQmlTypeData::ScriptReference *ritual_ZN12QQmlTypeData15ScriptReferenceC1ERKS0_(
    const QQmlTypeData::ScriptReference *other) {
  return new QQmlTypeData::ScriptReference(*other);
}

//  reads the data member QString QQmlTypeData::ScriptReference::qualifier
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QQmlTypeData15ScriptReference9qualifier(
    QQmlTypeData::ScriptReference *self) {
  return new QString(self->qualifier);
}

//  writes the data member QString QQmlTypeData::ScriptReference::qualifier
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlTypeData15ScriptReference9qualifier(
    QQmlTypeData::ScriptReference *self,
    const QString *value) {
  self->qualifier = *value;
}

//  reads the data member QV4::CompiledData::Location
//      QQmlTypeData::ScriptReference::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_12QQmlTypeData15ScriptReference8location(
    QQmlTypeData::ScriptReference *self) {
  return &self->location;
}

//  writes the data member QV4::CompiledData::Location
//      QQmlTypeData::ScriptReference::location
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlTypeData15ScriptReference8location(
    QQmlTypeData::ScriptReference *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  QList<QQmlTypeData::ScriptReference>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlTypeData::ScriptReference> *ritual_list_make_QQmlTypeData__ScriptReference() {
  return new QList<QQmlTypeData::ScriptReference>();
}

//  void QList<QQmlTypeData::ScriptReference>::append(const
//      QQmlTypeData::ScriptReference &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlTypeData__ScriptReference(
    QList<QQmlTypeData::ScriptReference> *self,
    const QQmlTypeData::ScriptReference *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlTypeData::ScriptReference>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlTypeData__ScriptReference(
    const QList<QQmlTypeData::ScriptReference> *self) {
  return self->size();
}

//  const QQmlTypeData::ScriptReference
//      &QList<QQmlTypeData::ScriptReference>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlTypeData::ScriptReference *ritual_list_at_QQmlTypeData__ScriptReference(
    const QList<QQmlTypeData::ScriptReference> *self,
    long long index) {
  return new QQmlTypeData::ScriptReference(self->at(index));
}

//  QList<QQmlTypeData::ScriptReference>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlTypeData__ScriptReference(
    QList<QQmlTypeData::ScriptReference> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypeData::ScriptReference, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypeData_ScriptReference() {
  return new QMetaType(QMetaType::fromType<QQmlTypeData::ScriptReference>());
}

//  the QMetaType of QList<QQmlTypeData::ScriptReference>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlTypeData__ScriptReference() {
  return new QMetaType(QMetaType::fromType<QList<QQmlTypeData::ScriptReference>>());
}

//  the QMetaSequence of QList<QQmlTypeData::ScriptReference>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlTypeData__ScriptReference() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlTypeData::ScriptReference>>());
}
