//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qjsonobject.h, Qt 6.12.0. Changes made here are lost. Edited by
//  hand on 2026-12-06: ritual_cute_json_object_insert_at and
//  ritual_cute_json_object_insert_at_latin1, for QJsonObject.insertAt.
//  Qt's library offers its template 'QJsonObject::insertAt<T>' on Linux
//  alone, and the functions of 'QCborContainerPrivate' it runs on no
//  system, so their code is copied from Qt's source at the end of this
//  file.
#include <QtCore/qjsonobject.h>
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>
#include <QtCore/qjsonvalue.h>
#include <QtCore/qstringview.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <utility>
#include <QtCore/QString>
#include <QtCore/QJsonValue>
#include <QtCore/QJsonObject>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qcborvalue_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QJsonObject::QJsonObject()
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZN11QJsonObjectC1Ev() {
  return new QJsonObject();
}

//  QJsonObject::QJsonObject(std::initializer_list<std::pair<QString,
//      QJsonValue>> args)
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZN11QJsonObjectC1ESt16initializer_listISt4pairI7QString10QJsonValueEE(
    const std::initializer_list<std::pair<QString, QJsonValue>> *args) {
  return new QJsonObject(*args);
}

//  QJsonObject::~QJsonObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObjectD1Ev(QJsonObject *self) {
  delete self;
}

//  QJsonObject::QJsonObject(const QJsonObject &other)
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZN11QJsonObjectC1ERKS_(const QJsonObject *other) {
  return new QJsonObject(*other);
}

//  QJsonObject &QJsonObject::operator=(const QJsonObject &other)
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZN11QJsonObjectaSERKS_(
    QJsonObject *self,
    const QJsonObject *other) {
  return &(self->operator=(*other));
}

//  QJsonObject::QJsonObject(QJsonObject &&other)
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZN11QJsonObjectC1EOS_(QJsonObject *other) {
  return new QJsonObject(std::move(*other));
}

//  QJsonObject &QJsonObject::operator=(QJsonObject &&other)
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZN11QJsonObjectaSEOS_(
    QJsonObject *self,
    QJsonObject *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QJsonObject::swap(QJsonObject &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObject4swapERS_(QJsonObject *self, QJsonObject *other) {
  self->swap(*other);
}

//  QJsonObject QJsonObject::fromVariantMap(const QVariantMap &map)
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZN11QJsonObject14fromVariantMapERK4QMapI7QString8QVariantE(
    const QMap<QString, QVariant> *map) {
  return new QJsonObject(QJsonObject::fromVariantMap(*map));
}

//  QVariantMap QJsonObject::toVariantMap() const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK11QJsonObject12toVariantMapEv(
    const QJsonObject *self) {
  return new QMap<QString, QVariant>(self->toVariantMap());
}

//  QJsonObject QJsonObject::fromVariantHash(const QVariantHash &map)
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZN11QJsonObject15fromVariantHashERK5QHashI7QString8QVariantE(
    const QHash<QString, QVariant> *map) {
  return new QJsonObject(QJsonObject::fromVariantHash(*map));
}

//  QVariantHash QJsonObject::toVariantHash() const
extern "C" Q_DECL_EXPORT
QHash<QString, QVariant> *ritual_ZNK11QJsonObject13toVariantHashEv(
    const QJsonObject *self) {
  return new QHash<QString, QVariant>(self->toVariantHash());
}

//  QStringList QJsonObject::keys() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QJsonObject4keysEv(const QJsonObject *self) {
  return new QList<QString>(self->keys());
}

//  qsizetype QJsonObject::size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK11QJsonObject4sizeEv(const QJsonObject *self) {
  return self->size();
}

//  qsizetype QJsonObject::count() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK11QJsonObject5countEv(const QJsonObject *self) {
  return self->count();
}

//  qsizetype QJsonObject::length() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK11QJsonObject6lengthEv(const QJsonObject *self) {
  return self->length();
}

//  bool QJsonObject::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QJsonObject7isEmptyEv(const QJsonObject *self) {
  return self->isEmpty();
}

//  QJsonValue QJsonObject::value(const QString &key) const
extern "C" Q_DECL_EXPORT
QJsonValue *ritual_ZNK11QJsonObject5valueERK7QString(
    const QJsonObject *self,
    const QString *key) {
  return new QJsonValue(self->value(*key));
}

//  QJsonValue QJsonObject::operator[](const QString &key) const
extern "C" Q_DECL_EXPORT
QJsonValue *ritual_ZNK11QJsonObjectixERK7QString(
    const QJsonObject *self,
    const QString *key) {
  return new QJsonValue(self->operator[](*key));
}

//  QJsonValueRef QJsonObject::operator[](const QString &key)
extern "C" Q_DECL_EXPORT
QJsonValueRef *ritual_ZN11QJsonObjectixERK7QString(
    QJsonObject *self,
    const QString *key) {
  return new QJsonValueRef(self->operator[](*key));
}

//  QJsonValue QJsonObject::value(QStringView key) const
extern "C" Q_DECL_EXPORT
QJsonValue *ritual_ZNK11QJsonObject5valueE11QStringView(
    const QJsonObject *self,
    const QString *key) {
  return new QJsonValue(self->value(QStringView(*key)));
}

//  QJsonValue QJsonObject::value(QLatin1StringView key) const
extern "C" Q_DECL_EXPORT
QJsonValue *ritual_ZNK11QJsonObject5valueE13QLatin1String(
    const QJsonObject *self,
    const QLatin1String *key) {
  return new QJsonValue(self->value(*key));
}

//  QJsonValue QJsonObject::operator[](QStringView key) const
extern "C" Q_DECL_EXPORT
QJsonValue *ritual_ZNK11QJsonObjectixE11QStringView(
    const QJsonObject *self,
    const QString *key) {
  return new QJsonValue(self->operator[](QStringView(*key)));
}

//  QJsonValue QJsonObject::operator[](QLatin1StringView key) const
extern "C" Q_DECL_EXPORT
QJsonValue *ritual_ZNK11QJsonObjectixE13QLatin1String(
    const QJsonObject *self,
    const QLatin1String *key) {
  return new QJsonValue(self->operator[](*key));
}

//  QJsonValueRef QJsonObject::operator[](QStringView key)
extern "C" Q_DECL_EXPORT
QJsonValueRef *ritual_ZN11QJsonObjectixE11QStringView(
    QJsonObject *self,
    const QString *key) {
  return new QJsonValueRef(self->operator[](QStringView(*key)));
}

//  QJsonValueRef QJsonObject::operator[](QLatin1StringView key)
extern "C" Q_DECL_EXPORT
QJsonValueRef *ritual_ZN11QJsonObjectixE13QLatin1String(
    QJsonObject *self,
    const QLatin1String *key) {
  return new QJsonValueRef(self->operator[](*key));
}

//  void QJsonObject::remove(const QString &key)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObject6removeERK7QString(
    QJsonObject *self,
    const QString *key) {
  self->remove(*key);
}

//  QJsonValue QJsonObject::take(const QString &key)
extern "C" Q_DECL_EXPORT
QJsonValue *ritual_ZN11QJsonObject4takeERK7QString(
    QJsonObject *self,
    const QString *key) {
  return new QJsonValue(self->take(*key));
}

//  bool QJsonObject::contains(const QString &key) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QJsonObject8containsERK7QString(
    const QJsonObject *self,
    const QString *key) {
  return self->contains(*key);
}

//  void QJsonObject::remove(QStringView key)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObject6removeE11QStringView(
    QJsonObject *self,
    const QString *key) {
  self->remove(QStringView(*key));
}

//  void QJsonObject::remove(QLatin1StringView key)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObject6removeE13QLatin1String(
    QJsonObject *self,
    const QLatin1String *key) {
  self->remove(*key);
}

//  QJsonValue QJsonObject::take(QStringView key)
extern "C" Q_DECL_EXPORT
QJsonValue *ritual_ZN11QJsonObject4takeE11QStringView(
    QJsonObject *self,
    const QString *key) {
  return new QJsonValue(self->take(QStringView(*key)));
}

//  QJsonValue QJsonObject::take(QLatin1StringView key)
extern "C" Q_DECL_EXPORT
QJsonValue *ritual_ZN11QJsonObject4takeE13QLatin1String(
    QJsonObject *self,
    const QLatin1String *key) {
  return new QJsonValue(self->take(*key));
}

//  bool QJsonObject::contains(QStringView key) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QJsonObject8containsE11QStringView(
    const QJsonObject *self,
    const QString *key) {
  return self->contains(QStringView(*key));
}

//  bool QJsonObject::contains(QLatin1StringView key) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QJsonObject8containsE13QLatin1String(
    const QJsonObject *self,
    const QLatin1String *key) {
  return self->contains(*key);
}

//  iterator QJsonObject::begin()
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject5beginEv(QJsonObject *self) {
  return new QJsonObject::iterator(self->begin());
}

//  const_iterator QJsonObject::begin() const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject5beginEv(
    const QJsonObject *self) {
  return new QJsonObject::const_iterator(self->begin());
}

//  const_iterator QJsonObject::cbegin() const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject6cbeginEv(
    const QJsonObject *self) {
  return new QJsonObject::const_iterator(self->cbegin());
}

//  const_iterator QJsonObject::constBegin() const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject10constBeginEv(
    const QJsonObject *self) {
  return new QJsonObject::const_iterator(self->constBegin());
}

//  iterator QJsonObject::end()
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject3endEv(QJsonObject *self) {
  return new QJsonObject::iterator(self->end());
}

//  const_iterator QJsonObject::end() const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject3endEv(
    const QJsonObject *self) {
  return new QJsonObject::const_iterator(self->end());
}

//  const_iterator QJsonObject::cend() const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject4cendEv(
    const QJsonObject *self) {
  return new QJsonObject::const_iterator(self->cend());
}

//  const_iterator QJsonObject::constEnd() const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject8constEndEv(
    const QJsonObject *self) {
  return new QJsonObject::const_iterator(self->constEnd());
}

//  key_value_iterator QJsonObject::keyValueBegin()
extern "C" Q_DECL_EXPORT
QJsonObject::key_value_iterator *ritual_ZN11QJsonObject13keyValueBeginEv(
    QJsonObject *self) {
  return new QJsonObject::key_value_iterator(self->keyValueBegin());
}

//  key_value_iterator QJsonObject::keyValueEnd()
extern "C" Q_DECL_EXPORT
QJsonObject::key_value_iterator *ritual_ZN11QJsonObject11keyValueEndEv(
    QJsonObject *self) {
  return new QJsonObject::key_value_iterator(self->keyValueEnd());
}

//  const_key_value_iterator QJsonObject::keyValueBegin() const
extern "C" Q_DECL_EXPORT
QJsonObject::const_key_value_iterator *ritual_ZNK11QJsonObject13keyValueBeginEv(
    const QJsonObject *self) {
  return new QJsonObject::const_key_value_iterator(self->keyValueBegin());
}

//  const_key_value_iterator QJsonObject::constKeyValueBegin() const
extern "C" Q_DECL_EXPORT
QJsonObject::const_key_value_iterator *ritual_ZNK11QJsonObject18constKeyValueBeginEv(
    const QJsonObject *self) {
  return new QJsonObject::const_key_value_iterator(
      self->constKeyValueBegin());
}

//  const_key_value_iterator QJsonObject::keyValueEnd() const
extern "C" Q_DECL_EXPORT
QJsonObject::const_key_value_iterator *ritual_ZNK11QJsonObject11keyValueEndEv(
    const QJsonObject *self) {
  return new QJsonObject::const_key_value_iterator(self->keyValueEnd());
}

//  const_key_value_iterator QJsonObject::constKeyValueEnd() const
extern "C" Q_DECL_EXPORT
QJsonObject::const_key_value_iterator *ritual_ZNK11QJsonObject16constKeyValueEndEv(
    const QJsonObject *self) {
  return new QJsonObject::const_key_value_iterator(self->constKeyValueEnd());
}

//  iterator QJsonObject::erase(iterator it)
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject5eraseENS_8iteratorE(
    QJsonObject *self,
    const QJsonObject::iterator *it) {
  return new QJsonObject::iterator(self->erase(*it));
}

//  QtPrivate::QKeyValueRange<QJsonObject &> QJsonObject::asKeyValueRange()
extern "C" Q_DECL_EXPORT
QtPrivate::QKeyValueRange<QJsonObject &> *ritual_ZNR11QJsonObject15asKeyValueRangeEv(
    QJsonObject *self) {
  return new QtPrivate::QKeyValueRange<QJsonObject &>(
      self->asKeyValueRange());
}

//  QtPrivate::QKeyValueRange<const QJsonObject &>
//      QJsonObject::asKeyValueRange() const
extern "C" Q_DECL_EXPORT
QtPrivate::QKeyValueRange<const QJsonObject &> *ritual_ZNKR11QJsonObject15asKeyValueRangeEv(
    const QJsonObject *self) {
  return new QtPrivate::QKeyValueRange<const QJsonObject &>(
      self->asKeyValueRange());
}

//  iterator QJsonObject::find(const QString &key)
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject4findERK7QString(
    QJsonObject *self,
    const QString *key) {
  return new QJsonObject::iterator(self->find(*key));
}

//  const_iterator QJsonObject::find(const QString &key) const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject4findERK7QString(
    const QJsonObject *self,
    const QString *key) {
  return new QJsonObject::const_iterator(self->find(*key));
}

//  const_iterator QJsonObject::constFind(const QString &key) const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject9constFindERK7QString(
    const QJsonObject *self,
    const QString *key) {
  return new QJsonObject::const_iterator(self->constFind(*key));
}

//  iterator QJsonObject::insert(const QString &key, const QJsonValue &value)
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject6insertERK7QStringRK10QJsonValue(
    QJsonObject *self,
    const QString *key,
    const QJsonValue *value) {
  return new QJsonObject::iterator(self->insert(*key, *value));
}

//  iterator QJsonObject::find(QStringView key)
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject4findE11QStringView(
    QJsonObject *self,
    const QString *key) {
  return new QJsonObject::iterator(self->find(QStringView(*key)));
}

//  iterator QJsonObject::find(QLatin1StringView key)
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject4findE13QLatin1String(
    QJsonObject *self,
    const QLatin1String *key) {
  return new QJsonObject::iterator(self->find(*key));
}

//  const_iterator QJsonObject::find(QStringView key) const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject4findE11QStringView(
    const QJsonObject *self,
    const QString *key) {
  return new QJsonObject::const_iterator(self->find(QStringView(*key)));
}

//  const_iterator QJsonObject::find(QLatin1StringView key) const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject4findE13QLatin1String(
    const QJsonObject *self,
    const QLatin1String *key) {
  return new QJsonObject::const_iterator(self->find(*key));
}

//  const_iterator QJsonObject::constFind(QStringView key) const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject9constFindE11QStringView(
    const QJsonObject *self,
    const QString *key) {
  return new QJsonObject::const_iterator(self->constFind(QStringView(*key)));
}

//  const_iterator QJsonObject::constFind(QLatin1StringView key) const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_ZNK11QJsonObject9constFindE13QLatin1String(
    const QJsonObject *self,
    const QLatin1String *key) {
  return new QJsonObject::const_iterator(self->constFind(*key));
}

//  iterator QJsonObject::insert(QStringView key, const QJsonValue &value)
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject6insertE11QStringViewRK10QJsonValue(
    QJsonObject *self,
    const QString *key,
    const QJsonValue *value) {
  return new QJsonObject::iterator(self->insert(QStringView(*key), *value));
}

//  iterator QJsonObject::insert(QLatin1StringView key, const QJsonValue
//      &value)
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_ZN11QJsonObject6insertE13QLatin1StringRK10QJsonValue(
    QJsonObject *self,
    const QLatin1String *key,
    const QJsonValue *value) {
  return new QJsonObject::iterator(self->insert(*key, *value));
}

//  bool QJsonObject::empty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QJsonObject5emptyEv(const QJsonObject *self) {
  return self->empty();
}

//  bool operator==(const QJsonObject &lhs, const QJsonObject &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK11QJsonObjectS1_(
    const QJsonObject *lhs,
    const QJsonObject *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QJsonObject &lhs, const QJsonObject &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK11QJsonObjectS1_(
    const QJsonObject *lhs,
    const QJsonObject *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(const QJsonObject &lhs, const QJsonValue &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK11QJsonObjectRK10QJsonValue(
    const QJsonObject *lhs,
    const QJsonValue *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QJsonObject &lhs, const QJsonValue &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK11QJsonObjectRK10QJsonValue(
    const QJsonObject *lhs,
    const QJsonValue *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(const QJsonValue &lhs, const QJsonObject &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK10QJsonValueRK11QJsonObject(
    const QJsonValue *lhs,
    const QJsonObject *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QJsonValue &lhs, const QJsonObject &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK10QJsonValueRK11QJsonObject(
    const QJsonValue *lhs,
    const QJsonObject *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(const QJsonObject &lhs, const QJsonValueConstRef &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK11QJsonObjectRK18QJsonValueConstRef(
    const QJsonObject *lhs,
    const QJsonValueConstRef *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QJsonObject &lhs, const QJsonValueConstRef &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK11QJsonObjectRK18QJsonValueConstRef(
    const QJsonObject *lhs,
    const QJsonValueConstRef *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(const QJsonValueConstRef &lhs, const QJsonObject &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK18QJsonValueConstRefRK11QJsonObject(
    const QJsonValueConstRef *lhs,
    const QJsonObject *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QJsonValueConstRef &lhs, const QJsonObject &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK18QJsonValueConstRefRK11QJsonObject(
    const QJsonValueConstRef *lhs,
    const QJsonObject *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QDebug operator<<(QDebug a0, const QJsonObject &a1)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK11QJsonObject(
    const QDebug *a0,
    const QJsonObject *a1) {
  return new QDebug(operator<<(*a0, *a1));
}

//  QJsonObject::QJsonObject(QCborContainerPrivate *object)
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZN11QJsonObjectC1EP21QCborContainerPrivate(
    QCborContainerPrivate *object) {
  return new QJsonObject(object);
}

//  bool QJsonObject::detach(qsizetype reserve)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QJsonObject6detachEx(QJsonObject *self, qsizetype reserve) {
  return self->detach(reserve);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(QT_BOOTSTRAPPED)
//  QString QJsonObject::keyAt(qsizetype i) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QJsonObject5keyAtEx(
    const QJsonObject *self,
    qsizetype i) {
  return new QString(self->keyAt(i));
}
#endif

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(QT_BOOTSTRAPPED)
//  QJsonValue QJsonObject::valueAt(qsizetype i) const
extern "C" Q_DECL_EXPORT
QJsonValue *ritual_ZNK11QJsonObject7valueAtEx(
    const QJsonObject *self,
    qsizetype i) {
  return new QJsonValue(self->valueAt(i));
}
#endif

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(QT_BOOTSTRAPPED)
//  void QJsonObject::setValueAt(qsizetype i, const QJsonValue &val)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObject10setValueAtExRK10QJsonValue(
    QJsonObject *self,
    qsizetype i,
    const QJsonValue *val) {
  self->setValueAt(i, *val);
}
#endif

//  void QJsonObject::removeAt(qsizetype i)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QJsonObject8removeAtEx(QJsonObject *self, qsizetype i) {
  self->removeAt(i);
}

//  QMap<QString, QJsonObject>: QMap<QString, QJsonObject>()
extern "C" Q_DECL_EXPORT
QMap<QString, QJsonObject> *ritual_map_make_QMap_QString_QJsonObject() {
  return new QMap<QString, QJsonObject>();
}

//  QMap<QString, QJsonObject>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QString_QJsonObject(
    QMap<QString, QJsonObject> *self,
    const QString *key,
    const QJsonObject *value) {
  self->insert(*key, *value);
}

//  QMap<QString, QJsonObject>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QString_QJsonObject(
    const QMap<QString, QJsonObject> *self) {
  return self->size();
}

//  QMap<QString, QJsonObject>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QMap_QString_QJsonObject(
    const QMap<QString, QJsonObject> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMap<QString, QJsonObject>: the value at a place
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_map_value_QMap_QString_QJsonObject(
    const QMap<QString, QJsonObject> *self,
    long long index) {
  return new QJsonObject(*std::next(self->constBegin(), index));
}

//  QMap<QString, QJsonObject>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QString_QJsonObject(
    const QMap<QString, QJsonObject> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMap<QString, QJsonObject>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_map_get_QMap_QString_QJsonObject(
    const QMap<QString, QJsonObject> *self,
    const QString *key) {
  return new QJsonObject(self->value(*key));
}

//  QMap<QString, QJsonObject>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QString_QJsonObject(
    QMap<QString, QJsonObject> *self) {
  delete self;
}

//  a QJsonObject::key_value_iterator a ritual of QJsonObject gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QJsonObject__QJsonObject_key_value_iterator(
    QJsonObject::key_value_iterator *self) {
  delete self;
}

//  a QJsonObject::const_key_value_iterator a ritual of QJsonObject gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QJsonObject__QJsonObject_const_key_value_iterator(
    QJsonObject::const_key_value_iterator *self) {
  delete self;
}

//  a QtPrivate::QKeyValueRange<QJsonObject &> a ritual of QJsonObject gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QJsonObject__QtPrivate_QKeyValueRange_QJsonObject(
    QtPrivate::QKeyValueRange<QJsonObject &> *self) {
  delete self;
}

//  a QtPrivate::QKeyValueRange<const QJsonObject &> a ritual of QJsonObject
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QJsonObject__QtPrivate_QKeyValueRange_const_QJsonObject(
    QtPrivate::QKeyValueRange<const QJsonObject &> *self) {
  delete self;
}

//  Added by hand on 2026-11-30: the rituals of QHash<int,
//  QJsonObject::const_iterator>, which the cute class calls; written as the
//  generator writes those of other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<int, QJsonObject::const_iterator>: QHash<int, QJsonObject::const_iterator>()
extern "C" Q_DECL_EXPORT
QHash<int, QJsonObject::const_iterator> *ritual_map_make_QHash_int_QJsonObject() {
  return new QHash<int, QJsonObject::const_iterator>();
}

//  QHash<int, QJsonObject::const_iterator>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QJsonObject(
    QHash<int, QJsonObject::const_iterator> *self,
    int key,
    const QJsonObject::const_iterator *value) {
  self->insert(key, *value);
}

//  QHash<int, QJsonObject::const_iterator>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QJsonObject(
    const QHash<int, QJsonObject::const_iterator> *self) {
  return self->size();
}

//  QHash<int, QJsonObject::const_iterator>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QJsonObject(
    const QHash<int, QJsonObject::const_iterator> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QJsonObject::const_iterator>: the value at a place
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_map_value_QHash_int_QJsonObject(
    const QHash<int, QJsonObject::const_iterator> *self,
    long long index) {
  return new QJsonObject::const_iterator(*std::next(self->constBegin(), index));
}

//  QHash<int, QJsonObject::const_iterator>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QJsonObject(
    const QHash<int, QJsonObject::const_iterator> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QJsonObject::const_iterator>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QJsonObject::const_iterator *ritual_map_get_QHash_int_QJsonObject(
    const QHash<int, QJsonObject::const_iterator> *self,
    int key) {
  return new QJsonObject::const_iterator(self->value(key));
}

//  QHash<int, QJsonObject::const_iterator>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QJsonObject(QHash<int, QJsonObject::const_iterator> *self) {
  delete self;
}

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it, and with
//  'QtCbor::' before the names 'Element' and 'ByteData', which
//  Qt's file reaches by its line 'using namespace QtCbor;'.

//  from src/corelib/serialization/qcborvalue.cpp, line 31, as _ZN28QExplicitlySharedDataPointerI21QCborContainerPrivateED1Ev
//  Copied by hand on 2026-12-06. Qt writes
//  'QT_DEFINE_QESDP_SPECIALIZATION_DTOR(QCborContainerPrivate)'; this is
//  the macro of Qt behind that one, with 'inline' in the place it has
//  for the word.
QT_DEFINE_QSDP_SPECIALIZATION_DTOR_COMMON(
    QExplicitlySharedDataPointer, QCborContainerPrivate, inline)

//  from src/corelib/serialization/qcborvalue.cpp, line 905, as _ZN21QCborContainerPrivateD1Ev
//  Copied by hand on 2026-12-06.
inline QCborContainerPrivate::~QCborContainerPrivate()
{
    // Do the depth-first search of all containers, and delete them
    // bottom-to-top, so that the d-tor never recurses.
    // We cannot use an approach with storing the elements to be removed in
    // a container, because the container itself may throw on reallocation, and
    // we do not want it in the d-tor.
    // So, use the nextToDelete member of QCborContainerPrivate to first create
    // a linked list of containers to be checked, and then build another linked
    // list of the elements to be removed.
    QCborContainerPrivate *pendingContainers = nullptr;
    QCborContainerPrivate *toBeDeleted = nullptr;

    auto appendNestedContainers = [&pendingContainers](QCborContainerPrivate *priv) {
        for (const QtCbor::Element &e : std::as_const(priv->elements)) {
            // only append if it actually has to be deleted
            if ((e.flags & QtCbor::Element::IsContainer) == 0)
                continue; // not a container
            if (e.container->ref.deref())
                continue; // still referenced
            if (e.container->elements.isEmpty()) {
                // empty container - delete immediately
                delete e.container;
            } else {
                e.container->nextToDelete = pendingContainers;
                pendingContainers = e.container;
            }
        }
    };

    // first, add our nested containers
    appendNestedContainers(this);

    // then try do descend deeper into the tree
    while (pendingContainers) {
        QCborContainerPrivate *priv = pendingContainers;
        pendingContainers = priv->nextToDelete;

        // Move priv into the list of containers that can now be deleted.
        priv->nextToDelete = toBeDeleted;
        toBeDeleted = priv;

        // collect priv's children
        appendNestedContainers(priv);
    }

    // Now actually delete everything
    while (toBeDeleted) {
        QCborContainerPrivate *priv = toBeDeleted;
        toBeDeleted = priv->nextToDelete;

        // Clear the elements, so that we do not recurse again.
        // We cannot use QList::clear(), because it might allocate.
        // Use move-assignment instead.
        priv->elements = QList<QtCbor::Element>();

        delete priv;
    }
}

//  from src/corelib/serialization/qcborvalue.cpp, line 965, as _ZN21QCborContainerPrivate7compactEv
//  Copied by hand on 2026-12-06.
inline void QCborContainerPrivate::compact()
{
    if (usedData > data.size() / 2)
        return;

    // 50% savings if we recreate the byte data
    QByteArray newData;
    QByteArray::size_type newUsedData = 0;
    // Compact only elements that have byte data.
    // Nested containers will be compacted when their data changes.
    for (auto &e : elements) {
        if (e.flags & QtCbor::Element::HasByteData) {
            if (const QtCbor::ByteData *b = byteData(e))
                e.value = addByteDataImpl(newData, newUsedData, b->byte(), b->len);
        }
    }
    data = newData;
    usedData = newUsedData;
}

//  from src/corelib/serialization/qcborvalue.cpp, line 985, as _ZN21QCborContainerPrivate5cloneEPS_x
//  Copied by hand on 2026-12-06.
inline QCborContainerPrivate *QCborContainerPrivate::clone(QCborContainerPrivate *d, qsizetype reserved)
{
    if (!d) {
        d = new QCborContainerPrivate;
    } else {
        // in case QList::reserve throws
        QExplicitlySharedDataPointer u(new QCborContainerPrivate(*d));
        if (reserved >= 0) {
            u->elements.reserve(reserved);
            u->compact();
        }

        d = u.take();
        d->ref.storeRelaxed(0);

        for (auto &e : std::as_const(d->elements)) {
            if (e.flags & QtCbor::Element::IsContainer)
                e.container->ref.ref();
        }
    }
    return d;
}

//  from src/corelib/serialization/qcborvalue.cpp, line 1038, as _ZN21QCborContainerPrivate17replaceAt_complexERN6QtCbor7ElementERK10QCborValueNS_20ContainerDispositionE
//  Copied by hand on 2026-12-06.
inline void QCborContainerPrivate::replaceAt_complex(QtCbor::Element &e, const QCborValue &value, ContainerDisposition disp)
{
    if (value.n < 0) {
        // This QCborValue is an array, map, or tagged value (container points
        // to itself).

        // detect self-assignment
        if (Q_UNLIKELY(this == value.container)) {
            Q_ASSERT(ref.loadRelaxed() >= 2);
            if (disp == MoveContainer)
                ref.deref();    // not deref() because it can't drop to 0
            QCborContainerPrivate *d = QCborContainerPrivate::clone(this);
            d->elements.detach();
            d->ref.storeRelaxed(1);
            e.container = d;
        } else {
            e.container = value.container;
            if (disp == CopyContainer)
                e.container->ref.ref();
        }

        e.type = value.type();
        e.flags = QtCbor::Element::IsContainer;
    } else {
        // String data, copy contents
        e = value.container->elements.at(value.n);

        // Copy string data, if any
        if (const QtCbor::ByteData *b = value.container->byteData(value.n)) {
            const auto flags = e.flags;
            // The element e has an invalid e.value, because it is copied from
            // value. It means that calling compact() will trigger an assertion
            // or just silently corrupt the data.
            // Temporarily unset the Element::HasByteData flag in order to skip
            // the element e in the call to compact().
            e.flags = e.flags & ~QtCbor::Element::HasByteData;
            if (this == value.container) {
                const QByteArray valueData = b->toByteArray();
                compact();
                e.value = addByteData(valueData, valueData.size());
            } else {
                compact();
                e.value = addByteData(b->byte(), b->len);
            }
            // restore the flags
            e.flags = flags;
        }

        if (disp == MoveContainer)
            value.container->deref();
    }
}

//  from src/corelib/serialization/qjsonobject.cpp, line 463, as _ZN11QJsonObject8insertAtI11QStringViewEENS_8iteratorExT_RK10QJsonValueb
//  Copied by hand on 2026-12-06.
template <typename T>
QJsonObject::iterator QJsonObject::insertAt(qsizetype pos, T key, const QJsonValue &value, bool keyExists)
{
    if (o)
        detach(o->elements.size() / 2 + (keyExists ? 0 : 1));
    else
        o = new QCborContainerPrivate;

    if (keyExists) {
        o->replaceAt(pos + 1, QCborValue::fromJsonValue(value));
    } else {
        o->insertAt(pos, key);
        o->insertAt(pos + 1, QCborValue::fromJsonValue(value));
    }
    return {this, pos / 2};
}
//  -----------------------------------------------------------------------

//  Added by hand on 2026-12-06, for QJsonObject.insertAt: Qt's template
//  'iterator QJsonObject::insertAt<T>(qsizetype i, T key, const QJsonValue
//  &val, bool exists)' with T = QStringView, as Qt's own 'insert(const
//  QString &key, const QJsonValue &value)' reaches it.
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_cute_json_object_insert_at(
    QJsonObject *self,
    qsizetype i,
    const QString *key,
    const QJsonValue *val,
    bool exists) {
  return new QJsonObject::iterator(
      self->insertAt(i, QStringView(*key), *val, exists));
}

//  Added by hand on 2026-12-06, for QJsonObject.insertAt: the same
//  template with T = QLatin1StringView.
extern "C" Q_DECL_EXPORT
QJsonObject::iterator *ritual_cute_json_object_insert_at_latin1(
    QJsonObject *self,
    qsizetype i,
    const QLatin1String *key,
    const QJsonValue *val,
    bool exists) {
  return new QJsonObject::iterator(self->insertAt(i, *key, *val, exists));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QJsonObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJsonObject() {
  return new QMetaType(QMetaType::fromType<QJsonObject>());
}

//  the QMetaType of QMap<QString, QJsonObject>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QString_QJsonObject() {
  return new QMetaType(QMetaType::fromType<QMap<QString, QJsonObject>>());
}

//  the QMetaAssociation of QMap<QString, QJsonObject>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QString_QJsonObject() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QString, QJsonObject>>());
}

//  the QMetaType of QHash<int, QJsonObject>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QJsonObject() {
  return new QMetaType(QMetaType::fromType<QHash<int, QJsonObject>>());
}

//  the QMetaAssociation of QHash<int, QJsonObject>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QJsonObject() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QJsonObject>>());
}
