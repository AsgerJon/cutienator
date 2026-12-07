//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qmediametadata.h, Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/qmediametadata.h>
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>
#include <QtMultimedia/QMediaMetaData>

//  QVariant QMediaMetaData::value(Key k) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK14QMediaMetaData5valueENS_3KeyE(
    const QMediaMetaData *self,
    QMediaMetaData::Key k) {
  return new QVariant(self->value(k));
}

//  void QMediaMetaData::insert(Key k, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaMetaData6insertENS_3KeyERK8QVariant(
    QMediaMetaData *self,
    QMediaMetaData::Key k,
    const QVariant *value) {
  self->insert(k, *value);
}

//  void QMediaMetaData::remove(Key k)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaMetaData6removeENS_3KeyE(
    QMediaMetaData *self,
    QMediaMetaData::Key k) {
  self->remove(k);
}

//  QList<Key> QMediaMetaData::keys() const
extern "C" Q_DECL_EXPORT
QList<QMediaMetaData::Key> *ritual_ZNK14QMediaMetaData4keysEv(
    const QMediaMetaData *self) {
  return new QList<QMediaMetaData::Key>(self->keys());
}

//  QVariant &QMediaMetaData::operator[](Key k)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN14QMediaMetaDataixENS_3KeyE(
    QMediaMetaData *self,
    QMediaMetaData::Key k) {
  return &(self->operator[](k));
}

//  void QMediaMetaData::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaMetaData5clearEv(QMediaMetaData *self) {
  self->clear();
}

//  bool QMediaMetaData::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QMediaMetaData7isEmptyEv(const QMediaMetaData *self) {
  return self->isEmpty();
}

//  QString QMediaMetaData::stringValue(Key k) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QMediaMetaData11stringValueENS_3KeyE(
    const QMediaMetaData *self,
    QMediaMetaData::Key k) {
  return new QString(self->stringValue(k));
}

//  QString QMediaMetaData::metaDataKeyToString(Key k)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QMediaMetaData19metaDataKeyToStringENS_3KeyE(
    QMediaMetaData::Key k) {
  return new QString(QMediaMetaData::metaDataKeyToString(k));
}

//  QDebug operator<<(QDebug a0, const QMediaMetaData &a1)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK14QMediaMetaData(
    const QDebug *a0,
    const QMediaMetaData *a1) {
  return new QDebug(operator<<(*a0, *a1));
}

//  bool operator==(const QMediaMetaData &a, const QMediaMetaData &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK14QMediaMetaDataS1_(
    const QMediaMetaData *a,
    const QMediaMetaData *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QMediaMetaData &a, const QMediaMetaData &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK14QMediaMetaDataS1_(
    const QMediaMetaData *a,
    const QMediaMetaData *b) {
  return operator!=(*a, *b);
}

//  QMetaType QMediaMetaData::keyType(Key key)
extern "C" Q_DECL_EXPORT
QMetaType *ritual_ZN14QMediaMetaData7keyTypeENS_3KeyE(
    QMediaMetaData::Key key) {
  return new QMetaType(QMediaMetaData::keyType(key));
}

//  QMediaMetaData::~QMediaMetaData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaMetaDataD1Ev(QMediaMetaData *self) {
  delete self;
}

//  QList<QMediaMetaData>::QList()
extern "C" Q_DECL_EXPORT
QList<QMediaMetaData> *ritual_list_make_QMediaMetaData() {
  return new QList<QMediaMetaData>();
}

//  void QList<QMediaMetaData>::append(const QMediaMetaData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QMediaMetaData(
    QList<QMediaMetaData> *self,
    const QMediaMetaData *element) {
  self->append(*element);
}

//  qsizetype QList<QMediaMetaData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QMediaMetaData(
    const QList<QMediaMetaData> *self) {
  return self->size();
}

//  const QMediaMetaData &QList<QMediaMetaData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMediaMetaData *ritual_list_at_QMediaMetaData(
    const QList<QMediaMetaData> *self,
    long long index) {
  return new QMediaMetaData(self->at(index));
}

//  QList<QMediaMetaData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QMediaMetaData(QList<QMediaMetaData> *self) {
  delete self;
}

//  a QList<QMediaMetaData::Key> a ritual of QMediaMetaData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QMediaMetaData__QList_QMediaMetaData_Key(
    QList<QMediaMetaData::Key> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMediaMetaData::QMediaMetaData()
extern "C" Q_DECL_EXPORT
QMediaMetaData *ritual_ZN14QMediaMetaDataC1Ev() {
  return new QMediaMetaData();
}

//  QMediaMetaData::QMediaMetaData(const QMediaMetaData &other)
extern "C" Q_DECL_EXPORT
QMediaMetaData *ritual_ZN14QMediaMetaDataC1ERKS_(
    const QMediaMetaData *other) {
  return new QMediaMetaData(*other);
}

//  QList<QMediaMetaData::Key>::QList()
extern "C" Q_DECL_EXPORT
QList<QMediaMetaData::Key> *ritual_list_make_QMediaMetaData__Key() {
  return new QList<QMediaMetaData::Key>();
}

//  void QList<QMediaMetaData::Key>::append(const QMediaMetaData::Key &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QMediaMetaData__Key(
    QList<QMediaMetaData::Key> *self,
    QMediaMetaData::Key element) {
  self->append(element);
}

//  qsizetype QList<QMediaMetaData::Key>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QMediaMetaData__Key(
    const QList<QMediaMetaData::Key> *self) {
  return self->size();
}

//  const QMediaMetaData::Key &QList<QMediaMetaData::Key>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QMediaMetaData::Key ritual_list_at_QMediaMetaData__Key(
    const QList<QMediaMetaData::Key> *self,
    long long index) {
  return self->at(index);
}

//  QList<QMediaMetaData::Key>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QMediaMetaData__Key(QList<QMediaMetaData::Key> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<Key, QVariant> QMediaMetaData::data
extern "C" Q_DECL_EXPORT
QHash<QMediaMetaData::Key, QVariant> *ritual_get_14QMediaMetaData4data(
    QMediaMetaData *self) {
  return &self->data;
}

//  writes the data member QHash<Key, QVariant> QMediaMetaData::data
extern "C" Q_DECL_EXPORT
void ritual_set_14QMediaMetaData4data(
    QMediaMetaData *self,
    const QHash<QMediaMetaData::Key, QVariant> *value) {
  self->data = *value;
}

//  QHash<QMediaMetaData::Key, QVariant>: QHash<QMediaMetaData::Key,
//      QVariant>()
extern "C" Q_DECL_EXPORT
QHash<QMediaMetaData::Key, QVariant> *ritual_map_make_QHash_QMediaMetaData__Key_QVariant() {
  return new QHash<QMediaMetaData::Key, QVariant>();
}

//  QHash<QMediaMetaData::Key, QVariant>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QMediaMetaData__Key_QVariant(
    QHash<QMediaMetaData::Key, QVariant> *self,
    QMediaMetaData::Key key,
    const QVariant *value) {
  self->insert(key, *value);
}

//  QHash<QMediaMetaData::Key, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QMediaMetaData__Key_QVariant(
    const QHash<QMediaMetaData::Key, QVariant> *self) {
  return self->size();
}

//  QHash<QMediaMetaData::Key, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
QMediaMetaData::Key ritual_map_key_QHash_QMediaMetaData__Key_QVariant(
    const QHash<QMediaMetaData::Key, QVariant> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QMediaMetaData::Key, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_value_QHash_QMediaMetaData__Key_QVariant(
    const QHash<QMediaMetaData::Key, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QHash<QMediaMetaData::Key, QVariant>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QMediaMetaData__Key_QVariant(
    const QHash<QMediaMetaData::Key, QVariant> *self,
    QMediaMetaData::Key key) {
  return self->contains(key);
}

//  QHash<QMediaMetaData::Key, QVariant>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_get_QHash_QMediaMetaData__Key_QVariant(
    const QHash<QMediaMetaData::Key, QVariant> *self,
    QMediaMetaData::Key key) {
  return new QVariant(self->value(key));
}

//  QHash<QMediaMetaData::Key, QVariant>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QMediaMetaData__Key_QVariant(
    QHash<QMediaMetaData::Key, QVariant> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QMediaMetaData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMediaMetaData() {
  return new QMetaType(QMetaType::fromType<QMediaMetaData>());
}

//  the meta-object moc wrote for QMediaMetaData, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QMediaMetaData() {
  return &QMediaMetaData::staticMetaObject;
}

//  the QMetaType of QList<QMediaMetaData::Key>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QMediaMetaData__Key() {
  return new QMetaType(QMetaType::fromType<QList<QMediaMetaData::Key>>());
}

//  the QMetaSequence of QList<QMediaMetaData::Key>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QMediaMetaData__Key() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QMediaMetaData::Key>>());
}

//  the QMetaType of QList<QMediaMetaData>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QMediaMetaData() {
  return new QMetaType(QMetaType::fromType<QList<QMediaMetaData>>());
}

//  the QMetaSequence of QList<QMediaMetaData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QMediaMetaData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QMediaMetaData>>());
}

//  the QMetaType of QHash<QMediaMetaData::Key, QVariant>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QMediaMetaData__Key_QVariant() {
  return new QMetaType(QMetaType::fromType<QHash<QMediaMetaData::Key, QVariant>>());
}

//  the QMetaAssociation of QHash<QMediaMetaData::Key, QVariant>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QMediaMetaData__Key_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QMediaMetaData::Key, QVariant>>());
}
