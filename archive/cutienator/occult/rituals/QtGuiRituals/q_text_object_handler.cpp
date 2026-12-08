//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qabstracttextdocumentlayout_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qabstracttextdocumentlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTextObjectHandler::QTextObjectHandler()
extern "C" Q_DECL_EXPORT
QTextObjectHandler *ritual_ZN18QTextObjectHandlerC1Ev() {
  return new QTextObjectHandler();
}

//  QTextObjectHandler::~QTextObjectHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextObjectHandlerD1Ev(QTextObjectHandler *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextObjectHandler::QTextObjectHandler(const QTextObjectHandler &other)
extern "C" Q_DECL_EXPORT
QTextObjectHandler *ritual_ZN18QTextObjectHandlerC1ERKS_(
    const QTextObjectHandler *other) {
  return new QTextObjectHandler(*other);
}

//  reads the data member QTextObjectInterface * QTextObjectHandler::iface
extern "C" Q_DECL_EXPORT
QTextObjectInterface *ritual_get_18QTextObjectHandler5iface(
    QTextObjectHandler *self) {
  return self->iface;
}

//  writes the data member QTextObjectInterface * QTextObjectHandler::iface
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextObjectHandler5iface(
    QTextObjectHandler *self,
    QTextObjectInterface *value) {
  self->iface = value;
}

//  Added by hand on 2026-11-30: the rituals of QHash<int,
//  QTextObjectHandler>, which the cute class calls; written as the generator
//  writes those of other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<int, QTextObjectHandler>: QHash<int, QTextObjectHandler>()
extern "C" Q_DECL_EXPORT
QHash<int, QTextObjectHandler> *ritual_map_make_QHash_int_QTextObjectHandler() {
  return new QHash<int, QTextObjectHandler>();
}

//  QHash<int, QTextObjectHandler>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QTextObjectHandler(
    QHash<int, QTextObjectHandler> *self,
    int key,
    const QTextObjectHandler *value) {
  self->insert(key, *value);
}

//  QHash<int, QTextObjectHandler>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QTextObjectHandler(
    const QHash<int, QTextObjectHandler> *self) {
  return self->size();
}

//  QHash<int, QTextObjectHandler>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QTextObjectHandler(
    const QHash<int, QTextObjectHandler> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QTextObjectHandler>: the value at a place
extern "C" Q_DECL_EXPORT
QTextObjectHandler *ritual_map_value_QHash_int_QTextObjectHandler(
    const QHash<int, QTextObjectHandler> *self,
    long long index) {
  return new QTextObjectHandler(*std::next(self->constBegin(), index));
}

//  QHash<int, QTextObjectHandler>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QTextObjectHandler(
    const QHash<int, QTextObjectHandler> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QTextObjectHandler>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QTextObjectHandler *ritual_map_get_QHash_int_QTextObjectHandler(
    const QHash<int, QTextObjectHandler> *self,
    int key) {
  return new QTextObjectHandler(self->value(key));
}

//  QHash<int, QTextObjectHandler>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QTextObjectHandler(QHash<int, QTextObjectHandler> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextObjectHandler, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextObjectHandler() {
  return new QMetaType(QMetaType::fromType<QTextObjectHandler>());
}

//  the QMetaType of QHash<int, QTextObjectHandler>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QTextObjectHandler() {
  return new QMetaType(QMetaType::fromType<QHash<int, QTextObjectHandler>>());
}

//  the QMetaAssociation of QHash<int, QTextObjectHandler>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QTextObjectHandler() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QTextObjectHandler>>());
}
