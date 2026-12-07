//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QQmlPrivate::RegisterCompositeSingletonType::~RegisterCompositeSingletonT
//      ype()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate30RegisterCompositeSingletonTypeD1Ev(
    QQmlPrivate::RegisterCompositeSingletonType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>
#include <QtCore/qtyperevision.h>

//  QQmlPrivate::RegisterCompositeSingletonType::RegisterCompositeSingletonTy
//      pe()
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterCompositeSingletonType *ritual_ZN11QQmlPrivate30RegisterCompositeSingletonTypeC1Ev() {
  return new QQmlPrivate::RegisterCompositeSingletonType();
}

//  QQmlPrivate::RegisterCompositeSingletonType::RegisterCompositeSingletonTy
//      pe(const QQmlPrivate::RegisterCompositeSingletonType &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::RegisterCompositeSingletonType *ritual_ZN11QQmlPrivate30RegisterCompositeSingletonTypeC1ERKS0_(
    const QQmlPrivate::RegisterCompositeSingletonType *other) {
  return new QQmlPrivate::RegisterCompositeSingletonType(*other);
}

//  reads the data member int
//      QQmlPrivate::RegisterCompositeSingletonType::structVersion
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlPrivate30RegisterCompositeSingletonType13structVersion(
    QQmlPrivate::RegisterCompositeSingletonType *self) {
  return self->structVersion;
}

//  writes the data member int
//      QQmlPrivate::RegisterCompositeSingletonType::structVersion
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate30RegisterCompositeSingletonType13structVersion(
    QQmlPrivate::RegisterCompositeSingletonType *self,
    int value) {
  self->structVersion = value;
}

//  reads the data member QUrl
//      QQmlPrivate::RegisterCompositeSingletonType::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_11QQmlPrivate30RegisterCompositeSingletonType3url(
    QQmlPrivate::RegisterCompositeSingletonType *self) {
  return &self->url;
}

//  writes the data member QUrl
//      QQmlPrivate::RegisterCompositeSingletonType::url
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate30RegisterCompositeSingletonType3url(
    QQmlPrivate::RegisterCompositeSingletonType *self,
    const QUrl *value) {
  self->url = *value;
}

//  reads the data member const char *
//      QQmlPrivate::RegisterCompositeSingletonType::uri
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate30RegisterCompositeSingletonType3uri(
    QQmlPrivate::RegisterCompositeSingletonType *self) {
  return self->uri;
}

//  writes the data member const char *
//      QQmlPrivate::RegisterCompositeSingletonType::uri
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate30RegisterCompositeSingletonType3uri(
    QQmlPrivate::RegisterCompositeSingletonType *self,
    const char *value) {
  self->uri = value;
}

//  reads the data member QTypeRevision
//      QQmlPrivate::RegisterCompositeSingletonType::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_11QQmlPrivate30RegisterCompositeSingletonType7version(
    QQmlPrivate::RegisterCompositeSingletonType *self) {
  return &self->version;
}

//  writes the data member QTypeRevision
//      QQmlPrivate::RegisterCompositeSingletonType::version
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate30RegisterCompositeSingletonType7version(
    QQmlPrivate::RegisterCompositeSingletonType *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member const char *
//      QQmlPrivate::RegisterCompositeSingletonType::typeName
extern "C" Q_DECL_EXPORT
const char *ritual_get_11QQmlPrivate30RegisterCompositeSingletonType8typeName(
    QQmlPrivate::RegisterCompositeSingletonType *self) {
  return self->typeName;
}

//  writes the data member const char *
//      QQmlPrivate::RegisterCompositeSingletonType::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate30RegisterCompositeSingletonType8typeName(
    QQmlPrivate::RegisterCompositeSingletonType *self,
    const char *value) {
  self->typeName = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPrivate::RegisterCompositeSingletonType, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_RegisterCompositeSingletonType() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::RegisterCompositeSingletonType>());
}
