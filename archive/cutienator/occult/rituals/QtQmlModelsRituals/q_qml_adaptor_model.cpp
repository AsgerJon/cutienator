//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmladaptormodel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmladaptormodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qtyperevision.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmldelegatemodel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmllistaccessor_p.h>
#include <QtQml/private/qqmlmetatype_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetasequence.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qurl.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qmlmodels/qqmllistaccessor.cpp, line 25, as _ZNK16QQmlListAccessor4listEv
inline QVariant QQmlListAccessor::list() const
{
    return d;
}
//  -----------------------------------------------------------------------

//  QQmlAdaptorModel::QQmlAdaptorModel()
extern "C" Q_DECL_EXPORT
QQmlAdaptorModel *ritual_ZN16QQmlAdaptorModelC1Ev() {
  return new QQmlAdaptorModel();
}

//  QQmlAdaptorModel::~QQmlAdaptorModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlAdaptorModelD1Ev(QQmlAdaptorModel *self) {
  delete self;
}

//  QVariant QQmlAdaptorModel::model() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QQmlAdaptorModel5modelEv(
    const QQmlAdaptorModel *self) {
  return new QVariant(self->model());
}

//  void QQmlAdaptorModel::setModel(const QVariant &variant)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlAdaptorModel8setModelERK8QVariant(
    QQmlAdaptorModel *self,
    const QVariant *variant) {
  self->setModel(*variant);
}

//  void QQmlAdaptorModel::invalidateModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlAdaptorModel15invalidateModelEv(QQmlAdaptorModel *self) {
  self->invalidateModel();
}

//  bool QQmlAdaptorModel::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlAdaptorModel7isValidEv(const QQmlAdaptorModel *self) {
  return self->isValid();
}

//  int QQmlAdaptorModel::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlAdaptorModel5countEv(const QQmlAdaptorModel *self) {
  return self->count();
}

//  int QQmlAdaptorModel::rowCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlAdaptorModel8rowCountEv(const QQmlAdaptorModel *self) {
  return self->rowCount();
}

//  int QQmlAdaptorModel::columnCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlAdaptorModel11columnCountEv(
    const QQmlAdaptorModel *self) {
  return self->columnCount();
}

//  int QQmlAdaptorModel::rowAt(int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlAdaptorModel5rowAtEi(
    const QQmlAdaptorModel *self,
    int index) {
  return self->rowAt(index);
}

//  int QQmlAdaptorModel::columnAt(int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlAdaptorModel8columnAtEi(
    const QQmlAdaptorModel *self,
    int index) {
  return self->columnAt(index);
}

//  int QQmlAdaptorModel::indexAt(int row, int column) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlAdaptorModel7indexAtEii(
    const QQmlAdaptorModel *self,
    int row,
    int column) {
  return self->indexAt(row, column);
}

//  void QQmlAdaptorModel::useImportVersion(QTypeRevision revision)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlAdaptorModel16useImportVersionE13QTypeRevision(
    QQmlAdaptorModel *self,
    const QTypeRevision *revision) {
  self->useImportVersion(*revision);
}

//  bool QQmlAdaptorModel::adaptsAim() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlAdaptorModel9adaptsAimEv(const QQmlAdaptorModel *self) {
  return self->adaptsAim();
}

//  QAbstractItemModel *QQmlAdaptorModel::aim()
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZN16QQmlAdaptorModel3aimEv(
    QQmlAdaptorModel *self) {
  return self->aim();
}

//  const QAbstractItemModel *QQmlAdaptorModel::aim() const
extern "C" Q_DECL_EXPORT
const QAbstractItemModel *ritual_ZNK16QQmlAdaptorModel3aimEv(
    const QQmlAdaptorModel *self) {
  return self->aim();
}

//  QVariant QQmlAdaptorModel::value(int index, const QString &role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QQmlAdaptorModel5valueEiRK7QString(
    const QQmlAdaptorModel *self,
    int index,
    const QString *role) {
  return new QVariant(self->value(index, *role));
}

//  QQmlDelegateModelItem *QQmlAdaptorModel::createItem(const
//      QQmlRefPointer<QQmlDelegateModelItemMetaType> &metaType, int index)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelItem *ritual_ZN16QQmlAdaptorModel10createItemERK14QQmlRefPointerI29QQmlDelegateModelItemMetaTypeEi(
    QQmlAdaptorModel *self,
    const QQmlRefPointer<QQmlDelegateModelItemMetaType> *metaType,
    int index) {
  return self->createItem(*metaType, index);
}

//  bool QQmlAdaptorModel::hasProxyObject() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlAdaptorModel14hasProxyObjectEv(
    const QQmlAdaptorModel *self) {
  return self->hasProxyObject();
}

//  bool QQmlAdaptorModel::notify(const QList<QQmlDelegateModelItem *>
//      &items, int index, int count, const QList<int> &roles) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlAdaptorModel6notifyERK5QListIP21QQmlDelegateModelItemEiiRKS0_IiE(
    const QQmlAdaptorModel *self,
    const QList<QQmlDelegateModelItem *> *items,
    int index,
    int count,
    const QList<int> *roles) {
  return self->notify(*items, index, count, *roles);
}

//  void QQmlAdaptorModel::replaceWatchedRoles(const QList<QByteArray>
//      &oldRoles, const QList<QByteArray> &newRoles)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlAdaptorModel19replaceWatchedRolesERK5QListI10QByteArrayES4_(
    QQmlAdaptorModel *self,
    const QList<QByteArray> *oldRoles,
    const QList<QByteArray> *newRoles) {
  self->replaceWatchedRoles(*oldRoles, *newRoles);
}

//  QVariant QQmlAdaptorModel::modelIndex(int index) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QQmlAdaptorModel10modelIndexEi(
    const QQmlAdaptorModel *self,
    int index) {
  return new QVariant(self->modelIndex(index));
}

//  QVariant QQmlAdaptorModel::parentModelIndex() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QQmlAdaptorModel16parentModelIndexEv(
    const QQmlAdaptorModel *self) {
  return new QVariant(self->parentModelIndex());
}

//  bool QQmlAdaptorModel::canFetchMore() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlAdaptorModel12canFetchMoreEv(
    const QQmlAdaptorModel *self) {
  return self->canFetchMore();
}

//  void QQmlAdaptorModel::fetchMore()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlAdaptorModel9fetchMoreEv(QQmlAdaptorModel *self) {
  self->fetchMore();
}

//  void QQmlAdaptorModel::objectDestroyedImpl(QQmlGuardImpl *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlAdaptorModel19objectDestroyedImplEP13QQmlGuardImpl(
    QQmlGuardImpl *a0) {
  QQmlAdaptorModel::objectDestroyedImpl(a0);
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtCore/qabstractitemmodel.h>
#include <QtQmlModels/private/qqmllistaccessor_p.h>
#include <QtQml/QtQml>
#include <QtQml/private/qv4persistent_p.h>

//  reads the data member Accessors * QQmlAdaptorModel::accessors
extern "C" Q_DECL_EXPORT
QQmlAdaptorModel::Accessors *ritual_get_16QQmlAdaptorModel9accessors(
    QQmlAdaptorModel *self) {
  return self->accessors;
}

//  writes the data member Accessors * QQmlAdaptorModel::accessors
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlAdaptorModel9accessors(
    QQmlAdaptorModel *self,
    QQmlAdaptorModel::Accessors *value) {
  self->accessors = value;
}

//  reads the data member QPersistentModelIndex QQmlAdaptorModel::rootIndex
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_get_16QQmlAdaptorModel9rootIndex(
    QQmlAdaptorModel *self) {
  return &self->rootIndex;
}

//  writes the data member QPersistentModelIndex QQmlAdaptorModel::rootIndex
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlAdaptorModel9rootIndex(
    QQmlAdaptorModel *self,
    const QPersistentModelIndex *value) {
  self->rootIndex = *value;
}

//  reads the data member QQmlListAccessor QQmlAdaptorModel::list
extern "C" Q_DECL_EXPORT
QQmlListAccessor *ritual_get_16QQmlAdaptorModel4list(
    QQmlAdaptorModel *self) {
  return &self->list;
}

//  writes the data member QQmlListAccessor QQmlAdaptorModel::list
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlAdaptorModel4list(
    QQmlAdaptorModel *self,
    const QQmlListAccessor *value) {
  self->list = *value;
}

//  reads the data member QV4::PersistentValue
//      QQmlAdaptorModel::modelStrongReference
extern "C" Q_DECL_EXPORT
QV4::PersistentValue *ritual_get_16QQmlAdaptorModel20modelStrongReference(
    QQmlAdaptorModel *self) {
  return &self->modelStrongReference;
}

//  writes the data member QV4::PersistentValue
//      QQmlAdaptorModel::modelStrongReference
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlAdaptorModel20modelStrongReference(
    QQmlAdaptorModel *self,
    const QV4::PersistentValue *value) {
  self->modelStrongReference = *value;
}

//  reads the data member QTypeRevision QQmlAdaptorModel::modelItemRevision
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_get_16QQmlAdaptorModel17modelItemRevision(
    QQmlAdaptorModel *self) {
  return &self->modelItemRevision;
}

//  writes the data member QTypeRevision QQmlAdaptorModel::modelItemRevision
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlAdaptorModel17modelItemRevision(
    QQmlAdaptorModel *self,
    const QTypeRevision *value) {
  self->modelItemRevision = *value;
}

//  reads the data member QQmlDelegateModel::DelegateModelAccess
//      QQmlAdaptorModel::delegateModelAccess
extern "C" Q_DECL_EXPORT
QQmlDelegateModel::DelegateModelAccess ritual_get_16QQmlAdaptorModel19delegateModelAccess(
    QQmlAdaptorModel *self) {
  return self->delegateModelAccess;
}

//  writes the data member QQmlDelegateModel::DelegateModelAccess
//      QQmlAdaptorModel::delegateModelAccess
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlAdaptorModel19delegateModelAccess(
    QQmlAdaptorModel *self,
    QQmlDelegateModel::DelegateModelAccess value) {
  self->delegateModelAccess = value;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  the QMetaType of QQmlAdaptorModel, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlAdaptorModel() {
  return new QMetaType(QMetaType::fromType<QQmlAdaptorModel>());
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)
