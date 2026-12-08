//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypedata_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlcomponentandaliasresolver_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmlirbuilder_p.h>
#include <QtQml/private/qqmlirloader_p.h>
#include <QtQml/private/qqmlpropertycachecreator_p.h>
#include <QtQml/private/qqmlpropertyvalidator_p.h>
#include <QtQml/private/qqmlscriptblob_p.h>
#include <QtQml/private/qqmlscriptdata_p.h>
#include <QtQml/private/qqmltypecompiler_p.h>
#include <QtQml/private/qqmltypedata_p.h>
#include <QtQml/private/qqmltypeloaderqmldircontent_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qcryptographichash.h>
#include <memory>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmltypedata.cpp, line 26, as _ZNK12QQmlTypeData13TypeReference13qualifiedNameEv
inline QString QQmlTypeData::TypeReference::qualifiedName() const
{
    QString result;
    if (!prefix.isEmpty()) {
        result = prefix + QLatin1Char('.');
    }
    result.append(type.qmlTypeName());
    return result;
}
//  -----------------------------------------------------------------------

//  QString QQmlTypeData::TypeReference::qualifiedName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QQmlTypeData13TypeReference13qualifiedNameEv(
    const QQmlTypeData::TypeReference *self) {
  return new QString(self->qualifiedName());
}

//  QQmlTypeData::TypeReference::~TypeReference()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QQmlTypeData13TypeReferenceD1Ev(
    QQmlTypeData::TypeReference *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmltype_p.h>
#include <QtQml/private/qv4compileddata_p.h>
#include <QtCore/qtyperevision.h>
#include <QtCore/qlist.h>

//  QQmlTypeData::TypeReference::TypeReference()
extern "C" Q_DECL_EXPORT
QQmlTypeData::TypeReference *ritual_ZN12QQmlTypeData13TypeReferenceC1Ev() {
  return new QQmlTypeData::TypeReference();
}

//  QQmlTypeData::TypeReference::TypeReference(const
//      QQmlTypeData::TypeReference &other)
extern "C" Q_DECL_EXPORT
QQmlTypeData::TypeReference *ritual_ZN12QQmlTypeData13TypeReferenceC1ERKS0_(
    const QQmlTypeData::TypeReference *other) {
  return new QQmlTypeData::TypeReference(*other);
}

//  reads the data member QString QQmlTypeData::TypeReference::prefix
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QQmlTypeData13TypeReference6prefix(
    QQmlTypeData::TypeReference *self) {
  return new QString(self->prefix);
}

//  writes the data member QString QQmlTypeData::TypeReference::prefix
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlTypeData13TypeReference6prefix(
    QQmlTypeData::TypeReference *self,
    const QString *value) {
  self->prefix = *value;
}

//  reads the data member QQmlType QQmlTypeData::TypeReference::type
extern "C" Q_DECL_EXPORT
QQmlType *ritual_get_12QQmlTypeData13TypeReference4type(
    QQmlTypeData::TypeReference *self) {
  return &self->type;
}

//  writes the data member QQmlType QQmlTypeData::TypeReference::type
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlTypeData13TypeReference4type(
    QQmlTypeData::TypeReference *self,
    const QQmlType *value) {
  self->type = *value;
}

//  reads the data member QV4::CompiledData::Location
//      QQmlTypeData::TypeReference::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_12QQmlTypeData13TypeReference8location(
    QQmlTypeData::TypeReference *self) {
  return &self->location;
}

//  writes the data member QV4::CompiledData::Location
//      QQmlTypeData::TypeReference::location
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlTypeData13TypeReference8location(
    QQmlTypeData::TypeReference *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  reads the data member QTypeRevision QQmlTypeData::TypeReference::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_12QQmlTypeData13TypeReference7version(
    QQmlTypeData::TypeReference *self) {
  return &self->version;
}

//  writes the data member QTypeRevision QQmlTypeData::TypeReference::version
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlTypeData13TypeReference7version(
    QQmlTypeData::TypeReference *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member bool QQmlTypeData::TypeReference::selfReference
extern "C" Q_DECL_EXPORT
bool ritual_get_12QQmlTypeData13TypeReference13selfReference(
    QQmlTypeData::TypeReference *self) {
  return self->selfReference;
}

//  writes the data member bool QQmlTypeData::TypeReference::selfReference
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlTypeData13TypeReference13selfReference(
    QQmlTypeData::TypeReference *self,
    bool value) {
  self->selfReference = value;
}

//  reads the data member bool QQmlTypeData::TypeReference::needsCreation
extern "C" Q_DECL_EXPORT
bool ritual_get_12QQmlTypeData13TypeReference13needsCreation(
    QQmlTypeData::TypeReference *self) {
  return self->needsCreation;
}

//  writes the data member bool QQmlTypeData::TypeReference::needsCreation
extern "C" Q_DECL_EXPORT
void ritual_set_12QQmlTypeData13TypeReference13needsCreation(
    QQmlTypeData::TypeReference *self,
    bool value) {
  self->needsCreation = value;
}

//  QList<QQmlTypeData::TypeReference>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlTypeData::TypeReference> *ritual_list_make_QQmlTypeData__TypeReference() {
  return new QList<QQmlTypeData::TypeReference>();
}

//  void QList<QQmlTypeData::TypeReference>::append(const
//      QQmlTypeData::TypeReference &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlTypeData__TypeReference(
    QList<QQmlTypeData::TypeReference> *self,
    const QQmlTypeData::TypeReference *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlTypeData::TypeReference>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlTypeData__TypeReference(
    const QList<QQmlTypeData::TypeReference> *self) {
  return self->size();
}

//  const QQmlTypeData::TypeReference
//      &QList<QQmlTypeData::TypeReference>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlTypeData::TypeReference *ritual_list_at_QQmlTypeData__TypeReference(
    const QList<QQmlTypeData::TypeReference> *self,
    long long index) {
  return new QQmlTypeData::TypeReference(self->at(index));
}

//  QList<QQmlTypeData::TypeReference>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlTypeData__TypeReference(
    QList<QQmlTypeData::TypeReference> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypeData::TypeReference, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypeData_TypeReference() {
  return new QMetaType(QMetaType::fromType<QQmlTypeData::TypeReference>());
}

//  the QMetaType of QList<QQmlTypeData::TypeReference>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlTypeData__TypeReference() {
  return new QMetaType(QMetaType::fromType<QList<QQmlTypeData::TypeReference>>());
}

//  the QMetaSequence of QList<QQmlTypeData::TypeReference>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlTypeData__TypeReference() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlTypeData::TypeReference>>());
}
