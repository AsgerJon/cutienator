//  Written by dev_tooling.RitualGenerator from the records of QtRemoteObject
//  s/6.12.0/QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/qremoteobjectabstractitemmodelreplica.h>
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h>
#include <QtRemoteObjects/qremoteobjectnode.h>
#include <QtCore/qdebug.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectabstractitemmodelreplica.cpp, line 30, as _ZN9CacheDataC1EP39QAbstractItemModelReplicaImplementationPS_
inline CacheData::CacheData(QAbstractItemModelReplicaImplementation *model, CacheData *parentItem)
    : replicaModel(model)
    , parent(parentItem)
    , hasChildren(false)
    , columnCount(0)
    , rowCount(0)
{
    if (parent)
        replicaModel->m_activeParents.insert(parent);
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectabstractitemmodelreplica.cpp, line 41, as _ZN9CacheDataD1Ev
inline CacheData::~CacheData() {
    if (parent && !replicaModel->m_activeParents.empty())
        replicaModel->m_activeParents.erase(this);
}
//  -----------------------------------------------------------------------

//  CacheData::CacheData(QAbstractItemModelReplicaImplementation *model,
//      CacheData *parentItem)
extern "C" Q_DECL_EXPORT
CacheData *ritual_ZN9CacheDataC1EP39QAbstractItemModelReplicaImplementationPS_(
    QAbstractItemModelReplicaImplementation *model,
    CacheData *parentItem) {
  return new CacheData(model, parentItem);
}

//  CacheData::~CacheData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9CacheDataD1Ev(CacheData *self) {
  delete self;
}

//  void CacheData::ensureChildren(int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN9CacheData14ensureChildrenEii(
    CacheData *self,
    int start,
    int end) {
  self->ensureChildren(start, end);
}

//  void CacheData::insertChildren(int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN9CacheData14insertChildrenEii(
    CacheData *self,
    int start,
    int end) {
  self->insertChildren(start, end);
}

//  void CacheData::removeChildren(int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN9CacheData14removeChildrenEii(
    CacheData *self,
    int start,
    int end) {
  self->removeChildren(start, end);
}

//  void CacheData::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN9CacheData5clearEv(CacheData *self) {
  self->clear();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  CacheData::CacheData(const CacheData &other)
extern "C" Q_DECL_EXPORT
CacheData *ritual_ZN9CacheDataC1ERKS_(const CacheData *other) {
  return new CacheData(*other);
}

//  reads the data member QAbstractItemModelReplicaImplementation *
//      CacheData::replicaModel
extern "C" Q_DECL_EXPORT
QAbstractItemModelReplicaImplementation *ritual_get_9CacheData12replicaModel(
    CacheData *self) {
  return self->replicaModel;
}

//  writes the data member QAbstractItemModelReplicaImplementation *
//      CacheData::replicaModel
extern "C" Q_DECL_EXPORT
void ritual_set_9CacheData12replicaModel(
    CacheData *self,
    QAbstractItemModelReplicaImplementation *value) {
  self->replicaModel = value;
}

//  reads the data member CacheData * CacheData::parent
extern "C" Q_DECL_EXPORT
CacheData *ritual_get_9CacheData6parent(CacheData *self) {
  return self->parent;
}

//  writes the data member CacheData * CacheData::parent
extern "C" Q_DECL_EXPORT
void ritual_set_9CacheData6parent(CacheData *self, CacheData *value) {
  self->parent = value;
}

//  reads the data member CachedRowEntry CacheData::cachedRowEntry
extern "C" Q_DECL_EXPORT
QList<CacheEntry> *ritual_get_9CacheData14cachedRowEntry(CacheData *self) {
  return &self->cachedRowEntry;
}

//  writes the data member CachedRowEntry CacheData::cachedRowEntry
extern "C" Q_DECL_EXPORT
void ritual_set_9CacheData14cachedRowEntry(
    CacheData *self,
    const QList<CacheEntry> *value) {
  self->cachedRowEntry = *value;
}

//  reads the data member bool CacheData::hasChildren
extern "C" Q_DECL_EXPORT
bool ritual_get_9CacheData11hasChildren(CacheData *self) {
  return self->hasChildren;
}

//  writes the data member bool CacheData::hasChildren
extern "C" Q_DECL_EXPORT
void ritual_set_9CacheData11hasChildren(CacheData *self, bool value) {
  self->hasChildren = value;
}

//  reads the data member int CacheData::columnCount
extern "C" Q_DECL_EXPORT
int ritual_get_9CacheData11columnCount(CacheData *self) {
  return self->columnCount;
}

//  writes the data member int CacheData::columnCount
extern "C" Q_DECL_EXPORT
void ritual_set_9CacheData11columnCount(CacheData *self, int value) {
  self->columnCount = value;
}

//  reads the data member int CacheData::rowCount
extern "C" Q_DECL_EXPORT
int ritual_get_9CacheData8rowCount(CacheData *self) {
  return self->rowCount;
}

//  writes the data member int CacheData::rowCount
extern "C" Q_DECL_EXPORT
void ritual_set_9CacheData8rowCount(CacheData *self, int value) {
  self->rowCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of CacheData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_CacheData() {
  return new QMetaType(QMetaType::fromType<CacheData>());
}
