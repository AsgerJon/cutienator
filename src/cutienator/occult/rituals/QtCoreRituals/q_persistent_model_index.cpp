//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qabstractitemmodel.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtCore/qglobal.h>
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qvariant.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>

//  QPersistentModelIndex::QPersistentModelIndex()
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_ZN21QPersistentModelIndexC1Ev() {
  return new QPersistentModelIndex();
}

//  QPersistentModelIndex::QPersistentModelIndex(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_ZN21QPersistentModelIndexC1ERK11QModelIndex(
    const QModelIndex *index) {
  return new QPersistentModelIndex(*index);
}

//  QPersistentModelIndex::QPersistentModelIndex(const QPersistentModelIndex
//      &other)
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_ZN21QPersistentModelIndexC1ERKS_(
    const QPersistentModelIndex *other) {
  return new QPersistentModelIndex(*other);
}

//  QPersistentModelIndex::~QPersistentModelIndex()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPersistentModelIndexD1Ev(QPersistentModelIndex *self) {
  delete self;
}

//  QPersistentModelIndex &QPersistentModelIndex::operator=(const
//      QPersistentModelIndex &other)
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_ZN21QPersistentModelIndexaSERKS_(
    QPersistentModelIndex *self,
    const QPersistentModelIndex *other) {
  return &(self->operator=(*other));
}

//  QPersistentModelIndex::QPersistentModelIndex(QPersistentModelIndex
//      &&other)
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_ZN21QPersistentModelIndexC1EOS_(
    QPersistentModelIndex *other) {
  return new QPersistentModelIndex(std::move(*other));
}

//  QPersistentModelIndex
//      &QPersistentModelIndex::operator=(QPersistentModelIndex &&other)
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_ZN21QPersistentModelIndexaSEOS_(
    QPersistentModelIndex *self,
    QPersistentModelIndex *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QPersistentModelIndex::swap(QPersistentModelIndex &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QPersistentModelIndex4swapERS_(
    QPersistentModelIndex *self,
    QPersistentModelIndex *other) {
  self->swap(*other);
}

//  QPersistentModelIndex &QPersistentModelIndex::operator=(const QModelIndex
//      &other)
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_ZN21QPersistentModelIndexaSERK11QModelIndex(
    QPersistentModelIndex *self,
    const QModelIndex *other) {
  return &(self->operator=(*other));
}

//  QModelIndex QPersistentModelIndex::operator QModelIndex() const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK21QPersistentModelIndexcv11QModelIndexEv(
    const QPersistentModelIndex *self) {
  return new QModelIndex(self->operator QModelIndex());
}

//  int QPersistentModelIndex::row() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QPersistentModelIndex3rowEv(
    const QPersistentModelIndex *self) {
  return self->row();
}

//  int QPersistentModelIndex::column() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QPersistentModelIndex6columnEv(
    const QPersistentModelIndex *self) {
  return self->column();
}

//  void *QPersistentModelIndex::internalPointer() const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK21QPersistentModelIndex15internalPointerEv(
    const QPersistentModelIndex *self) {
  return self->internalPointer();
}

//  const void *QPersistentModelIndex::constInternalPointer() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK21QPersistentModelIndex20constInternalPointerEv(
    const QPersistentModelIndex *self) {
  return self->constInternalPointer();
}

//  quintptr QPersistentModelIndex::internalId() const
extern "C" Q_DECL_EXPORT
quintptr ritual_ZNK21QPersistentModelIndex10internalIdEv(
    const QPersistentModelIndex *self) {
  return self->internalId();
}

//  QModelIndex QPersistentModelIndex::parent() const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK21QPersistentModelIndex6parentEv(
    const QPersistentModelIndex *self) {
  return new QModelIndex(self->parent());
}

//  QModelIndex QPersistentModelIndex::sibling(int row, int column) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK21QPersistentModelIndex7siblingEii(
    const QPersistentModelIndex *self,
    int row,
    int column) {
  return new QModelIndex(self->sibling(row, column));
}

//  QVariant QPersistentModelIndex::data(int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK21QPersistentModelIndex4dataEi(
    const QPersistentModelIndex *self,
    int role) {
  return new QVariant(self->data(role));
}

//  void QPersistentModelIndex::multiData(QModelRoleDataSpan roleDataSpan)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK21QPersistentModelIndex9multiDataE18QModelRoleDataSpan(
    const QPersistentModelIndex *self,
    const QModelRoleDataSpan *roleDataSpan) {
  self->multiData(*roleDataSpan);
}

//  Qt::ItemFlags QPersistentModelIndex::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QPersistentModelIndex5flagsEv(
    const QPersistentModelIndex *self) {
  return static_cast<int>(self->flags().toInt());
}

//  const QAbstractItemModel *QPersistentModelIndex::model() const
extern "C" Q_DECL_EXPORT
const QAbstractItemModel *ritual_ZNK21QPersistentModelIndex5modelEv(
    const QPersistentModelIndex *self) {
  return self->model();
}

//  bool QPersistentModelIndex::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QPersistentModelIndex7isValidEv(
    const QPersistentModelIndex *self) {
  return self->isValid();
}

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator==(const QPersistentModelIndex &lhs, const
//      QPersistentModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK21QPersistentModelIndexS1_(
    const QPersistentModelIndex *lhs,
    const QPersistentModelIndex *rhs) {
  return operator==(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator!=(const QPersistentModelIndex &lhs, const
//      QPersistentModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK21QPersistentModelIndexS1_(
    const QPersistentModelIndex *lhs,
    const QPersistentModelIndex *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator<(const QPersistentModelIndex &lhs, const
//      QPersistentModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK21QPersistentModelIndexS1_(
    const QPersistentModelIndex *lhs,
    const QPersistentModelIndex *rhs) {
  return operator<(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator>(const QPersistentModelIndex &lhs, const
//      QPersistentModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK21QPersistentModelIndexS1_(
    const QPersistentModelIndex *lhs,
    const QPersistentModelIndex *rhs) {
  return operator>(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator<=(const QPersistentModelIndex &lhs, const
//      QPersistentModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK21QPersistentModelIndexS1_(
    const QPersistentModelIndex *lhs,
    const QPersistentModelIndex *rhs) {
  return operator<=(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator>=(const QPersistentModelIndex &lhs, const
//      QPersistentModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK21QPersistentModelIndexS1_(
    const QPersistentModelIndex *lhs,
    const QPersistentModelIndex *rhs) {
  return operator>=(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator==(const QPersistentModelIndex &lhs, const QModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK21QPersistentModelIndexRK11QModelIndex(
    const QPersistentModelIndex *lhs,
    const QModelIndex *rhs) {
  return operator==(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator!=(const QPersistentModelIndex &lhs, const QModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK21QPersistentModelIndexRK11QModelIndex(
    const QPersistentModelIndex *lhs,
    const QModelIndex *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator<(const QPersistentModelIndex &lhs, const QModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK21QPersistentModelIndexRK11QModelIndex(
    const QPersistentModelIndex *lhs,
    const QModelIndex *rhs) {
  return operator<(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator>(const QPersistentModelIndex &lhs, const QModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK21QPersistentModelIndexRK11QModelIndex(
    const QPersistentModelIndex *lhs,
    const QModelIndex *rhs) {
  return operator>(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator<=(const QPersistentModelIndex &lhs, const QModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK21QPersistentModelIndexRK11QModelIndex(
    const QPersistentModelIndex *lhs,
    const QModelIndex *rhs) {
  return operator<=(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator>=(const QPersistentModelIndex &lhs, const QModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK21QPersistentModelIndexRK11QModelIndex(
    const QPersistentModelIndex *lhs,
    const QModelIndex *rhs) {
  return operator>=(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator==(const QModelIndex &lhs, const QPersistentModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK11QModelIndexRK21QPersistentModelIndex(
    const QModelIndex *lhs,
    const QPersistentModelIndex *rhs) {
  return operator==(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator!=(const QModelIndex &lhs, const QPersistentModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK11QModelIndexRK21QPersistentModelIndex(
    const QModelIndex *lhs,
    const QPersistentModelIndex *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator<(const QModelIndex &lhs, const QPersistentModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK11QModelIndexRK21QPersistentModelIndex(
    const QModelIndex *lhs,
    const QPersistentModelIndex *rhs) {
  return operator<(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator>(const QModelIndex &lhs, const QPersistentModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK11QModelIndexRK21QPersistentModelIndex(
    const QModelIndex *lhs,
    const QPersistentModelIndex *rhs) {
  return operator>(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator<=(const QModelIndex &lhs, const QPersistentModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK11QModelIndexRK21QPersistentModelIndex(
    const QModelIndex *lhs,
    const QPersistentModelIndex *rhs) {
  return operator<=(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator>=(const QModelIndex &lhs, const QPersistentModelIndex &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK11QModelIndexRK21QPersistentModelIndex(
    const QModelIndex *lhs,
    const QPersistentModelIndex *rhs) {
  return operator>=(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug a0, const QPersistentModelIndex &a1)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK21QPersistentModelIndex(
    const QDebug *a0,
    const QPersistentModelIndex *a1) {
  return new QDebug(operator<<(*a0, *a1));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  QList<QPersistentModelIndex>::QList()
extern "C" Q_DECL_EXPORT
QList<QPersistentModelIndex> *ritual_list_make_QPersistentModelIndex() {
  return new QList<QPersistentModelIndex>();
}

//  void QList<QPersistentModelIndex>::append(const QPersistentModelIndex
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPersistentModelIndex(
    QList<QPersistentModelIndex> *self,
    const QPersistentModelIndex *element) {
  self->append(*element);
}

//  qsizetype QList<QPersistentModelIndex>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPersistentModelIndex(
    const QList<QPersistentModelIndex> *self) {
  return self->size();
}

//  const QPersistentModelIndex &QList<QPersistentModelIndex>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_list_at_QPersistentModelIndex(
    const QList<QPersistentModelIndex> *self,
    long long index) {
  return new QPersistentModelIndex(self->at(index));
}

//  QList<QPersistentModelIndex>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPersistentModelIndex(
    QList<QPersistentModelIndex> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  reads the data member QPersistentModelIndexData *
//      QPersistentModelIndex::d
extern "C" Q_DECL_EXPORT
QPersistentModelIndexData *ritual_get_21QPersistentModelIndex1d(
    QPersistentModelIndex *self) {
  return self->d;
}

//  writes the data member QPersistentModelIndexData *
//      QPersistentModelIndex::d
extern "C" Q_DECL_EXPORT
void ritual_set_21QPersistentModelIndex1d(
    QPersistentModelIndex *self,
    QPersistentModelIndexData *value) {
  self->d = value;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  QSet<QPersistentModelIndex>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QPersistentModelIndex> *ritual_qset_make_QPersistentModelIndex() {
  return new QSet<QPersistentModelIndex>();
}

//  void QSet<QPersistentModelIndex>::insert(const QPersistentModelIndex
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QPersistentModelIndex(
    QSet<QPersistentModelIndex> *self,
    const QPersistentModelIndex *element) {
  self->insert(*element);
}

//  qsizetype QSet<QPersistentModelIndex>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QPersistentModelIndex(
    const QSet<QPersistentModelIndex> *self) {
  return self->size();
}

//  const QPersistentModelIndex
//      &QSet<QPersistentModelIndex>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_qset_at_QPersistentModelIndex(
    const QSet<QPersistentModelIndex> *self,
    long long index) {
  return new QPersistentModelIndex(*std::next(self->cbegin(), index));
}

//  QSet<QPersistentModelIndex>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QPersistentModelIndex(
    QSet<QPersistentModelIndex> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  the QMetaType of QPersistentModelIndex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPersistentModelIndex() {
  return new QMetaType(QMetaType::fromType<QPersistentModelIndex>());
}

//  the QMetaType of QList<QPersistentModelIndex>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPersistentModelIndex() {
  return new QMetaType(QMetaType::fromType<QList<QPersistentModelIndex>>());
}

//  the QMetaSequence of QList<QPersistentModelIndex>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPersistentModelIndex() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPersistentModelIndex>>());
}

//  the QMetaType of QSet<QPersistentModelIndex>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QPersistentModelIndex() {
  return new QMetaType(QMetaType::fromType<QSet<QPersistentModelIndex>>());
}

//  the QMetaSequence of QSet<QPersistentModelIndex>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QPersistentModelIndex() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QPersistentModelIndex>>());
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)
