//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qstringhash_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qstringhash_p.h>
#include <QtQml/private/qhashedstring_p.h>
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QStringHashNode::QStringHashNode()
extern "C" Q_DECL_EXPORT
QStringHashNode *ritual_ZN15QStringHashNodeC1Ev() {
  return new QStringHashNode();
}

//  QStringHashNode::QStringHashNode(const QHashedString &key)
extern "C" Q_DECL_EXPORT
QStringHashNode *ritual_ZN15QStringHashNodeC1ERK13QHashedString(
    const QHashedString *key) {
  return new QStringHashNode(*key);
}

//  QStringHashNode::QStringHashNode(const QHashedCStringRef &key)
extern "C" Q_DECL_EXPORT
QStringHashNode *ritual_ZN15QStringHashNodeC1ERK17QHashedCStringRef(
    const QHashedCStringRef *key) {
  return new QStringHashNode(*key);
}

//  QStringHashNode::QStringHashNode(const QStringHashNode &o)
extern "C" Q_DECL_EXPORT
QStringHashNode *ritual_ZN15QStringHashNodeC1ERKS_(
    const QStringHashNode *o) {
  return new QStringHashNode(*o);
}

//  QStringHashNode::~QStringHashNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStringHashNodeD1Ev(QStringHashNode *self) {
  delete self;
}

//  QHashedString QStringHashNode::key() const
extern "C" Q_DECL_EXPORT
QHashedString *ritual_ZNK15QStringHashNode3keyEv(
    const QStringHashNode *self) {
  return new QHashedString(self->key());
}

//  bool QStringHashNode::isQString() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QStringHashNode9isQStringEv(const QStringHashNode *self) {
  return self->isQString();
}

//  void QStringHashNode::setQString(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStringHashNode10setQStringEb(
    QStringHashNode *self,
    bool v) {
  self->setQString(v);
}

//  qsizetype QStringHashNode::size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK15QStringHashNode4sizeEv(const QStringHashNode *self) {
  return self->size();
}

//  const char *QStringHashNode::cStrData() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK15QStringHashNode8cStrDataEv(
    const QStringHashNode *self) {
  return self->cStrData();
}

//  const char16_t *QStringHashNode::utf16Data() const
extern "C" Q_DECL_EXPORT
const char16_t *ritual_ZNK15QStringHashNode9utf16DataEv(
    const QStringHashNode *self) {
  return self->utf16Data();
}

//  bool QStringHashNode::equals(const QV4::Value &string) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QStringHashNode6equalsERKN3QV45ValueE(
    const QStringHashNode *self,
    const QV4::Value *string) {
  return self->equals(*string);
}

//  bool QStringHashNode::equals(const QV4::String *string) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QStringHashNode6equalsEPKN3QV46StringE(
    const QStringHashNode *self,
    const QV4::String *string) {
  return self->equals(string);
}

//  bool QStringHashNode::equals(const QHashedStringRef &string) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QStringHashNode6equalsERK16QHashedStringRef(
    const QStringHashNode *self,
    const QHashedStringRef *string) {
  return self->equals(*string);
}

//  bool QStringHashNode::equals(const QHashedCStringRef &string) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QStringHashNode6equalsERK17QHashedCStringRef(
    const QStringHashNode *self,
    const QHashedCStringRef *string) {
  return self->equals(*string);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qint32 QStringHashNode::length
extern "C" Q_DECL_EXPORT
qint32 ritual_get_15QStringHashNode6length(QStringHashNode *self) {
  return self->length;
}

//  writes the data member qint32 QStringHashNode::length
extern "C" Q_DECL_EXPORT
void ritual_set_15QStringHashNode6length(
    QStringHashNode *self,
    qint32 value) {
  self->length = value;
}

//  reads the data member quint32 QStringHashNode::hash
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QStringHashNode4hash(QStringHashNode *self) {
  return self->hash;
}

//  writes the data member quint32 QStringHashNode::hash
extern "C" Q_DECL_EXPORT
void ritual_set_15QStringHashNode4hash(
    QStringHashNode *self,
    quint32 value) {
  self->hash = value;
}

//  reads the data member quint32 QStringHashNode::symbolId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_15QStringHashNode8symbolId(QStringHashNode *self) {
  return self->symbolId;
}

//  writes the data member quint32 QStringHashNode::symbolId
extern "C" Q_DECL_EXPORT
void ritual_set_15QStringHashNode8symbolId(
    QStringHashNode *self,
    quint32 value) {
  self->symbolId = value;
}

//  reads the data member QTypedArrayData<char16_t> *
//      QStringHashNode::arrayData
extern "C" Q_DECL_EXPORT
QTypedArrayData<char16_t> *ritual_get_15QStringHashNode9arrayData(
    QStringHashNode *self) {
  return self->arrayData;
}

//  writes the data member QTypedArrayData<char16_t> *
//      QStringHashNode::arrayData
extern "C" Q_DECL_EXPORT
void ritual_set_15QStringHashNode9arrayData(
    QStringHashNode *self,
    QTypedArrayData<char16_t> *value) {
  self->arrayData = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStringHashNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStringHashNode() {
  return new QMetaType(QMetaType::fromType<QStringHashNode>());
}
