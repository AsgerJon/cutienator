//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractitemmodel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qabstractitemmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif

//  QAbstractItemModelPrivate::Change::Change()
extern "C" Q_DECL_EXPORT
QAbstractItemModelPrivate::Change *ritual_ZN25QAbstractItemModelPrivate6ChangeC1Ev() {
  return new QAbstractItemModelPrivate::Change();
}

//  QAbstractItemModelPrivate::Change::Change(const QModelIndex &p, int f,
//      int l)
extern "C" Q_DECL_EXPORT
QAbstractItemModelPrivate::Change *ritual_ZN25QAbstractItemModelPrivate6ChangeC1ERK11QModelIndexii(
    const QModelIndex *p,
    int f,
    int l) {
  return new QAbstractItemModelPrivate::Change(*p, f, l);
}

//  bool QAbstractItemModelPrivate::Change::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QAbstractItemModelPrivate6Change7isValidEv(
    const QAbstractItemModelPrivate::Change *self) {
  return self->isValid();
}

//  QAbstractItemModelPrivate::Change::~Change()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelPrivate6ChangeD1Ev(
    QAbstractItemModelPrivate::Change *self) {
  delete self;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  QAbstractItemModelPrivate::Change::Change(const
//      QAbstractItemModelPrivate::Change &other)
extern "C" Q_DECL_EXPORT
QAbstractItemModelPrivate::Change *ritual_ZN25QAbstractItemModelPrivate6ChangeC1ERKS0_(
    const QAbstractItemModelPrivate::Change *other) {
  return new QAbstractItemModelPrivate::Change(*other);
}

//  reads the data member QModelIndex
//      QAbstractItemModelPrivate::Change::parent
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_25QAbstractItemModelPrivate6Change6parent(
    QAbstractItemModelPrivate::Change *self) {
  return &self->parent;
}

//  writes the data member QModelIndex
//      QAbstractItemModelPrivate::Change::parent
extern "C" Q_DECL_EXPORT
void ritual_set_25QAbstractItemModelPrivate6Change6parent(
    QAbstractItemModelPrivate::Change *self,
    const QModelIndex *value) {
  self->parent = *value;
}

//  reads the data member int QAbstractItemModelPrivate::Change::first
extern "C" Q_DECL_EXPORT
int ritual_get_25QAbstractItemModelPrivate6Change5first(
    QAbstractItemModelPrivate::Change *self) {
  return self->first;
}

//  writes the data member int QAbstractItemModelPrivate::Change::first
extern "C" Q_DECL_EXPORT
void ritual_set_25QAbstractItemModelPrivate6Change5first(
    QAbstractItemModelPrivate::Change *self,
    int value) {
  self->first = value;
}

//  reads the data member int QAbstractItemModelPrivate::Change::last
extern "C" Q_DECL_EXPORT
int ritual_get_25QAbstractItemModelPrivate6Change4last(
    QAbstractItemModelPrivate::Change *self) {
  return self->last;
}

//  writes the data member int QAbstractItemModelPrivate::Change::last
extern "C" Q_DECL_EXPORT
void ritual_set_25QAbstractItemModelPrivate6Change4last(
    QAbstractItemModelPrivate::Change *self,
    int value) {
  self->last = value;
}

//  reads the data member bool QAbstractItemModelPrivate::Change::needsAdjust
extern "C" Q_DECL_EXPORT
bool ritual_get_25QAbstractItemModelPrivate6Change11needsAdjust(
    QAbstractItemModelPrivate::Change *self) {
  return self->needsAdjust;
}

//  writes the data member bool
//      QAbstractItemModelPrivate::Change::needsAdjust
extern "C" Q_DECL_EXPORT
void ritual_set_25QAbstractItemModelPrivate6Change11needsAdjust(
    QAbstractItemModelPrivate::Change *self,
    bool value) {
  self->needsAdjust = value;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  the QMetaType of QAbstractItemModelPrivate::Change, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractItemModelPrivate_Change() {
  return new QMetaType(QMetaType::fromType<QAbstractItemModelPrivate::Change>());
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)
