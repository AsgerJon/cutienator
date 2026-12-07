//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::RegisterSingletonType::~RegisterSingletonType()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate21RegisterSingletonTypeD1Ev(
    QQmlPrivate::RegisterSingletonType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qtyperevision.h>
#include <QtCore/qmetatype.h>

//  QQmlPrivate::RegisterSingletonType::RegisterSingletonType()
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterSingletonType *ritual_ZN11QQmlPrivate21RegisterSingletonTypeC1Ev() {
  return new QQmlPrivate::RegisterSingletonType();
}

//  QQmlPrivate::RegisterSingletonType::RegisterSingletonType(const
//      QQmlPrivate::RegisterSingletonType &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterSingletonType *ritual_ZN11QQmlPrivate21RegisterSingletonTypeC1ERKS0_(
    const QQmlPrivate::RegisterSingletonType *other) {
  return new QQmlPrivate::RegisterSingletonType(*other);
}

//  reads the data member int
//      QQmlPrivate::RegisterSingletonType::structVersion
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate21RegisterSingletonType13structVersion(
    QQmlPrivate::RegisterSingletonType *self) {
  return self->structVersion;
}

//  writes the data member int
//      QQmlPrivate::RegisterSingletonType::structVersion
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterSingletonType13structVersion(
    QQmlPrivate::RegisterSingletonType *self,
    int value) {
  self->structVersion = value;
}

//  reads the data member const char *
//      QQmlPrivate::RegisterSingletonType::uri
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate21RegisterSingletonType3uri(
    QQmlPrivate::RegisterSingletonType *self) {
  return self->uri;
}

//  writes the data member const char *
//      QQmlPrivate::RegisterSingletonType::uri
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterSingletonType3uri(
    QQmlPrivate::RegisterSingletonType *self,
    const char *value) {
  self->uri = value;
}

//  reads the data member QTypeRevision
//      QQmlPrivate::RegisterSingletonType::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlPrivate21RegisterSingletonType7version(
    QQmlPrivate::RegisterSingletonType *self) {
  return &self->version;
}

//  writes the data member QTypeRevision
//      QQmlPrivate::RegisterSingletonType::version
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterSingletonType7version(
    QQmlPrivate::RegisterSingletonType *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member const char *
//      QQmlPrivate::RegisterSingletonType::typeName
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate21RegisterSingletonType8typeName(
    QQmlPrivate::RegisterSingletonType *self) {
  return self->typeName;
}

//  writes the data member const char *
//      QQmlPrivate::RegisterSingletonType::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterSingletonType8typeName(
    QQmlPrivate::RegisterSingletonType *self,
    const char *value) {
  self->typeName = value;
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterSingletonType::instanceMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate21RegisterSingletonType18instanceMetaObject(
    QQmlPrivate::RegisterSingletonType *self) {
  return self->instanceMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterSingletonType::instanceMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterSingletonType18instanceMetaObject(
    QQmlPrivate::RegisterSingletonType *self,
    const QMetaObject *value) {
  self->instanceMetaObject = value;
}

//  reads the data member QMetaType
//      QQmlPrivate::RegisterSingletonType::typeId
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_11QQmlPrivate21RegisterSingletonType6typeId(
    QQmlPrivate::RegisterSingletonType *self) {
  return &self->typeId;
}

//  writes the data member QMetaType
//      QQmlPrivate::RegisterSingletonType::typeId
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterSingletonType6typeId(
    QQmlPrivate::RegisterSingletonType *self,
    const QMetaType *value) {
  self->typeId = *value;
}

//  reads the data member QObject *(*)(QObject *)
//      QQmlPrivate::RegisterSingletonType::extensionObjectCreate
extern "C" Q_DECL_EXPORT
void *ritual_get_11QQmlPrivate21RegisterSingletonType21extensionObjectCreate(
    QQmlPrivate::RegisterSingletonType *self) {
  return reinterpret_cast<void *>(self->extensionObjectCreate);
}

//  writes the data member QObject *(*)(QObject *)
//      QQmlPrivate::RegisterSingletonType::extensionObjectCreate
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterSingletonType21extensionObjectCreate(
    QQmlPrivate::RegisterSingletonType *self,
    void *value) {
  self->extensionObjectCreate = reinterpret_cast<QObject *(*)(QObject *)>(value);
}

//  reads the data member const QMetaObject *
//      QQmlPrivate::RegisterSingletonType::extensionMetaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_11QQmlPrivate21RegisterSingletonType19extensionMetaObject(
    QQmlPrivate::RegisterSingletonType *self) {
  return self->extensionMetaObject;
}

//  writes the data member const QMetaObject *
//      QQmlPrivate::RegisterSingletonType::extensionMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterSingletonType19extensionMetaObject(
    QQmlPrivate::RegisterSingletonType *self,
    const QMetaObject *value) {
  self->extensionMetaObject = value;
}

//  reads the data member QTypeRevision
//      QQmlPrivate::RegisterSingletonType::revision
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlPrivate21RegisterSingletonType8revision(
    QQmlPrivate::RegisterSingletonType *self) {
  return &self->revision;
}

//  writes the data member QTypeRevision
//      QQmlPrivate::RegisterSingletonType::revision
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterSingletonType8revision(
    QQmlPrivate::RegisterSingletonType *self,
    const QTypeRevision *value) {
  self->revision = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QQmlPrivate::RegisterSingletonType, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_RegisterSingletonType() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::RegisterSingletonType>());
}
