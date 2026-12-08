//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qsortfilterproxymodelhelper_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qsortfilterproxymodelhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif

//  QRowsRemoval::QRowsRemoval(const QModelIndex &parent_source, int start,
//      int end)
extern "C" Q_DECL_EXPORT
QRowsRemoval *ritual_ZN12QRowsRemovalC1ERK11QModelIndexii(
    const QModelIndex *parent_source,
    int start,
    int end) {
  return new QRowsRemoval(*parent_source, start, end);
}

//  QRowsRemoval::QRowsRemoval()
extern "C" Q_DECL_EXPORT
QRowsRemoval *ritual_ZN12QRowsRemovalC1Ev() {
  return new QRowsRemoval();
}

//  bool QRowsRemoval::contains(QModelIndex parent, int row) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QRowsRemoval8containsE11QModelIndexi(
    const QRowsRemoval *self,
    const QModelIndex *parent,
    int row) {
  return self->contains(*parent, row);
}

//  QRowsRemoval::~QRowsRemoval()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRowsRemovalD1Ev(QRowsRemoval *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  QRowsRemoval::QRowsRemoval(const QRowsRemoval &other)
extern "C" Q_DECL_EXPORT
QRowsRemoval *ritual_ZN12QRowsRemovalC1ERKS_(const QRowsRemoval *other) {
  return new QRowsRemoval(*other);
}

//  reads the data member QModelIndex QRowsRemoval::parent_source
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_get_12QRowsRemoval13parent_source(QRowsRemoval *self) {
  return &self->parent_source;
}

//  writes the data member QModelIndex QRowsRemoval::parent_source
extern "C" Q_DECL_EXPORT
void ritual_set_12QRowsRemoval13parent_source(
    QRowsRemoval *self,
    const QModelIndex *value) {
  self->parent_source = *value;
}

//  reads the data member int QRowsRemoval::start
extern "C" Q_DECL_EXPORT
int ritual_get_12QRowsRemoval5start(QRowsRemoval *self) {
  return self->start;
}

//  writes the data member int QRowsRemoval::start
extern "C" Q_DECL_EXPORT
void ritual_set_12QRowsRemoval5start(QRowsRemoval *self, int value) {
  self->start = value;
}

//  reads the data member int QRowsRemoval::end
extern "C" Q_DECL_EXPORT
int ritual_get_12QRowsRemoval3end(QRowsRemoval *self) {
  return self->end;
}

//  writes the data member int QRowsRemoval::end
extern "C" Q_DECL_EXPORT
void ritual_set_12QRowsRemoval3end(QRowsRemoval *self, int value) {
  self->end = value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  the QMetaType of QRowsRemoval, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRowsRemoval() {
  return new QMetaType(QMetaType::fromType<QRowsRemoval>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
