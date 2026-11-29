//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::RegisterCompositeType::~RegisterCompositeType()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate21RegisterCompositeTypeD1Ev(
    QQmlPrivate::RegisterCompositeType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>
#include <QtCore/qtyperevision.h>

//  QQmlPrivate::RegisterCompositeType::RegisterCompositeType()
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterCompositeType *ritual_ZN11QQmlPrivate21RegisterCompositeTypeC1Ev() {
  return new QQmlPrivate::RegisterCompositeType();
}

//  QQmlPrivate::RegisterCompositeType::RegisterCompositeType(const
//      QQmlPrivate::RegisterCompositeType &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterCompositeType *ritual_ZN11QQmlPrivate21RegisterCompositeTypeC1ERKS0_(
    const QQmlPrivate::RegisterCompositeType *other) {
  return new QQmlPrivate::RegisterCompositeType(*other);
}

//  reads the data member int
//      QQmlPrivate::RegisterCompositeType::structVersion
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate21RegisterCompositeType13structVersion(
    QQmlPrivate::RegisterCompositeType *self) {
  return self->structVersion;
}

//  writes the data member int
//      QQmlPrivate::RegisterCompositeType::structVersion
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterCompositeType13structVersion(
    QQmlPrivate::RegisterCompositeType *self,
    int value) {
  self->structVersion = value;
}

//  reads the data member QUrl QQmlPrivate::RegisterCompositeType::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_11QQmlPrivate21RegisterCompositeType3url(
    QQmlPrivate::RegisterCompositeType *self) {
  return &self->url;
}

//  writes the data member QUrl QQmlPrivate::RegisterCompositeType::url
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterCompositeType3url(
    QQmlPrivate::RegisterCompositeType *self,
    const QUrl *value) {
  self->url = *value;
}

//  reads the data member const char *
//      QQmlPrivate::RegisterCompositeType::uri
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate21RegisterCompositeType3uri(
    QQmlPrivate::RegisterCompositeType *self) {
  return self->uri;
}

//  writes the data member const char *
//      QQmlPrivate::RegisterCompositeType::uri
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterCompositeType3uri(
    QQmlPrivate::RegisterCompositeType *self,
    const char *value) {
  self->uri = value;
}

//  reads the data member QTypeRevision
//      QQmlPrivate::RegisterCompositeType::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlPrivate21RegisterCompositeType7version(
    QQmlPrivate::RegisterCompositeType *self) {
  return &self->version;
}

//  writes the data member QTypeRevision
//      QQmlPrivate::RegisterCompositeType::version
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterCompositeType7version(
    QQmlPrivate::RegisterCompositeType *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member const char *
//      QQmlPrivate::RegisterCompositeType::typeName
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate21RegisterCompositeType8typeName(
    QQmlPrivate::RegisterCompositeType *self) {
  return self->typeName;
}

//  writes the data member const char *
//      QQmlPrivate::RegisterCompositeType::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate21RegisterCompositeType8typeName(
    QQmlPrivate::RegisterCompositeType *self,
    const char *value) {
  self->typeName = value;
}
