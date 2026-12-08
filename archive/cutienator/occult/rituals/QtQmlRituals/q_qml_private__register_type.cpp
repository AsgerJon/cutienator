//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  bool QQmlPrivate::RegisterType::has(StructVersion v) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlPrivate12RegisterType3hasENS0_13StructVersionE(
    const QQmlPrivate::RegisterType *self,
    QQmlPrivate::RegisterType::StructVersion v) {
  return self->has(v);
}

//  QQmlPrivate::RegisterType::~RegisterType()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate12RegisterTypeD1Ev(
    QQmlPrivate::RegisterType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qmetatype.h>
#include <QtCore/qstring.h>
#include <QtCore/qtyperevision.h>

//  QQmlPrivate::RegisterType::RegisterType()
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterType *ritual_ZN11QQmlPrivate12RegisterTypeC1Ev() {
  return new QQmlPrivate::RegisterType();
}

//  QQmlPrivate::RegisterType::RegisterType(const QQmlPrivate::RegisterType
//      &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterType *ritual_ZN11QQmlPrivate12RegisterTypeC1ERKS0_(
    const QQmlPrivate::RegisterType *other) {
  return new QQmlPrivate::RegisterType(*other);
}

//  reads the data member int QQmlPrivate::RegisterType::structVersion
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate12RegisterType13structVersion(
    QQmlPrivate::RegisterType *self) {
  return self->structVersion;
}

//  writes the data member int QQmlPrivate::RegisterType::structVersion
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType13structVersion(
    QQmlPrivate::RegisterType *self,
    int value) {
  self->structVersion = value;
}

//  reads the data member QMetaType QQmlPrivate::RegisterType::typeId
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_11QQmlPrivate12RegisterType6typeId(
    QQmlPrivate::RegisterType *self) {
  return &self->typeId;
}

//  writes the data member QMetaType QQmlPrivate::RegisterType::typeId
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType6typeId(
    QQmlPrivate::RegisterType *self,
    const QMetaType *value) {
  self->typeId = *value;
}

//  reads the data member QMetaType QQmlPrivate::RegisterType::listId
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_11QQmlPrivate12RegisterType6listId(
    QQmlPrivate::RegisterType *self) {
  return &self->listId;
}

//  writes the data member QMetaType QQmlPrivate::RegisterType::listId
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType6listId(
    QQmlPrivate::RegisterType *self,
    const QMetaType *value) {
  self->listId = *value;
}

//  reads the data member int QQmlPrivate::RegisterType::objectSize
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate12RegisterType10objectSize(
    QQmlPrivate::RegisterType *self) {
  return self->objectSize;
}

//  writes the data member int QQmlPrivate::RegisterType::objectSize
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType10objectSize(
    QQmlPrivate::RegisterType *self,
    int value) {
  self->objectSize = value;
}

//  reads the data member void (*)(void *, void *)
//      QQmlPrivate::RegisterType::create
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate12RegisterType6create(
    QQmlPrivate::RegisterType *self) {
  return reinterpret_cast<void *>(self->create);
}

//  writes the data member void (*)(void *, void *)
//      QQmlPrivate::RegisterType::create
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType6create(
    QQmlPrivate::RegisterType *self,
    void *value) {
  self->create = reinterpret_cast<void (*)(void *, void *)>(value);
}

//  reads the data member void * QQmlPrivate::RegisterType::userdata
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate12RegisterType8userdata(
    QQmlPrivate::RegisterType *self) {
  return self->userdata;
}

//  writes the data member void * QQmlPrivate::RegisterType::userdata
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType8userdata(
    QQmlPrivate::RegisterType *self,
    void *value) {
  self->userdata = value;
}

//  reads the data member QString QQmlPrivate::RegisterType::noCreationReason
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlPrivate12RegisterType16noCreationReason(
    QQmlPrivate::RegisterType *self) {
  return new QString(self->noCreationReason);
}

//  writes the data member QString
//      QQmlPrivate::RegisterType::noCreationReason
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType16noCreationReason(
    QQmlPrivate::RegisterType *self,
    const QString *value) {
  self->noCreationReason = *value;
}

//  reads the data member QVariant (*)(const QJSValue &)
//      QQmlPrivate::RegisterType::createValueType
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate12RegisterType15createValueType(
    QQmlPrivate::RegisterType *self) {
  return reinterpret_cast<void *>(self->createValueType);
}

//  writes the data member QVariant (*)(const QJSValue &)
//      QQmlPrivate::RegisterType::createValueType
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType15createValueType(
    QQmlPrivate::RegisterType *self,
    void *value) {
  self->createValueType = reinterpret_cast<QVariant (*)(const QJSValue &)>(value);
}

//  reads the data member const char * QQmlPrivate::RegisterType::uri
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate12RegisterType3uri(
    QQmlPrivate::RegisterType *self) {
  return self->uri;
}

//  writes the data member const char * QQmlPrivate::RegisterType::uri
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType3uri(
    QQmlPrivate::RegisterType *self,
    const char *value) {
  self->uri = value;
}

//  reads the data member QTypeRevision QQmlPrivate::RegisterType::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlPrivate12RegisterType7version(
    QQmlPrivate::RegisterType *self) {
  return &self->version;
}

//  writes the data member QTypeRevision QQmlPrivate::RegisterType::version
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType7version(
    QQmlPrivate::RegisterType *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member const char * QQmlPrivate::RegisterType::elementName
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate12RegisterType11elementName(
    QQmlPrivate::RegisterType *self) {
  return self->elementName;
}

//  writes the data member const char *
//      QQmlPrivate::RegisterType::elementName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType11elementName(
    QQmlPrivate::RegisterType *self,
    const char *value) {
  self->elementName = value;
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterType::metaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate12RegisterType10metaObject(
    QQmlPrivate::RegisterType *self) {
  return self->metaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterType::metaObject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType10metaObject(
    QQmlPrivate::RegisterType *self,
    const QMetaObject *value) {
  self->metaObject = value;
}

//  reads the data member QQmlAttachedPropertiesFunc<QObject>
//      QQmlPrivate::RegisterType::attachedPropertiesFunction
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate12RegisterType26attachedPropertiesFunction(
    QQmlPrivate::RegisterType *self) {
  return reinterpret_cast<void *>(self->attachedPropertiesFunction);
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterType::attachedPropertiesMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate12RegisterType28attachedPropertiesMetaObject(
    QQmlPrivate::RegisterType *self) {
  return self->attachedPropertiesMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterType::attachedPropertiesMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType28attachedPropertiesMetaObject(
    QQmlPrivate::RegisterType *self,
    const QMetaObject *value) {
  self->attachedPropertiesMetaObject = value;
}

//  reads the data member int QQmlPrivate::RegisterType::parserStatusCast
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate12RegisterType16parserStatusCast(
    QQmlPrivate::RegisterType *self) {
  return self->parserStatusCast;
}

//  writes the data member int QQmlPrivate::RegisterType::parserStatusCast
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType16parserStatusCast(
    QQmlPrivate::RegisterType *self,
    int value) {
  self->parserStatusCast = value;
}

//  reads the data member int QQmlPrivate::RegisterType::valueSourceCast
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate12RegisterType15valueSourceCast(
    QQmlPrivate::RegisterType *self) {
  return self->valueSourceCast;
}

//  writes the data member int QQmlPrivate::RegisterType::valueSourceCast
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType15valueSourceCast(
    QQmlPrivate::RegisterType *self,
    int value) {
  self->valueSourceCast = value;
}

//  reads the data member int QQmlPrivate::RegisterType::valueInterceptorCast
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate12RegisterType20valueInterceptorCast(
    QQmlPrivate::RegisterType *self) {
  return self->valueInterceptorCast;
}

//  writes the data member int
//      QQmlPrivate::RegisterType::valueInterceptorCast
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType20valueInterceptorCast(
    QQmlPrivate::RegisterType *self,
    int value) {
  self->valueInterceptorCast = value;
}

//  reads the data member QObject *(*)(QObject *)
//      QQmlPrivate::RegisterType::extensionObjectCreate
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate12RegisterType21extensionObjectCreate(
    QQmlPrivate::RegisterType *self) {
  return reinterpret_cast<void *>(self->extensionObjectCreate);
}

//  writes the data member QObject *(*)(QObject *)
//      QQmlPrivate::RegisterType::extensionObjectCreate
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType21extensionObjectCreate(
    QQmlPrivate::RegisterType *self,
    void *value) {
  self->extensionObjectCreate = reinterpret_cast<QObject *(*)(QObject *)>(value);
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterType::extensionMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate12RegisterType19extensionMetaObject(
    QQmlPrivate::RegisterType *self) {
  return self->extensionMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterType::extensionMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType19extensionMetaObject(
    QQmlPrivate::RegisterType *self,
    const QMetaObject *value) {
  self->extensionMetaObject = value;
}

//  reads the data member QQmlCustomParser *
//      QQmlPrivate::RegisterType::customParser
extern "C" Q_DECL_EXPORT
QQmlCustomParser *ritual_get_11QQmlPrivate12RegisterType12customParser(
    QQmlPrivate::RegisterType *self) {
  return self->customParser;
}

//  writes the data member QQmlCustomParser *
//      QQmlPrivate::RegisterType::customParser
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType12customParser(
    QQmlPrivate::RegisterType *self,
    QQmlCustomParser *value) {
  self->customParser = value;
}

//  reads the data member QTypeRevision QQmlPrivate::RegisterType::revision
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlPrivate12RegisterType8revision(
    QQmlPrivate::RegisterType *self) {
  return &self->revision;
}

//  writes the data member QTypeRevision QQmlPrivate::RegisterType::revision
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType8revision(
    QQmlPrivate::RegisterType *self,
    const QTypeRevision *value) {
  self->revision = *value;
}

//  reads the data member int QQmlPrivate::RegisterType::finalizerCast
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate12RegisterType13finalizerCast(
    QQmlPrivate::RegisterType *self) {
  return self->finalizerCast;
}

//  writes the data member int QQmlPrivate::RegisterType::finalizerCast
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType13finalizerCast(
    QQmlPrivate::RegisterType *self,
    int value) {
  self->finalizerCast = value;
}

//  reads the data member ValueTypeCreationMethod
//      QQmlPrivate::RegisterType::creationMethod
extern "C" Q_DECL_EXPORT
QQmlPrivate::ValueTypeCreationMethod ritual_get_11QQmlPrivate12RegisterType14creationMethod(
    QQmlPrivate::RegisterType *self) {
  return self->creationMethod;
}

//  writes the data member ValueTypeCreationMethod
//      QQmlPrivate::RegisterType::creationMethod
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate12RegisterType14creationMethod(
    QQmlPrivate::RegisterType *self,
    QQmlPrivate::ValueTypeCreationMethod value) {
  self->creationMethod = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QQmlPrivate::RegisterType, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_RegisterType() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::RegisterType>());
}
