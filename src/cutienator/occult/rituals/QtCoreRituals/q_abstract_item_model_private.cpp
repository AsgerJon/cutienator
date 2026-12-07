//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractitemmodel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qabstractitemmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QAbstractItemModelPrivate that Python can take functions over in. Every QAbstractItemModelPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
typedef void (*CuteQAbstractItemModelPrivateCall0)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQAbstractItemModelPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQAbstractItemModelPrivate : public QAbstractItemModelPrivate {
public:
  using QAbstractItemModelPrivate::QAbstractItemModelPrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK25QAbstractItemModelPrivate24executePendingOperationsEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModelPrivate::executePendingOperations() const
  void executePendingOperations() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractItemModelPrivateCall0 call = reinterpret_cast<CuteQAbstractItemModelPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QAbstractItemModelPrivate::executePendingOperations();
  }
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstractItemModelPrivateCall1 call = reinterpret_cast<CuteQAbstractItemModelPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAbstractItemModel *QAbstractItemModelPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZN25QAbstractItemModelPrivate6q_funcEv(
    QAbstractItemModelPrivate *self) {
  return self->q_func();
}

//  const QAbstractItemModel *QAbstractItemModelPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAbstractItemModel *ritual_ZNK25QAbstractItemModelPrivate6q_funcEv(
    const QAbstractItemModelPrivate *self) {
  return self->q_func();
}

//  QAbstractItemModelPrivate::QAbstractItemModelPrivate()
extern "C" Q_DECL_EXPORT
QAbstractItemModelPrivate *ritual_ZN25QAbstractItemModelPrivateC1Ev() {
  return new CuteQAbstractItemModelPrivate();
}

//  QAbstractItemModelPrivate::~QAbstractItemModelPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivateD1Ev(
    QAbstractItemModelPrivate *self) {
  delete self;
}

//  const QAbstractItemModelPrivate *QAbstractItemModelPrivate::get(const
//      QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
const QAbstractItemModelPrivate *ritual_ZN25QAbstractItemModelPrivate3getEPK18QAbstractItemModel(
    const QAbstractItemModel *model) {
  return QAbstractItemModelPrivate::get(model);
}

//  void QAbstractItemModelPrivate::removePersistentIndexData(QPersistentMode
//      lIndexData *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate25removePersistentIndexDataEP25QPersistentModelIndexData(
    QAbstractItemModelPrivate *self,
    QPersistentModelIndexData *data) {
  self->removePersistentIndexData(data);
}

//  void QAbstractItemModelPrivate::movePersistentIndexes(const
//      QList<QPersistentModelIndexData *> &indexes, int change, const
//      QModelIndex &parent, Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate21movePersistentIndexesERK5QListIP25QPersistentModelIndexDataEiRK11QModelIndexN2Qt11OrientationE(
    QAbstractItemModelPrivate *self,
    const QList<QPersistentModelIndexData *> *indexes,
    int change,
    const QModelIndex *parent,
    Qt::Orientation orientation) {
  self->movePersistentIndexes(*indexes, change, *parent, orientation);
}

//  void QAbstractItemModelPrivate::rowsAboutToBeInserted(const QModelIndex
//      &parent, int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate21rowsAboutToBeInsertedERK11QModelIndexii(
    QAbstractItemModelPrivate *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->rowsAboutToBeInserted(*parent, first, last);
}

//  void QAbstractItemModelPrivate::rowsInserted(const QModelIndex &parent,
//      int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate12rowsInsertedERK11QModelIndexii(
    QAbstractItemModelPrivate *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->rowsInserted(*parent, first, last);
}

//  void QAbstractItemModelPrivate::rowsAboutToBeRemoved(const QModelIndex
//      &parent, int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate20rowsAboutToBeRemovedERK11QModelIndexii(
    QAbstractItemModelPrivate *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->rowsAboutToBeRemoved(*parent, first, last);
}

//  void QAbstractItemModelPrivate::rowsRemoved(const QModelIndex &parent,
//      int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate11rowsRemovedERK11QModelIndexii(
    QAbstractItemModelPrivate *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->rowsRemoved(*parent, first, last);
}

//  void QAbstractItemModelPrivate::columnsAboutToBeInserted(const
//      QModelIndex &parent, int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate24columnsAboutToBeInsertedERK11QModelIndexii(
    QAbstractItemModelPrivate *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->columnsAboutToBeInserted(*parent, first, last);
}

//  void QAbstractItemModelPrivate::columnsInserted(const QModelIndex
//      &parent, int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate15columnsInsertedERK11QModelIndexii(
    QAbstractItemModelPrivate *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->columnsInserted(*parent, first, last);
}

//  void QAbstractItemModelPrivate::columnsAboutToBeRemoved(const QModelIndex
//      &parent, int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate23columnsAboutToBeRemovedERK11QModelIndexii(
    QAbstractItemModelPrivate *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->columnsAboutToBeRemoved(*parent, first, last);
}

//  void QAbstractItemModelPrivate::columnsRemoved(const QModelIndex &parent,
//      int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate14columnsRemovedERK11QModelIndexii(
    QAbstractItemModelPrivate *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->columnsRemoved(*parent, first, last);
}

//  QAbstractItemModel *QAbstractItemModelPrivate::staticEmptyModel()
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZN25QAbstractItemModelPrivate16staticEmptyModelEv() {
  return QAbstractItemModelPrivate::staticEmptyModel();
}

//  bool QAbstractItemModelPrivate::variantLessThan(const QVariant &v1, const
//      QVariant &v2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QAbstractItemModelPrivate15variantLessThanERK8QVariantS2_(
    const QVariant *v1,
    const QVariant *v2) {
  return QAbstractItemModelPrivate::variantLessThan(*v1, *v2);
}

//  void QAbstractItemModelPrivate::itemsAboutToBeMoved(const QModelIndex
//      &srcParent, int srcFirst, int srcLast, const QModelIndex
//      &destinationParent, int destinationChild, Qt::Orientation a5)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate19itemsAboutToBeMovedERK11QModelIndexiiS2_iN2Qt11OrientationE(
    QAbstractItemModelPrivate *self,
    const QModelIndex *srcParent,
    int srcFirst,
    int srcLast,
    const QModelIndex *destinationParent,
    int destinationChild,
    Qt::Orientation a5) {
  self->itemsAboutToBeMoved(
      *srcParent,
      srcFirst,
      srcLast,
      *destinationParent,
      destinationChild,
      a5);
}

//  void QAbstractItemModelPrivate::itemsMoved(const QModelIndex &srcParent,
//      int srcFirst, int srcLast, const QModelIndex &destinationParent, int
//      destinationChild, Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate10itemsMovedERK11QModelIndexiiS2_iN2Qt11OrientationE(
    QAbstractItemModelPrivate *self,
    const QModelIndex *srcParent,
    int srcFirst,
    int srcLast,
    const QModelIndex *destinationParent,
    int destinationChild,
    Qt::Orientation orientation) {
  self->itemsMoved(
      *srcParent,
      srcFirst,
      srcLast,
      *destinationParent,
      destinationChild,
      orientation);
}

//  bool QAbstractItemModelPrivate::allowMove(const QModelIndex &srcParent,
//      int srcFirst, int srcLast, const QModelIndex &destinationParent, int
//      destinationChild, Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QAbstractItemModelPrivate9allowMoveERK11QModelIndexiiS2_iN2Qt11OrientationE(
    QAbstractItemModelPrivate *self,
    const QModelIndex *srcParent,
    int srcFirst,
    int srcLast,
    const QModelIndex *destinationParent,
    int destinationChild,
    Qt::Orientation orientation) {
  return self->allowMove(
      *srcParent,
      srcFirst,
      srcLast,
      *destinationParent,
      destinationChild,
      orientation);
}

//  bool QAbstractItemModelPrivate::dropOnItem(const QModelIndex &index,
//      QDataStream &stream)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QAbstractItemModelPrivate10dropOnItemERK11QModelIndexR11QDataStream(
    QAbstractItemModelPrivate *self,
    const QModelIndex *index,
    QDataStream *stream) {
  return self->dropOnItem(*index, *stream);
}

//  void QAbstractItemModelPrivate::executePendingOperations() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QAbstractItemModelPrivate24executePendingOperationsEv(
    const QAbstractItemModelPrivate *self) {
  self->executePendingOperations();
}

//  QModelIndex QAbstractItemModelPrivate::createIndex(int row, int column,
//      void *data) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK25QAbstractItemModelPrivate11createIndexEiiPv(
    const QAbstractItemModelPrivate *self,
    int row,
    int column,
    void *data) {
  return new QModelIndex(self->createIndex(row, column, data));
}

//  QModelIndex QAbstractItemModelPrivate::createIndex(int row, int column,
//      int id) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK25QAbstractItemModelPrivate11createIndexEiii(
    const QAbstractItemModelPrivate *self,
    int row,
    int column,
    int id) {
  return new QModelIndex(self->createIndex(row, column, id));
}

//  bool QAbstractItemModelPrivate::indexValid(const QModelIndex &index)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QAbstractItemModelPrivate10indexValidERK11QModelIndex(
    const QAbstractItemModelPrivate *self,
    const QModelIndex *index) {
  return self->indexValid(*index);
}

//  void QAbstractItemModelPrivate::invalidatePersistentIndexes()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate27invalidatePersistentIndexesEv(
    QAbstractItemModelPrivate *self) {
  self->invalidatePersistentIndexes();
}

//  void QAbstractItemModelPrivate::invalidatePersistentIndex(const
//      QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate25invalidatePersistentIndexERK11QModelIndex(
    QAbstractItemModelPrivate *self,
    const QModelIndex *index) {
  self->invalidatePersistentIndex(*index);
}

//  const QHash<int, QByteArray>
//      &QAbstractItemModelPrivate::defaultRoleNames()
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZN25QAbstractItemModelPrivate16defaultRoleNamesEv() {
  return new QHash<int, QByteArray>(
      QAbstractItemModelPrivate::defaultRoleNames());
}

//  a Python function taken by a CuteQAbstractItemModelPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractItemModelPrivate(
    QAbstractItemModelPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractItemModelPrivate *>(self)->take(key, call);
}

//  void QAbstractItemModelPrivate::executePendingOperations() const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK25QAbstractItemModelPrivate24executePendingOperationsEv(
    const QAbstractItemModelPrivate *self) {
  self->QAbstractItemModelPrivate::executePendingOperations();
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  reads the data member bool QAbstractItemModelPrivate::resetting
extern "C" Q_DECL_EXPORT
bool ritual_get_25QAbstractItemModelPrivate9resetting(
    QAbstractItemModelPrivate *self) {
  return self->resetting;
}

//  writes the data member bool QAbstractItemModelPrivate::resetting
extern "C" Q_DECL_EXPORT
void ritual_set_25QAbstractItemModelPrivate9resetting(
    QAbstractItemModelPrivate *self,
    bool value) {
  self->resetting = value;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  the QMetaType of QAbstractItemModelPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractItemModelPrivate() {
  return new QMetaType(QMetaType::fromType<QAbstractItemModelPrivate>());
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)
