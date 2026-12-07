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

//  QtPrivate::QModelIndexWrapper::QModelIndexWrapper(const QModelIndex &i)
extern "C" Q_DECL_EXPORT
QtPrivate::QModelIndexWrapper *ritual_ZN9QtPrivate18QModelIndexWrapperC1ERK11QModelIndex(
    const QModelIndex *i) {
  return new QtPrivate::QModelIndexWrapper(*i);
}

//  QModelIndex QtPrivate::QModelIndexWrapper::operator QModelIndex() const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK9QtPrivate18QModelIndexWrappercv11QModelIndexEv(
    const QtPrivate::QModelIndexWrapper *self) {
  return new QModelIndex(self->operator QModelIndex());
}

//  bool operator==(const QModelIndexWrapper &l, const QModelIndexWrapper &r)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivateeqERKNS_18QModelIndexWrapperES2_(
    const QtPrivate::QModelIndexWrapper *l,
    const QtPrivate::QModelIndexWrapper *r) {
  return operator==(*l, *r);
}

//  bool operator!=(const QModelIndexWrapper &l, const QModelIndexWrapper &r)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivateneERKNS_18QModelIndexWrapperES2_(
    const QtPrivate::QModelIndexWrapper *l,
    const QtPrivate::QModelIndexWrapper *r) {
  return operator!=(*l, *r);
}

//  bool operator==(const QModelIndexWrapper &l, const QModelIndex &r)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivateeqERKNS_18QModelIndexWrapperERK11QModelIndex(
    const QtPrivate::QModelIndexWrapper *l,
    const QModelIndex *r) {
  return operator==(*l, *r);
}

//  bool operator!=(const QModelIndexWrapper &l, const QModelIndex &r)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivateneERKNS_18QModelIndexWrapperERK11QModelIndex(
    const QtPrivate::QModelIndexWrapper *l,
    const QModelIndex *r) {
  return operator!=(*l, *r);
}

//  bool operator==(const QModelIndex &l, const QModelIndexWrapper &r)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivateeqERK11QModelIndexRKNS_18QModelIndexWrapperE(
    const QModelIndex *l,
    const QtPrivate::QModelIndexWrapper *r) {
  return operator==(*l, *r);
}

//  bool operator!=(const QModelIndex &l, const QModelIndexWrapper &r)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivateneERK11QModelIndexRKNS_18QModelIndexWrapperE(
    const QModelIndex *l,
    const QtPrivate::QModelIndexWrapper *r) {
  return operator!=(*l, *r);
}

//  QtPrivate::QModelIndexWrapper::~QModelIndexWrapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate18QModelIndexWrapperD1Ev(
    QtPrivate::QModelIndexWrapper *self) {
  delete self;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  QtPrivate::QModelIndexWrapper::QModelIndexWrapper(const
//      QtPrivate::QModelIndexWrapper &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QModelIndexWrapper *ritual_ZN9QtPrivate18QModelIndexWrapperC1ERKS0_(
    const QtPrivate::QModelIndexWrapper *other) {
  return new QtPrivate::QModelIndexWrapper(*other);
}

//  reads the data member QModelIndex QtPrivate::QModelIndexWrapper::index
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_9QtPrivate18QModelIndexWrapper5index(
    QtPrivate::QModelIndexWrapper *self) {
  return &self->index;
}

//  writes the data member QModelIndex QtPrivate::QModelIndexWrapper::index
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QModelIndexWrapper5index(
    QtPrivate::QModelIndexWrapper *self,
    const QModelIndex *value) {
  self->index = *value;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  the QMetaType of QtPrivate::QModelIndexWrapper, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QModelIndexWrapper() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QModelIndexWrapper>());
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)
