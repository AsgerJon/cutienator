//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldirparser_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldirparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QQmlDirParser::Plugin::Plugin()
extern "C" Q_DECL_EXPORT
QQmlDirParser::Plugin *ritual_ZN13QQmlDirParser6PluginC1Ev() {
  return new QQmlDirParser::Plugin();
}

//  QQmlDirParser::Plugin::Plugin(const QString &name, const QString &path,
//      bool optional)
extern "C" Q_DECL_EXPORT
QQmlDirParser::Plugin *ritual_ZN13QQmlDirParser6PluginC1ERK7QStringS3_b(
    const QString *name,
    const QString *path,
    bool optional) {
  return new QQmlDirParser::Plugin(*name, *path, optional);
}

//  QQmlDirParser::Plugin::~Plugin()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlDirParser6PluginD1Ev(QQmlDirParser::Plugin *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlDirParser::Plugin::Plugin(const QQmlDirParser::Plugin &other)
extern "C" Q_DECL_EXPORT
QQmlDirParser::Plugin *ritual_ZN13QQmlDirParser6PluginC1ERKS0_(
    const QQmlDirParser::Plugin *other) {
  return new QQmlDirParser::Plugin(*other);
}

//  reads the data member QString QQmlDirParser::Plugin::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QQmlDirParser6Plugin4name(
    QQmlDirParser::Plugin *self) {
  return new QString(self->name);
}

//  writes the data member QString QQmlDirParser::Plugin::name
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser6Plugin4name(
    QQmlDirParser::Plugin *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QQmlDirParser::Plugin::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QQmlDirParser6Plugin4path(
    QQmlDirParser::Plugin *self) {
  return new QString(self->path);
}

//  writes the data member QString QQmlDirParser::Plugin::path
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser6Plugin4path(
    QQmlDirParser::Plugin *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member bool QQmlDirParser::Plugin::optional
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQmlDirParser6Plugin8optional(
    QQmlDirParser::Plugin *self) {
  return self->optional;
}

//  writes the data member bool QQmlDirParser::Plugin::optional
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser6Plugin8optional(
    QQmlDirParser::Plugin *self,
    bool value) {
  self->optional = value;
}

//  QList<QQmlDirParser::Plugin>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Plugin> *ritual_list_make_QQmlDirParser__Plugin() {
  return new QList<QQmlDirParser::Plugin>();
}

//  void QList<QQmlDirParser::Plugin>::append(const QQmlDirParser::Plugin
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlDirParser__Plugin(
    QList<QQmlDirParser::Plugin> *self,
    const QQmlDirParser::Plugin *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlDirParser::Plugin>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlDirParser__Plugin(
    const QList<QQmlDirParser::Plugin> *self) {
  return self->size();
}

//  const QQmlDirParser::Plugin &QList<QQmlDirParser::Plugin>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQmlDirParser::Plugin *ritual_list_at_QQmlDirParser__Plugin(
    const QList<QQmlDirParser::Plugin> *self,
    long long index) {
  return new QQmlDirParser::Plugin(self->at(index));
}

//  QList<QQmlDirParser::Plugin>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlDirParser__Plugin(
    QList<QQmlDirParser::Plugin> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlDirParser::Plugin, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDirParser_Plugin() {
  return new QMetaType(QMetaType::fromType<QQmlDirParser::Plugin>());
}

//  the QMetaType of QList<QQmlDirParser::Plugin>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlDirParser__Plugin() {
  return new QMetaType(QMetaType::fromType<QList<QQmlDirParser::Plugin>>());
}

//  the QMetaSequence of QList<QQmlDirParser::Plugin>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlDirParser__Plugin() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlDirParser::Plugin>>());
}
