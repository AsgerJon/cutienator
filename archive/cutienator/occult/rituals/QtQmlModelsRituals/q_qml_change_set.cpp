//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlchangeset_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlchangeset_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlChangeSet::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet22qt_qmlMarker_anonymousEv(
    QQmlChangeSet *self) {
  self->qt_qmlMarker_anonymous();
}

//  QQmlChangeSet::QQmlChangeSet()
extern "C" Q_DECL_EXPORT
QQmlChangeSet *ritual_ZN13QQmlChangeSetC1Ev() {
  return new QQmlChangeSet();
}

//  QQmlChangeSet::QQmlChangeSet(const QQmlChangeSet &changeSet)
extern "C" Q_DECL_EXPORT
QQmlChangeSet *ritual_ZN13QQmlChangeSetC1ERKS_(
    const QQmlChangeSet *changeSet) {
  return new QQmlChangeSet(*changeSet);
}

//  QQmlChangeSet::~QQmlChangeSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSetD1Ev(QQmlChangeSet *self) {
  delete self;
}

//  QQmlChangeSet &QQmlChangeSet::operator=(const QQmlChangeSet &changeSet)
extern "C" Q_DECL_EXPORT
QQmlChangeSet *ritual_ZN13QQmlChangeSetaSERKS_(
    QQmlChangeSet *self,
    const QQmlChangeSet *changeSet) {
  return &(self->operator=(*changeSet));
}

//  const QList<Change> &QQmlChangeSet::removes() const
extern "C" Q_DECL_EXPORT
const QList<QQmlChangeSet::Change> *ritual_ZNK13QQmlChangeSet7removesEv(
    const QQmlChangeSet *self) {
  return &(self->removes());
}

//  const QList<Change> &QQmlChangeSet::inserts() const
extern "C" Q_DECL_EXPORT
const QList<QQmlChangeSet::Change> *ritual_ZNK13QQmlChangeSet7insertsEv(
    const QQmlChangeSet *self) {
  return &(self->inserts());
}

//  const QList<Change> &QQmlChangeSet::changes() const
extern "C" Q_DECL_EXPORT
const QList<QQmlChangeSet::Change> *ritual_ZNK13QQmlChangeSet7changesEv(
    const QQmlChangeSet *self) {
  return &(self->changes());
}

//  void QQmlChangeSet::insert(int index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet6insertEii(
    QQmlChangeSet *self,
    int index,
    int count) {
  self->insert(index, count);
}

//  void QQmlChangeSet::remove(int index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet6removeEii(
    QQmlChangeSet *self,
    int index,
    int count) {
  self->remove(index, count);
}

//  void QQmlChangeSet::move(int from, int to, int count, int moveId)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet4moveEiiii(
    QQmlChangeSet *self,
    int from,
    int to,
    int count,
    int moveId) {
  self->move(from, to, count, moveId);
}

//  void QQmlChangeSet::change(int index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet6changeEii(
    QQmlChangeSet *self,
    int index,
    int count) {
  self->change(index, count);
}

//  void QQmlChangeSet::insert(const QList<Change> &inserts)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet6insertERK5QListINS_6ChangeEE(
    QQmlChangeSet *self,
    const QList<QQmlChangeSet::Change> *inserts) {
  self->insert(*inserts);
}

//  void QQmlChangeSet::remove(const QList<Change> &removes, QList<Change>
//      *inserts)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet6removeERK5QListINS_6ChangeEEPS2_(
    QQmlChangeSet *self,
    const QList<QQmlChangeSet::Change> *removes,
    QList<QQmlChangeSet::Change> *inserts) {
  self->remove(*removes, inserts);
}

//  void QQmlChangeSet::move(const QList<Change> &removes, const
//      QList<Change> &inserts)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet4moveERK5QListINS_6ChangeEES4_(
    QQmlChangeSet *self,
    const QList<QQmlChangeSet::Change> *removes,
    const QList<QQmlChangeSet::Change> *inserts) {
  self->move(*removes, *inserts);
}

//  void QQmlChangeSet::change(const QList<Change> &changes)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet6changeERK5QListINS_6ChangeEE(
    QQmlChangeSet *self,
    const QList<QQmlChangeSet::Change> *changes) {
  self->change(*changes);
}

//  void QQmlChangeSet::apply(const QQmlChangeSet &changeSet)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet5applyERKS_(
    QQmlChangeSet *self,
    const QQmlChangeSet *changeSet) {
  self->apply(*changeSet);
}

//  bool QQmlChangeSet::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlChangeSet7isEmptyEv(const QQmlChangeSet *self) {
  return self->isEmpty();
}

//  void QQmlChangeSet::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet5clearEv(QQmlChangeSet *self) {
  self->clear();
}

//  int QQmlChangeSet::difference() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QQmlChangeSet10differenceEv(const QQmlChangeSet *self) {
  return self->difference();
}

//  void QQmlChangeSet::remove(QList<Change> *removes, QList<Change>
//      *inserts)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet6removeEP5QListINS_6ChangeEES3_(
    QQmlChangeSet *self,
    QList<QQmlChangeSet::Change> *removes,
    QList<QQmlChangeSet::Change> *inserts) {
  self->remove(removes, inserts);
}

//  void QQmlChangeSet::change(QList<Change> *changes)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlChangeSet6changeEP5QListINS_6ChangeEE(
    QQmlChangeSet *self,
    QList<QQmlChangeSet::Change> *changes) {
  self->change(changes);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QList<Change> QQmlChangeSet::m_removes
extern "C" Q_DECL_EXPORT
QList<QQmlChangeSet::Change> *ritual_get_13QQmlChangeSet9m_removes(
    QQmlChangeSet *self) {
  return &self->m_removes;
}

//  writes the data member QList<Change> QQmlChangeSet::m_removes
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlChangeSet9m_removes(
    QQmlChangeSet *self,
    const QList<QQmlChangeSet::Change> *value) {
  self->m_removes = *value;
}

//  reads the data member QList<Change> QQmlChangeSet::m_inserts
extern "C" Q_DECL_EXPORT
QList<QQmlChangeSet::Change> *ritual_get_13QQmlChangeSet9m_inserts(
    QQmlChangeSet *self) {
  return &self->m_inserts;
}

//  writes the data member QList<Change> QQmlChangeSet::m_inserts
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlChangeSet9m_inserts(
    QQmlChangeSet *self,
    const QList<QQmlChangeSet::Change> *value) {
  self->m_inserts = *value;
}

//  reads the data member QList<Change> QQmlChangeSet::m_changes
extern "C" Q_DECL_EXPORT
QList<QQmlChangeSet::Change> *ritual_get_13QQmlChangeSet9m_changes(
    QQmlChangeSet *self) {
  return &self->m_changes;
}

//  writes the data member QList<Change> QQmlChangeSet::m_changes
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlChangeSet9m_changes(
    QQmlChangeSet *self,
    const QList<QQmlChangeSet::Change> *value) {
  self->m_changes = *value;
}

//  reads the data member int QQmlChangeSet::m_difference
extern "C" Q_DECL_EXPORT
int ritual_get_13QQmlChangeSet12m_difference(QQmlChangeSet *self) {
  return self->m_difference;
}

//  writes the data member int QQmlChangeSet::m_difference
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlChangeSet12m_difference(
    QQmlChangeSet *self,
    int value) {
  self->m_difference = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlChangeSet, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlChangeSet() {
  return new QMetaType(QMetaType::fromType<QQmlChangeSet>());
}

//  the meta-object moc wrote for QQmlChangeSet, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlChangeSet() {
  return &QQmlChangeSet::staticMetaObject;
}
