//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::RegisterSequentialContainerAndRevisions::~RegisterSequential
//      ContainerAndRevisions()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate39RegisterSequentialContainerAndRevisionsD1Ev(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qtyperevision.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qmetacontainer.h>

//  QQmlPrivate::RegisterSequentialContainerAndRevisions::RegisterSequentialC
//      ontainerAndRevisions()
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterSequentialContainerAndRevisions *ritual_ZN11QQmlPrivate39RegisterSequentialContainerAndRevisionsC1Ev() {
  return new QQmlPrivate::RegisterSequentialContainerAndRevisions();
}

//  QQmlPrivate::RegisterSequentialContainerAndRevisions::RegisterSequentialC
//      ontainerAndRevisions(const
//      QQmlPrivate::RegisterSequentialContainerAndRevisions &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterSequentialContainerAndRevisions *ritual_ZN11QQmlPrivate39RegisterSequentialContainerAndRevisionsC1ERKS0_(
    const QQmlPrivate::RegisterSequentialContainerAndRevisions *other) {
  return new QQmlPrivate::RegisterSequentialContainerAndRevisions(*other);
}

//  reads the data member int
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::structVersion
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions13structVersion(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self) {
  return self->structVersion;
}

//  writes the data member int
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::structVersion
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions13structVersion(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self,
    int value) {
  self->structVersion = value;
}

//  reads the data member const char *
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::uri
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions3uri(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self) {
  return self->uri;
}

//  writes the data member const char *
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::uri
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions3uri(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self,
    const char *value) {
  self->uri = value;
}

//  reads the data member QTypeRevision
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions7version(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self) {
  return &self->version;
}

//  writes the data member QTypeRevision
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::version
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions7version(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::classInfoMetaOb
//      ject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions19classInfoMetaObject(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self) {
  return self->classInfoMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::classInfoMetaOb
//      ject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions19classInfoMetaObject(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self,
    const QMetaObject *value) {
  self->classInfoMetaObject = value;
}

//  reads the data member QMetaType
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::typeId
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions6typeId(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self) {
  return &self->typeId;
}

//  writes the data member QMetaType
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::typeId
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions6typeId(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self,
    const QMetaType *value) {
  self->typeId = *value;
}

//  reads the data member QMetaSequence
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::metaSequence
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions12metaSequence(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self) {
  return &self->metaSequence;
}

//  writes the data member QMetaSequence
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::metaSequence
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions12metaSequence(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self,
    const QMetaSequence *value) {
  self->metaSequence = *value;
}

//  reads the data member QList<int> *
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::qmlTypeIds
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions10qmlTypeIds(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self) {
  return self->qmlTypeIds;
}

//  writes the data member QList<int> *
//      QQmlPrivate::RegisterSequentialContainerAndRevisions::qmlTypeIds
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions10qmlTypeIds(
    QQmlPrivate::RegisterSequentialContainerAndRevisions *self,
    QList<int> *value) {
  self->qmlTypeIds = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QQmlPrivate::RegisterSequentialContainerAndRevisions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_RegisterSequentialContainerAndRevisions() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::RegisterSequentialContainerAndRevisions>());
}
