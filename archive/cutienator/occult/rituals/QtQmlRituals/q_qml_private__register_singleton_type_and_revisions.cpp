//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::RegisterSingletonTypeAndRevisions::~RegisterSingletonTypeAnd
//      Revisions()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate33RegisterSingletonTypeAndRevisionsD1Ev(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qtyperevision.h>
#include <QtCore/qmetatype.h>

//  QQmlPrivate::RegisterSingletonTypeAndRevisions::RegisterSingletonTypeAndR
//      evisions()
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterSingletonTypeAndRevisions *ritual_ZN11QQmlPrivate33RegisterSingletonTypeAndRevisionsC1Ev() {
  return new QQmlPrivate::RegisterSingletonTypeAndRevisions();
}

//  QQmlPrivate::RegisterSingletonTypeAndRevisions::RegisterSingletonTypeAndR
//      evisions(const QQmlPrivate::RegisterSingletonTypeAndRevisions &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterSingletonTypeAndRevisions *ritual_ZN11QQmlPrivate33RegisterSingletonTypeAndRevisionsC1ERKS0_(
    const QQmlPrivate::RegisterSingletonTypeAndRevisions *other) {
  return new QQmlPrivate::RegisterSingletonTypeAndRevisions(*other);
}

//  reads the data member int
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::structVersion
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions13structVersion(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self) {
  return self->structVersion;
}

//  writes the data member int
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::structVersion
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions13structVersion(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self,
    int value) {
  self->structVersion = value;
}

//  reads the data member const char *
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::uri
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions3uri(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self) {
  return self->uri;
}

//  writes the data member const char *
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::uri
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions3uri(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self,
    const char *value) {
  self->uri = value;
}

//  reads the data member QTypeRevision
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions7version(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self) {
  return &self->version;
}

//  writes the data member QTypeRevision
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::version
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions7version(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::instanceMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions18instanceMetaObject(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self) {
  return self->instanceMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::instanceMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions18instanceMetaObject(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self,
    const QMetaObject *value) {
  self->instanceMetaObject = value;
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::classInfoMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions19classInfoMetaObject(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self) {
  return self->classInfoMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::classInfoMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions19classInfoMetaObject(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self,
    const QMetaObject *value) {
  self->classInfoMetaObject = value;
}

//  reads the data member QMetaType
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::typeId
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions6typeId(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self) {
  return &self->typeId;
}

//  writes the data member QMetaType
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::typeId
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions6typeId(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self,
    const QMetaType *value) {
  self->typeId = *value;
}

//  reads the data member QObject *(*)(QObject *)
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::extensionObjectCreate
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions21extensionObjectCreate(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self) {
  return reinterpret_cast<void *>(self->extensionObjectCreate);
}

//  writes the data member QObject *(*)(QObject *)
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::extensionObjectCreate
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions21extensionObjectCreate(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self,
    void *value) {
  self->extensionObjectCreate = reinterpret_cast<QObject *(*)(QObject *)>(value);
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::extensionMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions19extensionMetaObject(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self) {
  return self->extensionMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::extensionMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions19extensionMetaObject(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self,
    const QMetaObject *value) {
  self->extensionMetaObject = value;
}

//  reads the data member QList<int> *
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::qmlTypeIds
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions10qmlTypeIds(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self) {
  return self->qmlTypeIds;
}

//  writes the data member QList<int> *
//      QQmlPrivate::RegisterSingletonTypeAndRevisions::qmlTypeIds
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions10qmlTypeIds(
    QQmlPrivate::RegisterSingletonTypeAndRevisions *self,
    QList<int> *value) {
  self->qmlTypeIds = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QQmlPrivate::RegisterSingletonTypeAndRevisions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_RegisterSingletonTypeAndRevisions() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::RegisterSingletonTypeAndRevisions>());
}
