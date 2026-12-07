//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/qnodeid.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DCore/qnodeid.h>

//  Qt3DCore::QNodeId::QNodeId(quint64 i)
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZN8Qt3DCore7QNodeIdC1Ey(quint64 i) {
  return new Qt3DCore::QNodeId(i);
}

//  Qt3DCore::QNodeId::QNodeId()
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZN8Qt3DCore7QNodeIdC1Ev() {
  return new Qt3DCore::QNodeId();
}

//  QNodeId Qt3DCore::QNodeId::createId()
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZN8Qt3DCore7QNodeId8createIdEv() {
  return new Qt3DCore::QNodeId(Qt3DCore::QNodeId::createId());
}

//  bool Qt3DCore::QNodeId::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore7QNodeId6isNullEv(const Qt3DCore::QNodeId *self) {
  return self->isNull();
}

//  bool Qt3DCore::QNodeId::operator==(QNodeId other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore7QNodeIdeqES0_(
    const Qt3DCore::QNodeId *self,
    const Qt3DCore::QNodeId *other) {
  return self->operator==(*other);
}

//  bool Qt3DCore::QNodeId::operator!=(QNodeId other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore7QNodeIdneES0_(
    const Qt3DCore::QNodeId *self,
    const Qt3DCore::QNodeId *other) {
  return self->operator!=(*other);
}

//  bool Qt3DCore::QNodeId::operator<(QNodeId other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore7QNodeIdltES0_(
    const Qt3DCore::QNodeId *self,
    const Qt3DCore::QNodeId *other) {
  return self->operator<(*other);
}

//  bool Qt3DCore::QNodeId::operator>(QNodeId other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore7QNodeIdgtES0_(
    const Qt3DCore::QNodeId *self,
    const Qt3DCore::QNodeId *other) {
  return self->operator>(*other);
}

//  quint64 Qt3DCore::QNodeId::id() const
extern "C" Q_DECL_EXPORT
quint64 ritual_ZNK8Qt3DCore7QNodeId2idEv(const Qt3DCore::QNodeId *self) {
  return self->id();
}

//  bool Qt3DCore::QNodeId::operator bool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore7QNodeIdcvbEv(const Qt3DCore::QNodeId *self) {
  return self->operator bool();
}

//  Qt3DCore::QNodeId::~QNodeId()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore7QNodeIdD1Ev(Qt3DCore::QNodeId *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Qt3DCore::QNodeId::QNodeId(const Qt3DCore::QNodeId &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZN8Qt3DCore7QNodeIdC1ERKS0_(
    const Qt3DCore::QNodeId *other) {
  return new Qt3DCore::QNodeId(*other);
}

//  reads the data member quint64 Qt3DCore::QNodeId::m_id
extern "C" Q_DECL_EXPORT
quint64 ritual_get_8Qt3DCore7QNodeId4m_id(Qt3DCore::QNodeId *self) {
  return self->m_id;
}

//  writes the data member quint64 Qt3DCore::QNodeId::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore7QNodeId4m_id(
    Qt3DCore::QNodeId *self,
    quint64 value) {
  self->m_id = value;
}

//  QList<Qt3DCore::QNodeId>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_list_make_Qt3DCore__QNodeId() {
  return new QList<Qt3DCore::QNodeId>();
}

//  void QList<Qt3DCore::QNodeId>::append(const Qt3DCore::QNodeId &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DCore__QNodeId(
    QList<Qt3DCore::QNodeId> *self,
    const Qt3DCore::QNodeId *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DCore::QNodeId>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DCore__QNodeId(
    const QList<Qt3DCore::QNodeId> *self) {
  return self->size();
}

//  const Qt3DCore::QNodeId &QList<Qt3DCore::QNodeId>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_list_at_Qt3DCore__QNodeId(
    const QList<Qt3DCore::QNodeId> *self,
    long long index) {
  return new Qt3DCore::QNodeId(self->at(index));
}

//  QList<Qt3DCore::QNodeId>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DCore__QNodeId(QList<Qt3DCore::QNodeId> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QNodeId, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QNodeId() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QNodeId>());
}

//  the QMetaType of QList<Qt3DCore::QNodeId>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DCore__QNodeId() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DCore::QNodeId>>());
}

//  the QMetaSequence of QList<Qt3DCore::QNodeId>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DCore__QNodeId() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DCore::QNodeId>>());
}
