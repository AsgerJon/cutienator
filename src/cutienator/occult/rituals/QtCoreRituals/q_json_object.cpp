//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qjsonobject.h, Qt 6.12.0. Changes made here are lost. Edited by
//  hand on 2026-12-06: ritual_cute_json_object_insert_at and
//  ritual_cute_json_object_insert_at_latin1, for QJsonObject.insertAt,
//  with Qt's code they ran on, copied from Qt's source; taken out by hand
//  on 2026-12-08, with that code and its private header (Qt's public API
//  alone): Qt's template insertAt is private.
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



#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(QT_BOOTSTRAPPED)
#endif

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(QT_BOOTSTRAPPED)
#endif

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0) && !defined(QT_BOOTSTRAPPED)
#endif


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
