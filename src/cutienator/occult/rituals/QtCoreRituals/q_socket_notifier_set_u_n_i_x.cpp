//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qeventdispatcher_unix_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qeventdispatcher_unix_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSocketNotifierSetUNIX::QSocketNotifierSetUNIX()
extern "C" Q_DECL_EXPORT
QSocketNotifierSetUNIX *ritual_ZN22QSocketNotifierSetUNIXC1Ev() {
  return new QSocketNotifierSetUNIX();
}

//  bool QSocketNotifierSetUNIX::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QSocketNotifierSetUNIX7isEmptyEv(
    const QSocketNotifierSetUNIX *self) {
  return self->isEmpty();
}

//  short QSocketNotifierSetUNIX::events() const
extern "C" Q_DECL_EXPORT
short ritual_ZNK22QSocketNotifierSetUNIX6eventsEv(
    const QSocketNotifierSetUNIX *self) {
  return self->events();
}

//  QSocketNotifierSetUNIX::~QSocketNotifierSetUNIX()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSocketNotifierSetUNIXD1Ev(QSocketNotifierSetUNIX *self) {
  delete self;
}

#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  QSocketNotifierSetUNIX::QSocketNotifierSetUNIX(const
//      QSocketNotifierSetUNIX &other)
extern "C" Q_DECL_EXPORT
QSocketNotifierSetUNIX *ritual_ZN22QSocketNotifierSetUNIXC1ERKS_(
    const QSocketNotifierSetUNIX *other) {
  return new QSocketNotifierSetUNIX(*other);
}

#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  Added by hand on 2026-11-30: the rituals of QHash<int,
//  QSocketNotifierSetUNIX>, which the cute class calls; written as the
//  generator writes those of other maps.
#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<int, QSocketNotifierSetUNIX>: QHash<int, QSocketNotifierSetUNIX>()
extern "C" Q_DECL_EXPORT
QHash<int, QSocketNotifierSetUNIX> *ritual_map_make_QHash_int_QSocketNotifierSetUNIX() {
  return new QHash<int, QSocketNotifierSetUNIX>();
}

//  QHash<int, QSocketNotifierSetUNIX>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QSocketNotifierSetUNIX(
    QHash<int, QSocketNotifierSetUNIX> *self,
    int key,
    const QSocketNotifierSetUNIX *value) {
  self->insert(key, *value);
}

//  QHash<int, QSocketNotifierSetUNIX>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QSocketNotifierSetUNIX(
    const QHash<int, QSocketNotifierSetUNIX> *self) {
  return self->size();
}

//  QHash<int, QSocketNotifierSetUNIX>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QSocketNotifierSetUNIX(
    const QHash<int, QSocketNotifierSetUNIX> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QSocketNotifierSetUNIX>: the value at a place
extern "C" Q_DECL_EXPORT
QSocketNotifierSetUNIX *ritual_map_value_QHash_int_QSocketNotifierSetUNIX(
    const QHash<int, QSocketNotifierSetUNIX> *self,
    long long index) {
  return new QSocketNotifierSetUNIX(*std::next(self->constBegin(), index));
}

//  QHash<int, QSocketNotifierSetUNIX>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QSocketNotifierSetUNIX(
    const QHash<int, QSocketNotifierSetUNIX> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QSocketNotifierSetUNIX>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QSocketNotifierSetUNIX *ritual_map_get_QHash_int_QSocketNotifierSetUNIX(
    const QHash<int, QSocketNotifierSetUNIX> *self,
    int key) {
  return new QSocketNotifierSetUNIX(self->value(key));
}

//  QHash<int, QSocketNotifierSetUNIX>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QSocketNotifierSetUNIX(QHash<int, QSocketNotifierSetUNIX> *self) {
  delete self;
}
#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_UNIX) && !defined(Q_OS_WASM)

//  the QMetaType of QSocketNotifierSetUNIX, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSocketNotifierSetUNIX() {
  return new QMetaType(QMetaType::fromType<QSocketNotifierSetUNIX>());
}

//  the QMetaType of QHash<int, QSocketNotifierSetUNIX>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QSocketNotifierSetUNIX() {
  return new QMetaType(QMetaType::fromType<QHash<int, QSocketNotifierSetUNIX>>());
}

//  the QMetaAssociation of QHash<int, QSocketNotifierSetUNIX>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QSocketNotifierSetUNIX() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QSocketNotifierSetUNIX>>());
}

#endif  // defined(Q_OS_UNIX) && !defined(Q_OS_WASM)
