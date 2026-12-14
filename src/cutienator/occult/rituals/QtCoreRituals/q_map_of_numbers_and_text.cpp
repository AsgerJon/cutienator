//  Written by hand: the rituals of Qt's maps of text and numbers alone,
//  as 'QMap<QString, QString>', 'QMap<int, int>' (added 2026-12-14 for
//  'QShader::NativeShaderInfo') and 'QHash<int, int>'. Neither side is a
//  class the dev tooling writes a cute class for, so no ritual file of a
//  class holds these, as 'q_variant.cpp' holds those of 'QMap<int,
//  QVariant>'. Text goes by the address of a QString, a new one going
//  back; 'qsizetype' as 'long long', which is as wide everywhere. See
//  'MapExpert.getPlainKinds' of the dev tooling, which names these kinds.
#include <QtCore/qglobal.h>
#include <QtCore/qhash.h>
#include <QtCore/qmap.h>
#include <QtCore/qstring.h>
#include <iterator>
#include <QtCore/qmetatype.h>

//  QHash<int, int>: QHash<int, int>::QHash()
extern "C" Q_DECL_EXPORT
QHash<int, int> *ritual_map_make_QHash_int_int() {
  return new QHash<int, int>();
}

//  QHash<int, int>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_int(
    QHash<int, int> *self,
    int key,
    int value) {
  self->insert(key, value);
}

//  QHash<int, int>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_int(const QHash<int, int> *self) {
  return self->size();
}

//  QHash<int, int>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_int(
    const QHash<int, int> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, int>: the value at a place
extern "C" Q_DECL_EXPORT
int ritual_map_value_QHash_int_int(
    const QHash<int, int> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<int, int>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_int(const QHash<int, int> *self, int key) {
  return self->contains(key);
}

//  QHash<int, int>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
int ritual_map_get_QHash_int_int(const QHash<int, int> *self, int key) {
  return self->value(key);
}

//  QHash<int, int>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_int(QHash<int, int> *self) {
  delete self;
}

//  QHash<int, QString>: QHash<int, QString>::QHash()
extern "C" Q_DECL_EXPORT
QHash<int, QString> *ritual_map_make_QHash_int_QString() {
  return new QHash<int, QString>();
}

//  QHash<int, QString>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QString(
    QHash<int, QString> *self,
    int key,
    const QString *value) {
  self->insert(key, *value);
}

//  QHash<int, QString>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QString(
    const QHash<int, QString> *self) {
  return self->size();
}

//  QHash<int, QString>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QString(
    const QHash<int, QString> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QString>: the value at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_value_QHash_int_QString(
    const QHash<int, QString> *self,
    long long index) {
  return new QString(*std::next(self->constBegin(), index));
}

//  QHash<int, QString>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QString(
    const QHash<int, QString> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QString>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QString *ritual_map_get_QHash_int_QString(
    const QHash<int, QString> *self,
    int key) {
  return new QString(self->value(key));
}

//  QHash<int, QString>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QString(QHash<int, QString> *self) {
  delete self;
}

//  QHash<qsizetype, qsizetype>: QHash<qsizetype, qsizetype>::QHash()
extern "C" Q_DECL_EXPORT
QHash<qsizetype, qsizetype> *ritual_map_make_QHash_qsizetype_qsizetype() {
  return new QHash<qsizetype, qsizetype>();
}

//  QHash<qsizetype, qsizetype>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_qsizetype_qsizetype(
    QHash<qsizetype, qsizetype> *self,
    long long key,
    long long value) {
  self->insert(qsizetype(key), qsizetype(value));
}

//  QHash<qsizetype, qsizetype>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_qsizetype_qsizetype(
    const QHash<qsizetype, qsizetype> *self) {
  return self->size();
}

//  QHash<qsizetype, qsizetype>: the key at a place
extern "C" Q_DECL_EXPORT
long long ritual_map_key_QHash_qsizetype_qsizetype(
    const QHash<qsizetype, qsizetype> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<qsizetype, qsizetype>: the value at a place
extern "C" Q_DECL_EXPORT
long long ritual_map_value_QHash_qsizetype_qsizetype(
    const QHash<qsizetype, qsizetype> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<qsizetype, qsizetype>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_qsizetype_qsizetype(
    const QHash<qsizetype, qsizetype> *self,
    long long key) {
  return self->contains(qsizetype(key));
}

//  QHash<qsizetype, qsizetype>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
long long ritual_map_get_QHash_qsizetype_qsizetype(
    const QHash<qsizetype, qsizetype> *self,
    long long key) {
  return self->value(qsizetype(key));
}

//  QHash<qsizetype, qsizetype>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_qsizetype_qsizetype(
    QHash<qsizetype, qsizetype> *self) {
  delete self;
}

//  QMap<int, int>: QMap<int, int>::QMap()
extern "C" Q_DECL_EXPORT
QMap<int, int> *ritual_map_make_QMap_int_int() {
  return new QMap<int, int>();
}

//  QMap<int, int>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_int_int(
    QMap<int, int> *self,
    int key,
    int value) {
  self->insert(key, value);
}

//  QMap<int, int>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_int_int(const QMap<int, int> *self) {
  return self->size();
}

//  QMap<int, int>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QMap_int_int(
    const QMap<int, int> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<int, int>: the value at a place
extern "C" Q_DECL_EXPORT
int ritual_map_value_QMap_int_int(
    const QMap<int, int> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<int, int>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_int_int(const QMap<int, int> *self, int key) {
  return self->contains(key);
}

//  QMap<int, int>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
int ritual_map_get_QMap_int_int(const QMap<int, int> *self, int key) {
  return self->value(key);
}

//  QMap<int, int>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_int_int(QMap<int, int> *self) {
  delete self;
}

//  QMap<QString, QString>: QMap<QString, QString>::QMap()
extern "C" Q_DECL_EXPORT
QMap<QString, QString> *ritual_map_make_QMap_QString_QString() {
  return new QMap<QString, QString>();
}

//  QMap<QString, QString>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QString_QString(
    QMap<QString, QString> *self,
    const QString *key,
    const QString *value) {
  self->insert(*key, *value);
}

//  QMap<QString, QString>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QString_QString(
    const QMap<QString, QString> *self) {
  return self->size();
}

//  QMap<QString, QString>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QMap_QString_QString(
    const QMap<QString, QString> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMap<QString, QString>: the value at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_value_QMap_QString_QString(
    const QMap<QString, QString> *self,
    long long index) {
  return new QString(*std::next(self->constBegin(), index));
}

//  QMap<QString, QString>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QString_QString(
    const QMap<QString, QString> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMap<QString, QString>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QString *ritual_map_get_QMap_QString_QString(
    const QMap<QString, QString> *self,
    const QString *key) {
  return new QString(self->value(*key));
}

//  QMap<QString, QString>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QString_QString(QMap<QString, QString> *self) {
  delete self;
}

//  QMultiMap<int, QString>: QMultiMap<int, QString>::QMultiMap()
extern "C" Q_DECL_EXPORT
QMultiMap<int, QString> *ritual_map_make_QMultiMap_int_QString() {
  return new QMultiMap<int, QString>();
}

//  QMultiMap<int, QString>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiMap_int_QString(
    QMultiMap<int, QString> *self,
    int key,
    const QString *value) {
  self->insert(key, *value);
}

//  QMultiMap<int, QString>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiMap_int_QString(
    const QMultiMap<int, QString> *self) {
  return self->size();
}

//  QMultiMap<int, QString>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QMultiMap_int_QString(
    const QMultiMap<int, QString> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMultiMap<int, QString>: the value at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_value_QMultiMap_int_QString(
    const QMultiMap<int, QString> *self,
    long long index) {
  return new QString(*std::next(self->constBegin(), index));
}

//  QMultiMap<int, QString>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiMap_int_QString(
    const QMultiMap<int, QString> *self,
    int key) {
  return self->contains(key);
}

//  QMultiMap<int, QString>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QString *ritual_map_get_QMultiMap_int_QString(
    const QMultiMap<int, QString> *self,
    int key) {
  return new QString(self->value(key));
}

//  QMultiMap<int, QString>: ~QMultiMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiMap_int_QString(QMultiMap<int, QString> *self) {
  delete self;
}

//  The QMetaType of each kind above, as QMetaType::fromType gives it, and
//  its QMetaSequence or QMetaAssociation, as fromContainer gives it
//  (added by hand on 2026-12-06, as MetaTypeExpert writes it for the
//  kinds of a class): Qt knows such a type by its name only once
//  something has registered it.

//  the QMetaType of QHash<int, int>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_int() {
  return new QMetaType(QMetaType::fromType<QHash<int, int>>());
}

//  the QMetaType of QHash<int, QString>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QString() {
  return new QMetaType(QMetaType::fromType<QHash<int, QString>>());
}

//  the QMetaType of QHash<qsizetype, qsizetype>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_qsizetype_qsizetype() {
  return new QMetaType(QMetaType::fromType<QHash<qsizetype, qsizetype>>());
}

//  the QMetaType of QMap<int, int>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_int_int() {
  return new QMetaType(QMetaType::fromType<QMap<int, int>>());
}

//  the QMetaType of QMap<QString, QString>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QString_QString() {
  return new QMetaType(QMetaType::fromType<QMap<QString, QString>>());
}

//  the QMetaType of QMultiMap<int, QString>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMultiMap_int_QString() {
  return new QMetaType(QMetaType::fromType<QMultiMap<int, QString>>());
}

//  the QMetaAssociation of QHash<int, int>
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_int() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, int>>());
}

//  the QMetaAssociation of QHash<int, QString>
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QString() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QString>>());
}

//  the QMetaAssociation of QHash<qsizetype, qsizetype>
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_qsizetype_qsizetype() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<qsizetype, qsizetype>>());
}

//  the QMetaAssociation of QMap<int, int>
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_int_int() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QMap<int, int>>());
}

//  the QMetaAssociation of QMap<QString, QString>
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QString_QString() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QString, QString>>());
}

//  the QMetaAssociation of QMultiMap<int, QString>
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMultiMap_int_QString() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMultiMap<int, QString>>());
}
