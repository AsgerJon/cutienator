//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpixmapcache_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpixmapcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPixmapCache::KeyData::KeyData()
extern "C" Q_DECL_EXPORT
QPixmapCache::KeyData *ritual_ZN12QPixmapCache7KeyDataC1Ev() {
  return new QPixmapCache::KeyData();
}

//  QPixmapCache::KeyData::KeyData(const KeyData &other)
extern "C" Q_DECL_EXPORT
QPixmapCache::KeyData *ritual_ZN12QPixmapCache7KeyDataC1ERKS0_(
    const QPixmapCache::KeyData *other) {
  return new QPixmapCache::KeyData(*other);
}

//  QPixmapCache::KeyData::~KeyData()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QPixmapCache7KeyDataD1Ev(QPixmapCache::KeyData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member QString QPixmapCache::KeyData::stringKey
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QPixmapCache7KeyData9stringKey(
    QPixmapCache::KeyData *self) {
  return new QString(self->stringKey);
}

//  writes the data member QString QPixmapCache::KeyData::stringKey
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixmapCache7KeyData9stringKey(
    QPixmapCache::KeyData *self,
    const QString *value) {
  self->stringKey = *value;
}

//  reads the data member bool QPixmapCache::KeyData::isValid
extern "C" Q_DECL_EXPORT
bool ritual_get_12QPixmapCache7KeyData7isValid(QPixmapCache::KeyData *self) {
  return self->isValid;
}

//  writes the data member bool QPixmapCache::KeyData::isValid
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixmapCache7KeyData7isValid(
    QPixmapCache::KeyData *self,
    bool value) {
  self->isValid = value;
}

//  reads the data member int QPixmapCache::KeyData::key
extern "C" Q_DECL_EXPORT
int ritual_get_12QPixmapCache7KeyData3key(QPixmapCache::KeyData *self) {
  return self->key;
}

//  writes the data member int QPixmapCache::KeyData::key
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixmapCache7KeyData3key(
    QPixmapCache::KeyData *self,
    int value) {
  self->key = value;
}

//  reads the data member int QPixmapCache::KeyData::ref
extern "C" Q_DECL_EXPORT
int ritual_get_12QPixmapCache7KeyData3ref(QPixmapCache::KeyData *self) {
  return self->ref;
}

//  writes the data member int QPixmapCache::KeyData::ref
extern "C" Q_DECL_EXPORT
void ritual_set_12QPixmapCache7KeyData3ref(
    QPixmapCache::KeyData *self,
    int value) {
  self->ref = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPixmapCache::KeyData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPixmapCache_KeyData() {
  return new QMetaType(QMetaType::fromType<QPixmapCache::KeyData>());
}
