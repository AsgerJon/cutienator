//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlchangeset_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlchangeset_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlChangeSet::Change::Change()
extern "C" Q_DECL_EXPORT
QQmlChangeSet::Change *ritual_ZN13QQmlChangeSet6ChangeC1Ev() {
  return new QQmlChangeSet::Change();
}

//  QQmlChangeSet::Change::Change(int index, int count, int moveId, int
//      offset)
extern "C" Q_DECL_EXPORT
QQmlChangeSet::Change *ritual_ZN13QQmlChangeSet6ChangeC1Eiiii(
    int index,
    int count,
    int moveId,
    int offset) {
  return new QQmlChangeSet::Change(index, count, moveId, offset);
}

//  bool QQmlChangeSet::Change::isMove() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlChangeSet6Change6isMoveEv(
    const QQmlChangeSet::Change *self) {
  return self->isMove();
}

//  MoveKey QQmlChangeSet::Change::moveKey(int index) const
extern "C" Q_DECL_EXPORT
QQmlChangeSet::MoveKey *ritual_ZNK13QQmlChangeSet6Change7moveKeyEi(
    const QQmlChangeSet::Change *self,
    int index) {
  return new QQmlChangeSet::MoveKey(self->moveKey(index));
}

//  int QQmlChangeSet::Change::start() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QQmlChangeSet6Change5startEv(
    const QQmlChangeSet::Change *self) {
  return self->start();
}

//  int QQmlChangeSet::Change::end() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QQmlChangeSet6Change3endEv(
    const QQmlChangeSet::Change *self) {
  return self->end();
}

//  QQmlChangeSet::Change::~Change()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet6ChangeD1Ev(QQmlChangeSet::Change *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlChangeSet::Change::Change(const QQmlChangeSet::Change &other)
extern "C" Q_DECL_EXPORT
QQmlChangeSet::Change *ritual_ZN13QQmlChangeSet6ChangeC1ERKS0_(
    const QQmlChangeSet::Change *other) {
  return new QQmlChangeSet::Change(*other);
}

//  QList<QQmlChangeSet::Change>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlChangeSet::Change> *ritual_list_make_QQmlChangeSet__Change() {
  return new QList<QQmlChangeSet::Change>();
}

//  void QList<QQmlChangeSet::Change>::append(const QQmlChangeSet::Change
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlChangeSet__Change(
    QList<QQmlChangeSet::Change> *self,
    const QQmlChangeSet::Change *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlChangeSet::Change>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlChangeSet__Change(
    const QList<QQmlChangeSet::Change> *self) {
  return self->size();
}

//  const QQmlChangeSet::Change &QList<QQmlChangeSet::Change>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQmlChangeSet::Change *ritual_list_at_QQmlChangeSet__Change(
    const QList<QQmlChangeSet::Change> *self,
    long long index) {
  return new QQmlChangeSet::Change(self->at(index));
}

//  QList<QQmlChangeSet::Change>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlChangeSet__Change(
    QList<QQmlChangeSet::Change> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlChangeSet::Change, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlChangeSet_Change() {
  return new QMetaType(QMetaType::fromType<QQmlChangeSet::Change>());
}

//  the QMetaType of QList<QQmlChangeSet::Change>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlChangeSet__Change() {
  return new QMetaType(QMetaType::fromType<QList<QQmlChangeSet::Change>>());
}

//  the QMetaSequence of QList<QQmlChangeSet::Change>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlChangeSet__Change() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlChangeSet::Change>>());
}
