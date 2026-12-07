//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSMetaSignalHandler::~QQmlJSMetaSignalHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlJSMetaSignalHandlerD1Ev(QQmlJSMetaSignalHandler *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QQmlJSMetaSignalHandler::QQmlJSMetaSignalHandler()
extern "C" Q_DECL_EXPORT
QQmlJSMetaSignalHandler *ritual_ZN23QQmlJSMetaSignalHandlerC1Ev() {
  return new QQmlJSMetaSignalHandler();
}

//  QQmlJSMetaSignalHandler::QQmlJSMetaSignalHandler(const
//      QQmlJSMetaSignalHandler &other)
extern "C" Q_DECL_EXPORT
QQmlJSMetaSignalHandler *ritual_ZN23QQmlJSMetaSignalHandlerC1ERKS_(
    const QQmlJSMetaSignalHandler *other) {
  return new QQmlJSMetaSignalHandler(*other);
}

//  reads the data member QStringList
//      QQmlJSMetaSignalHandler::signalParameters
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_23QQmlJSMetaSignalHandler16signalParameters(
    QQmlJSMetaSignalHandler *self) {
  return &self->signalParameters;
}

//  writes the data member QStringList
//      QQmlJSMetaSignalHandler::signalParameters
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlJSMetaSignalHandler16signalParameters(
    QQmlJSMetaSignalHandler *self,
    const QList<QString> *value) {
  self->signalParameters = *value;
}

//  reads the data member bool QQmlJSMetaSignalHandler::isMultiline
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQmlJSMetaSignalHandler11isMultiline(
    QQmlJSMetaSignalHandler *self) {
  return self->isMultiline;
}

//  writes the data member bool QQmlJSMetaSignalHandler::isMultiline
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlJSMetaSignalHandler11isMultiline(
    QQmlJSMetaSignalHandler *self,
    bool value) {
  self->isMultiline = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>:
//      QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>()
extern "C" Q_DECL_EXPORT
QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler> *ritual_map_make_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler() {
  return new QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>();
}

//  QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>: insert(const Key
//      &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler(
    QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler> *self,
    const QQmlJS::SourceLocation *key,
    const QQmlJSMetaSignalHandler *value) {
  self->insert(*key, *value);
}

//  QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler(
    const QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler> *self) {
  return self->size();
}

//  QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>: the key at a
//      place
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_map_key_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler(
    const QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler> *self,
    long long index) {
  return new QQmlJS::SourceLocation(*std::next(self->keyBegin(), index));
}

//  QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>: the value at a
//      place
extern "C" Q_DECL_EXPORT
QQmlJSMetaSignalHandler *ritual_map_value_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler(
    const QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler> *self,
    long long index) {
  return new QQmlJSMetaSignalHandler(*std::next(self->constBegin(), index));
}

//  QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>: contains(const
//      Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler(
    const QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler> *self,
    const QQmlJS::SourceLocation *key) {
  return self->contains(*key);
}

//  QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>: value(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
QQmlJSMetaSignalHandler *ritual_map_get_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler(
    const QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler> *self,
    const QQmlJS::SourceLocation *key) {
  return new QQmlJSMetaSignalHandler(self->value(*key));
}

//  QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler(
    QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaSignalHandler, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaSignalHandler() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaSignalHandler>());
}

//  the QMetaType of QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler() {
  return new QMetaType(QMetaType::fromType<QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>>());
}

//  the QMetaAssociation of QHash<QQmlJS::SourceLocation,
//      QQmlJSMetaSignalHandler>, as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QQmlJS__SourceLocation_QQmlJSMetaSignalHandler() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>>());
}
