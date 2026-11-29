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

//  QQmlDirParser::Script::Script()
extern "C" Q_DECL_EXPORT
QQmlDirParser::Script *ritual_ZN13QQmlDirParser6ScriptC1Ev() {
  return new QQmlDirParser::Script();
}

//  QQmlDirParser::Script::Script(const QString &nameSpace, const QString
//      &fileName, QTypeRevision version)
extern "C" Q_DECL_EXPORT
QQmlDirParser::Script *ritual_ZN13QQmlDirParser6ScriptC1ERK7QStringS3_13QTypeRevision(
    const QString *nameSpace,
    const QString *fileName,
    const QTypeRevision *version) {
  return new QQmlDirParser::Script(*nameSpace, *fileName, *version);
}

//  QQmlDirParser::Script::~Script()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlDirParser6ScriptD1Ev(QQmlDirParser::Script *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlDirParser::Script::Script(const QQmlDirParser::Script &other)
extern "C" Q_DECL_EXPORT
QQmlDirParser::Script *ritual_ZN13QQmlDirParser6ScriptC1ERKS0_(
    const QQmlDirParser::Script *other) {
  return new QQmlDirParser::Script(*other);
}

//  reads the data member QString QQmlDirParser::Script::nameSpace
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QQmlDirParser6Script9nameSpace(
    QQmlDirParser::Script *self) {
  return new QString(self->nameSpace);
}

//  writes the data member QString QQmlDirParser::Script::nameSpace
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser6Script9nameSpace(
    QQmlDirParser::Script *self,
    const QString *value) {
  self->nameSpace = *value;
}

//  reads the data member QString QQmlDirParser::Script::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QQmlDirParser6Script8fileName(
    QQmlDirParser::Script *self) {
  return new QString(self->fileName);
}

//  writes the data member QString QQmlDirParser::Script::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser6Script8fileName(
    QQmlDirParser::Script *self,
    const QString *value) {
  self->fileName = *value;
}

//  reads the data member QTypeRevision QQmlDirParser::Script::version
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_13QQmlDirParser6Script7version(
    QQmlDirParser::Script *self) {
  return &self->version;
}

//  writes the data member QTypeRevision QQmlDirParser::Script::version
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser6Script7version(
    QQmlDirParser::Script *self,
    const QTypeRevision *value) {
  self->version = *value;
}

//  QList<QQmlDirParser::Script>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Script> *ritual_list_make_QQmlDirParser__Script() {
  return new QList<QQmlDirParser::Script>();
}

//  void QList<QQmlDirParser::Script>::append(const QQmlDirParser::Script
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlDirParser__Script(
    QList<QQmlDirParser::Script> *self,
    const QQmlDirParser::Script *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlDirParser::Script>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlDirParser__Script(
    const QList<QQmlDirParser::Script> *self) {
  return self->size();
}

//  const QQmlDirParser::Script &QList<QQmlDirParser::Script>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQmlDirParser::Script *ritual_list_at_QQmlDirParser__Script(
    const QList<QQmlDirParser::Script> *self,
    long long index) {
  return new QQmlDirParser::Script(self->at(index));
}

//  QList<QQmlDirParser::Script>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlDirParser__Script(
    QList<QQmlDirParser::Script> *self) {
  delete self;
}
