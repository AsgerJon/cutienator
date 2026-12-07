//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::RegisterSequentialContainer::~RegisterSequentialContainer()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate27RegisterSequentialContainerD1Ev(
    QQmlPrivate::RegisterSequentialContainer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qtyperevision.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qmetacontainer.h>

//  QQmlPrivate::RegisterSequentialContainer::RegisterSequentialContainer()
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterSequentialContainer *ritual_ZN11QQmlPrivate27RegisterSequentialContainerC1Ev() {
  return new QQmlPrivate::RegisterSequentialContainer();
}

//  QQmlPrivate::RegisterSequentialContainer::RegisterSequentialContainer(con
//      st QQmlPrivate::RegisterSequentialContainer &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterSequentialContainer *ritual_ZN11QQmlPrivate27RegisterSequentialContainerC1ERKS0_(
    const QQmlPrivate::RegisterSequentialContainer *other) {
  return new QQmlPrivate::RegisterSequentialContainer(*other);
}

//  reads the data member int
//      QQmlPrivate::RegisterSequentialContainer::structVersion
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate27RegisterSequentialContainer13structVersion(
    QQmlPrivate::RegisterSequentialContainer *self) {
  return self->structVersion;
}

//  writes the data member int
//      QQmlPrivate::RegisterSequentialContainer::structVersion
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate27RegisterSequentialContainer13structVersion(
    QQmlPrivate::RegisterSequentialContainer *self,
    int value) {
  self->structVersion = value;
}

//  reads the data member const char *
//      QQmlPrivate::RegisterSequentialContainer::uri
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate27RegisterSequentialContainer3uri(
    QQmlPrivate::RegisterSequentialContainer *self) {
  return self->uri;
}

//  writes the data member const char *
//      QQmlPrivate::RegisterSequentialContainer::uri
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate27RegisterSequentialContainer3uri(
    QQmlPrivate::RegisterSequentialContainer *self,
    const char *value) {
  self->uri = value;
}

//  reads the data member QTypeRevision
//      QQmlPrivate::RegisterSequentialContainer::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlPrivate27RegisterSequentialContainer7version(
    QQmlPrivate::RegisterSequentialContainer *self) {
  return &self->version;
}

//  writes the data member QTypeRevision
//      QQmlPrivate::RegisterSequentialContainer::version
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate27RegisterSequentialContainer7version(
    QQmlPrivate::RegisterSequentialContainer *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member const char *
//      QQmlPrivate::RegisterSequentialContainer::typeName
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate27RegisterSequentialContainer8typeName(
    QQmlPrivate::RegisterSequentialContainer *self) {
  return self->typeName;
}

//  writes the data member const char *
//      QQmlPrivate::RegisterSequentialContainer::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate27RegisterSequentialContainer8typeName(
    QQmlPrivate::RegisterSequentialContainer *self,
    const char *value) {
  self->typeName = value;
}

//  reads the data member QMetaType
//      QQmlPrivate::RegisterSequentialContainer::typeId
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_11QQmlPrivate27RegisterSequentialContainer6typeId(
    QQmlPrivate::RegisterSequentialContainer *self) {
  return &self->typeId;
}

//  writes the data member QMetaType
//      QQmlPrivate::RegisterSequentialContainer::typeId
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate27RegisterSequentialContainer6typeId(
    QQmlPrivate::RegisterSequentialContainer *self,
    const QMetaType *value) {
  self->typeId = *value;
}

//  reads the data member QMetaSequence
//      QQmlPrivate::RegisterSequentialContainer::metaSequence
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_get_11QQmlPrivate27RegisterSequentialContainer12metaSequence(
    QQmlPrivate::RegisterSequentialContainer *self) {
  return &self->metaSequence;
}

//  writes the data member QMetaSequence
//      QQmlPrivate::RegisterSequentialContainer::metaSequence
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate27RegisterSequentialContainer12metaSequence(
    QQmlPrivate::RegisterSequentialContainer *self,
    const QMetaSequence *value) {
  self->metaSequence = *value;
}

//  reads the data member QTypeRevision
//      QQmlPrivate::RegisterSequentialContainer::revision
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlPrivate27RegisterSequentialContainer8revision(
    QQmlPrivate::RegisterSequentialContainer *self) {
  return &self->revision;
}

//  writes the data member QTypeRevision
//      QQmlPrivate::RegisterSequentialContainer::revision
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate27RegisterSequentialContainer8revision(
    QQmlPrivate::RegisterSequentialContainer *self,
    const QTypeRevision *value) {
  self->revision = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QQmlPrivate::RegisterSequentialContainer, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_RegisterSequentialContainer() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::RegisterSequentialContainer>());
}
