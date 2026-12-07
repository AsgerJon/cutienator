//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::RegisterInterface::~RegisterInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate17RegisterInterfaceD1Ev(
    QQmlPrivate::RegisterInterface *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qmetatype.h>
#include <QtCore/qtyperevision.h>

//  QQmlPrivate::RegisterInterface::RegisterInterface()
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterInterface *ritual_ZN11QQmlPrivate17RegisterInterfaceC1Ev() {
  return new QQmlPrivate::RegisterInterface();
}

//  QQmlPrivate::RegisterInterface::RegisterInterface(const
//      QQmlPrivate::RegisterInterface &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterInterface *ritual_ZN11QQmlPrivate17RegisterInterfaceC1ERKS0_(
    const QQmlPrivate::RegisterInterface *other) {
  return new QQmlPrivate::RegisterInterface(*other);
}

//  reads the data member int QQmlPrivate::RegisterInterface::structVersion
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate17RegisterInterface13structVersion(
    QQmlPrivate::RegisterInterface *self) {
  return self->structVersion;
}

//  writes the data member int QQmlPrivate::RegisterInterface::structVersion
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate17RegisterInterface13structVersion(
    QQmlPrivate::RegisterInterface *self,
    int value) {
  self->structVersion = value;
}

//  reads the data member QMetaType QQmlPrivate::RegisterInterface::typeId
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_11QQmlPrivate17RegisterInterface6typeId(
    QQmlPrivate::RegisterInterface *self) {
  return &self->typeId;
}

//  writes the data member QMetaType QQmlPrivate::RegisterInterface::typeId
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate17RegisterInterface6typeId(
    QQmlPrivate::RegisterInterface *self,
    const QMetaType *value) {
  self->typeId = *value;
}

//  reads the data member QMetaType QQmlPrivate::RegisterInterface::listId
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_11QQmlPrivate17RegisterInterface6listId(
    QQmlPrivate::RegisterInterface *self) {
  return &self->listId;
}

//  writes the data member QMetaType QQmlPrivate::RegisterInterface::listId
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate17RegisterInterface6listId(
    QQmlPrivate::RegisterInterface *self,
    const QMetaType *value) {
  self->listId = *value;
}

//  reads the data member const char * QQmlPrivate::RegisterInterface::iid
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate17RegisterInterface3iid(
    QQmlPrivate::RegisterInterface *self) {
  return self->iid;
}

//  writes the data member const char * QQmlPrivate::RegisterInterface::iid
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate17RegisterInterface3iid(
    QQmlPrivate::RegisterInterface *self,
    const char *value) {
  self->iid = value;
}

//  reads the data member const char * QQmlPrivate::RegisterInterface::uri
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate17RegisterInterface3uri(
    QQmlPrivate::RegisterInterface *self) {
  return self->uri;
}

//  writes the data member const char * QQmlPrivate::RegisterInterface::uri
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate17RegisterInterface3uri(
    QQmlPrivate::RegisterInterface *self,
    const char *value) {
  self->uri = value;
}

//  reads the data member QTypeRevision
//      QQmlPrivate::RegisterInterface::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlPrivate17RegisterInterface7version(
    QQmlPrivate::RegisterInterface *self) {
  return &self->version;
}

//  writes the data member QTypeRevision
//      QQmlPrivate::RegisterInterface::version
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate17RegisterInterface7version(
    QQmlPrivate::RegisterInterface *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QQmlPrivate::RegisterInterface, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_RegisterInterface() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::RegisterInterface>());
}
