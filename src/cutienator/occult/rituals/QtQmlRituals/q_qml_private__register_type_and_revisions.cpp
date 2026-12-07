//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::RegisterTypeAndRevisions::~RegisterTypeAndRevisions()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate24RegisterTypeAndRevisionsD1Ev(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qmetatype.h>
#include <QtCore/qtyperevision.h>
#include <QtCore/qmetacontainer.h>

//  QQmlPrivate::RegisterTypeAndRevisions::RegisterTypeAndRevisions()
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterTypeAndRevisions *ritual_ZN11QQmlPrivate24RegisterTypeAndRevisionsC1Ev() {
  return new QQmlPrivate::RegisterTypeAndRevisions();
}

//  QQmlPrivate::RegisterTypeAndRevisions::RegisterTypeAndRevisions(const
//      QQmlPrivate::RegisterTypeAndRevisions &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterTypeAndRevisions *ritual_ZN11QQmlPrivate24RegisterTypeAndRevisionsC1ERKS0_(
    const QQmlPrivate::RegisterTypeAndRevisions *other) {
  return new QQmlPrivate::RegisterTypeAndRevisions(*other);
}

//  reads the data member int
//      QQmlPrivate::RegisterTypeAndRevisions::structVersion
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate24RegisterTypeAndRevisions13structVersion(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->structVersion;
}

//  writes the data member int
//      QQmlPrivate::RegisterTypeAndRevisions::structVersion
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions13structVersion(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    int value) {
  self->structVersion = value;
}

//  reads the data member QMetaType
//      QQmlPrivate::RegisterTypeAndRevisions::typeId
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions6typeId(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return &self->typeId;
}

//  writes the data member QMetaType
//      QQmlPrivate::RegisterTypeAndRevisions::typeId
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions6typeId(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    const QMetaType *value) {
  self->typeId = *value;
}

//  reads the data member QMetaType
//      QQmlPrivate::RegisterTypeAndRevisions::listId
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions6listId(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return &self->listId;
}

//  writes the data member QMetaType
//      QQmlPrivate::RegisterTypeAndRevisions::listId
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions6listId(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    const QMetaType *value) {
  self->listId = *value;
}

//  reads the data member int
//      QQmlPrivate::RegisterTypeAndRevisions::objectSize
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate24RegisterTypeAndRevisions10objectSize(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->objectSize;
}

//  writes the data member int
//      QQmlPrivate::RegisterTypeAndRevisions::objectSize
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions10objectSize(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    int value) {
  self->objectSize = value;
}

//  reads the data member void (*)(void *, void *)
//      QQmlPrivate::RegisterTypeAndRevisions::create
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions6create(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return reinterpret_cast<void *>(self->create);
}

//  writes the data member void (*)(void *, void *)
//      QQmlPrivate::RegisterTypeAndRevisions::create
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions6create(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    void *value) {
  self->create = reinterpret_cast<void (*)(void *, void *)>(value);
}

//  reads the data member void *
//      QQmlPrivate::RegisterTypeAndRevisions::userdata
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions8userdata(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->userdata;
}

//  writes the data member void *
//      QQmlPrivate::RegisterTypeAndRevisions::userdata
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions8userdata(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    void *value) {
  self->userdata = value;
}

//  reads the data member QVariant (*)(const QJSValue &)
//      QQmlPrivate::RegisterTypeAndRevisions::createValueType
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions15createValueType(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return reinterpret_cast<void *>(self->createValueType);
}

//  writes the data member QVariant (*)(const QJSValue &)
//      QQmlPrivate::RegisterTypeAndRevisions::createValueType
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions15createValueType(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    void *value) {
  self->createValueType = reinterpret_cast<QVariant (*)(const QJSValue &)>(value);
}

//  reads the data member const char *
//      QQmlPrivate::RegisterTypeAndRevisions::uri
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions3uri(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->uri;
}

//  writes the data member const char *
//      QQmlPrivate::RegisterTypeAndRevisions::uri
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions3uri(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    const char *value) {
  self->uri = value;
}

//  reads the data member QTypeRevision
//      QQmlPrivate::RegisterTypeAndRevisions::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions7version(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return &self->version;
}

//  writes the data member QTypeRevision
//      QQmlPrivate::RegisterTypeAndRevisions::version
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions7version(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterTypeAndRevisions::metaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions10metaObject(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->metaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterTypeAndRevisions::metaObject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions10metaObject(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    const QMetaObject *value) {
  self->metaObject = value;
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterTypeAndRevisions::classInfoMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions19classInfoMetaObject(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->classInfoMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterTypeAndRevisions::classInfoMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions19classInfoMetaObject(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    const QMetaObject *value) {
  self->classInfoMetaObject = value;
}

//  reads the data member QQmlAttachedPropertiesFunc<QObject>
//      QQmlPrivate::RegisterTypeAndRevisions::attachedPropertiesFunction
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions26attachedPropertiesFunction(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return reinterpret_cast<void *>(self->attachedPropertiesFunction);
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterTypeAndRevisions::attachedPropertiesMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions28attachedPropertiesMetaObject(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->attachedPropertiesMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterTypeAndRevisions::attachedPropertiesMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions28attachedPropertiesMetaObject(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    const QMetaObject *value) {
  self->attachedPropertiesMetaObject = value;
}

//  reads the data member int
//      QQmlPrivate::RegisterTypeAndRevisions::parserStatusCast
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate24RegisterTypeAndRevisions16parserStatusCast(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->parserStatusCast;
}

//  writes the data member int
//      QQmlPrivate::RegisterTypeAndRevisions::parserStatusCast
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions16parserStatusCast(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    int value) {
  self->parserStatusCast = value;
}

//  reads the data member int
//      QQmlPrivate::RegisterTypeAndRevisions::valueSourceCast
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate24RegisterTypeAndRevisions15valueSourceCast(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->valueSourceCast;
}

//  writes the data member int
//      QQmlPrivate::RegisterTypeAndRevisions::valueSourceCast
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions15valueSourceCast(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    int value) {
  self->valueSourceCast = value;
}

//  reads the data member int
//      QQmlPrivate::RegisterTypeAndRevisions::valueInterceptorCast
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate24RegisterTypeAndRevisions20valueInterceptorCast(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->valueInterceptorCast;
}

//  writes the data member int
//      QQmlPrivate::RegisterTypeAndRevisions::valueInterceptorCast
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions20valueInterceptorCast(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    int value) {
  self->valueInterceptorCast = value;
}

//  reads the data member QObject *(*)(QObject *)
//      QQmlPrivate::RegisterTypeAndRevisions::extensionObjectCreate
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions21extensionObjectCreate(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return reinterpret_cast<void *>(self->extensionObjectCreate);
}

//  writes the data member QObject *(*)(QObject *)
//      QQmlPrivate::RegisterTypeAndRevisions::extensionObjectCreate
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions21extensionObjectCreate(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    void *value) {
  self->extensionObjectCreate = reinterpret_cast<QObject *(*)(QObject *)>(value);
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterTypeAndRevisions::extensionMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions19extensionMetaObject(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->extensionMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterTypeAndRevisions::extensionMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions19extensionMetaObject(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    const QMetaObject *value) {
  self->extensionMetaObject = value;
}

//  reads the data member QQmlCustomParser *(*)()
//      QQmlPrivate::RegisterTypeAndRevisions::customParserFactory
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions19customParserFactory(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return reinterpret_cast<void *>(self->customParserFactory);
}

//  writes the data member QQmlCustomParser *(*)()
//      QQmlPrivate::RegisterTypeAndRevisions::customParserFactory
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions19customParserFactory(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    void *value) {
  self->customParserFactory = reinterpret_cast<QQmlCustomParser *(*)()>(value);
}

//  reads the data member QList<int> *
//      QQmlPrivate::RegisterTypeAndRevisions::qmlTypeIds
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions10qmlTypeIds(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->qmlTypeIds;
}

//  writes the data member QList<int> *
//      QQmlPrivate::RegisterTypeAndRevisions::qmlTypeIds
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions10qmlTypeIds(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    QList<int> *value) {
  self->qmlTypeIds = value;
}

//  reads the data member int
//      QQmlPrivate::RegisterTypeAndRevisions::finalizerCast
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate24RegisterTypeAndRevisions13finalizerCast(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->finalizerCast;
}

//  writes the data member int
//      QQmlPrivate::RegisterTypeAndRevisions::finalizerCast
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions13finalizerCast(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    int value) {
  self->finalizerCast = value;
}

//  reads the data member bool
//      QQmlPrivate::RegisterTypeAndRevisions::forceAnonymous
extern "C" Q_DECL_EXPORT
bool ritual_get_11QQmlPrivate24RegisterTypeAndRevisions14forceAnonymous(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return self->forceAnonymous;
}

//  writes the data member bool
//      QQmlPrivate::RegisterTypeAndRevisions::forceAnonymous
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions14forceAnonymous(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    bool value) {
  self->forceAnonymous = value;
}

//  reads the data member QMetaSequence
//      QQmlPrivate::RegisterTypeAndRevisions::listMetaSequence
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_get_11QQmlPrivate24RegisterTypeAndRevisions16listMetaSequence(
    QQmlPrivate::RegisterTypeAndRevisions *self) {
  return &self->listMetaSequence;
}

//  writes the data member QMetaSequence
//      QQmlPrivate::RegisterTypeAndRevisions::listMetaSequence
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24RegisterTypeAndRevisions16listMetaSequence(
    QQmlPrivate::RegisterTypeAndRevisions *self,
    const QMetaSequence *value) {
  self->listMetaSequence = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QQmlPrivate::RegisterTypeAndRevisions, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_RegisterTypeAndRevisions() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::RegisterTypeAndRevisions>());
}
