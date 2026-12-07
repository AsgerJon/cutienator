//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/qprotobufrepeatediterator.h, Qt 6.12.0. Changes made here are
//  lost. Edited by hand on 2026-12-06:
//  ritual_cute_repeated_iterator_from_hash, for
//  QProtobufRepeatedIterator.fromHash.
#include <QtProtobuf/qprotobufrepeatediterator.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qhash.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qstring.h>

//  QProtobufRepeatedIterator::QProtobufRepeatedIterator()
extern "C" Q_DECL_EXPORT
QProtobufRepeatedIterator *ritual_ZN25QProtobufRepeatedIteratorC1Ev() {
  return new QProtobufRepeatedIterator();
}

//  QProtobufRepeatedIterator::~QProtobufRepeatedIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QProtobufRepeatedIteratorD1Ev(
    QProtobufRepeatedIterator *self) {
  delete self;
}

//  QProtobufRepeatedIterator::QProtobufRepeatedIterator(QProtobufRepeatedIte
//      rator &&other)
extern "C" Q_DECL_EXPORT
QProtobufRepeatedIterator *ritual_ZN25QProtobufRepeatedIteratorC1EOS_(
    QProtobufRepeatedIterator *other) {
  return new QProtobufRepeatedIterator(std::move(*other));
}

//  QProtobufRepeatedIterator
//      &QProtobufRepeatedIterator::operator=(QProtobufRepeatedIterator
//      &&other)
extern "C" Q_DECL_EXPORT
QProtobufRepeatedIterator *ritual_ZN25QProtobufRepeatedIteratoraSEOS_(
    QProtobufRepeatedIterator *self,
    QProtobufRepeatedIterator *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QProtobufRepeatedIterator::swap(QProtobufRepeatedIterator &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QProtobufRepeatedIterator4swapERS_(
    QProtobufRepeatedIterator *self,
    QProtobufRepeatedIterator *other) {
  self->swap(*other);
}

//  bool QProtobufRepeatedIterator::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QProtobufRepeatedIterator7isValidEv(
    const QProtobufRepeatedIterator *self) {
  return self->isValid();
}

//  bool QProtobufRepeatedIterator::hasNext() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QProtobufRepeatedIterator7hasNextEv(
    const QProtobufRepeatedIterator *self) {
  return self->hasNext();
}

//  QProtobufMessage *QProtobufRepeatedIterator::next()
extern "C" Q_DECL_EXPORT
QProtobufMessage *ritual_ZN25QProtobufRepeatedIterator4nextEv(
    QProtobufRepeatedIterator *self) {
  return self->next();
}

//  QProtobufMessage *QProtobufRepeatedIterator::addNext()
extern "C" Q_DECL_EXPORT
QProtobufMessage *ritual_ZN25QProtobufRepeatedIterator7addNextEv(
    QProtobufRepeatedIterator *self) {
  return self->addNext();
}

//  void QProtobufRepeatedIterator::push()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QProtobufRepeatedIterator4pushEv(
    QProtobufRepeatedIterator *self) {
  self->push();
}

//  Added by hand on 2026-12-06, for QProtobufRepeatedIterator.fromHash:
//  Qt's template 'QProtobufRepeatedIterator
//  QProtobufRepeatedIterator::fromHash<K, V>(QHash<K, V> &hash)', which is
//  a function of its own for each pair of types, since the iterator it
//  makes walks a QHash of that very pair and keeps a QProtobufMapEntry<K,
//  V> of its own. Python hands the address of the QHash and the numbers of
//  the QMetaTypes of its keys and its values; the iterator is made on the
//  heap, for Python to own. There is an instance for each QHash of
//  protobuf's key and value types that cutienator has a cute class of:
//  QHash<int, int>, QHash<int, QString> and QHash<int, QByteArray>, 'int'
//  being protobuf's 'sint32'. Nothing is made, and no address given, for
//  another pair: Python refuses it. A further pair is one more line here.
extern "C" Q_DECL_EXPORT
QProtobufRepeatedIterator *ritual_cute_repeated_iterator_from_hash(
    void *hash,
    int keyType,
    int valueType) {
  if (keyType != QMetaType::Int)
    return nullptr;
  if (valueType == QMetaType::Int)
    return new QProtobufRepeatedIterator(
        QProtobufRepeatedIterator::fromHash(
            *static_cast<QHash<int, int> *>(hash)));
  if (valueType == QMetaType::QString)
    return new QProtobufRepeatedIterator(
        QProtobufRepeatedIterator::fromHash(
            *static_cast<QHash<int, QString> *>(hash)));
  if (valueType == QMetaType::QByteArray)
    return new QProtobufRepeatedIterator(
        QProtobufRepeatedIterator::fromHash(
            *static_cast<QHash<int, QByteArray> *>(hash)));
  return nullptr;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member ImplFn QProtobufRepeatedIterator::m_impl
extern "C" Q_DECL_EXPORT
void *ritual_get_25QProtobufRepeatedIterator6m_impl(
    QProtobufRepeatedIterator *self) {
  return reinterpret_cast<void *>(self->m_impl);
}

//  writes the data member ImplFn QProtobufRepeatedIterator::m_impl
extern "C" Q_DECL_EXPORT
void ritual_set_25QProtobufRepeatedIterator6m_impl(
    QProtobufRepeatedIterator *self,
    void *value) {
  self->m_impl = reinterpret_cast<QProtobufRepeatedIterator::ImplFn>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QProtobufRepeatedIterator, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProtobufRepeatedIterator() {
  return new QMetaType(QMetaType::fromType<QProtobufRepeatedIterator>());
}
