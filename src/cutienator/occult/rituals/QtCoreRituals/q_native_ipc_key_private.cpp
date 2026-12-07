//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qtipccommon_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qtipccommon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qtipccommon.h>
#include <QtCore/qstring.h>

//  QString QNativeIpcKeyPrivate::legacyKey(const QNativeIpcKey &key)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QNativeIpcKeyPrivate9legacyKeyERK13QNativeIpcKey(
    const QNativeIpcKey *key) {
  return new QString(QNativeIpcKeyPrivate::legacyKey(*key));
}

//  void QNativeIpcKeyPrivate::setLegacyKey(QNativeIpcKey &key, const QString
//      &legacyKey)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QNativeIpcKeyPrivate12setLegacyKeyER13QNativeIpcKeyRK7QString(
    QNativeIpcKey *key,
    const QString *legacyKey) {
  QNativeIpcKeyPrivate::setLegacyKey(*key, *legacyKey);
}

//  void QNativeIpcKeyPrivate::setNativeAndLegacyKeys(QNativeIpcKey &key,
//      const QString &nativeKey, const QString &legacyKey)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QNativeIpcKeyPrivate22setNativeAndLegacyKeysER13QNativeIpcKeyRK7QStringS4_(
    QNativeIpcKey *key,
    const QString *nativeKey,
    const QString *legacyKey) {
  QNativeIpcKeyPrivate::setNativeAndLegacyKeys(*key, *nativeKey, *legacyKey);
}

//  QNativeIpcKeyPrivate *QNativeIpcKeyPrivate::makeExtended(QNativeIpcKey
//      &key)
extern "C" Q_DECL_EXPORT
QNativeIpcKeyPrivate *ritual_ZN20QNativeIpcKeyPrivate12makeExtendedER13QNativeIpcKey(
    QNativeIpcKey *key) {
  return QNativeIpcKeyPrivate::makeExtended(*key);
}

//  QNativeIpcKeyPrivate::~QNativeIpcKeyPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QNativeIpcKeyPrivateD1Ev(QNativeIpcKeyPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)

//  QNativeIpcKeyPrivate::QNativeIpcKeyPrivate()
extern "C" Q_DECL_EXPORT
QNativeIpcKeyPrivate *ritual_ZN20QNativeIpcKeyPrivateC1Ev() {
  return new QNativeIpcKeyPrivate();
}

//  QNativeIpcKeyPrivate::QNativeIpcKeyPrivate(const QNativeIpcKeyPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QNativeIpcKeyPrivate *ritual_ZN20QNativeIpcKeyPrivateC1ERKS_(
    const QNativeIpcKeyPrivate *other) {
  return new QNativeIpcKeyPrivate(*other);
}

//  reads the data member QString QNativeIpcKeyPrivate::legacyKey_
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QNativeIpcKeyPrivate10legacyKey_(
    QNativeIpcKeyPrivate *self) {
  return new QString(self->legacyKey_);
}

//  writes the data member QString QNativeIpcKeyPrivate::legacyKey_
extern "C" Q_DECL_EXPORT
void ritual_set_20QNativeIpcKeyPrivate10legacyKey_(
    QNativeIpcKeyPrivate *self,
    const QString *value) {
  self->legacyKey_ = *value;
}

#endif  // QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)

//  the QMetaType of QNativeIpcKeyPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeIpcKeyPrivate() {
  return new QMetaType(QMetaType::fromType<QNativeIpcKeyPrivate>());
}

#endif  // QT_CONFIG(sharedmemory) || QT_CONFIG(systemsemaphore)
