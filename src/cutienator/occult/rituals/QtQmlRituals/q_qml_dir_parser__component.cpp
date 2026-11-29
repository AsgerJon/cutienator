//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldirparser_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmldirparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qtyperevision.h>

//  QQmlDirParser::Component::Component()
extern "C" Q_DECL_EXPORT
QQmlDirParser::Component *ritual_ZN13QQmlDirParser9ComponentC1Ev() {
  return new QQmlDirParser::Component();
}

//  QQmlDirParser::Component::Component(const QString &typeName, const
//      QString &fileName, QTypeRevision version)
extern "C" Q_DECL_EXPORT
QQmlDirParser::Component *ritual_ZN13QQmlDirParser9ComponentC1ERK7QStringS3_13QTypeRevision(
    const QString *typeName,
    const QString *fileName,
    const QTypeRevision *version) {
  return new QQmlDirParser::Component(*typeName, *fileName, *version);
}

//  QQmlDirParser::Component::~Component()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlDirParser9ComponentD1Ev(QQmlDirParser::Component *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlDirParser::Component::Component(const QQmlDirParser::Component
//      &other)
extern "C" Q_DECL_EXPORT
QQmlDirParser::Component *ritual_ZN13QQmlDirParser9ComponentC1ERKS0_(
    const QQmlDirParser::Component *other) {
  return new QQmlDirParser::Component(*other);
}

//  reads the data member QString QQmlDirParser::Component::typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QQmlDirParser9Component8typeName(
    QQmlDirParser::Component *self) {
  return new QString(self->typeName);
}

//  writes the data member QString QQmlDirParser::Component::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser9Component8typeName(
    QQmlDirParser::Component *self,
    const QString *value) {
  self->typeName = *value;
}

//  reads the data member QString QQmlDirParser::Component::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QQmlDirParser9Component8fileName(
    QQmlDirParser::Component *self) {
  return new QString(self->fileName);
}

//  writes the data member QString QQmlDirParser::Component::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser9Component8fileName(
    QQmlDirParser::Component *self,
    const QString *value) {
  self->fileName = *value;
}

//  reads the data member QTypeRevision QQmlDirParser::Component::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_13QQmlDirParser9Component7version(
    QQmlDirParser::Component *self) {
  return &self->version;
}

//  writes the data member QTypeRevision QQmlDirParser::Component::version
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser9Component7version(
    QQmlDirParser::Component *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  reads the data member bool QQmlDirParser::Component::internal
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQmlDirParser9Component8internal(
    QQmlDirParser::Component *self) {
  return self->internal;
}

//  writes the data member bool QQmlDirParser::Component::internal
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser9Component8internal(
    QQmlDirParser::Component *self,
    bool value) {
  self->internal = value;
}

//  reads the data member bool QQmlDirParser::Component::singleton
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQmlDirParser9Component9singleton(
    QQmlDirParser::Component *self) {
  return self->singleton;
}

//  writes the data member bool QQmlDirParser::Component::singleton
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser9Component9singleton(
    QQmlDirParser::Component *self,
    bool value) {
  self->singleton = value;
}
