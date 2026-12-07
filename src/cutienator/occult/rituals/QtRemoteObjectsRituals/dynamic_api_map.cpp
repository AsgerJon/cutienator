//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectsource_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectsource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmetaobjectbuilder_p.h>
#include <QtRemoteObjects/private/qremoteobjectcontainers_p.h>
#include <QtRemoteObjects/qremoteobjectnode.h>
#include <QtRemoteObjects/private/qremoteobjectnode_p.h>
#include <QtRemoteObjects/qremoteobjectregistry.h>
#include <QtRemoteObjects/qremoteobjectdynamicreplica.h>
#include <QtRemoteObjects/private/qremoteobjectpacket_p.h>
#include <QtRemoteObjects/private/qremoteobjectregistrysource_p.h>
#include <QtRemoteObjects/private/qremoteobjectreplica_p.h>
#include <QtRemoteObjects/private/qremoteobjectsource_p.h>
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h>
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodeladapter_p.h>
#include <QtCore/qabstractitemmodel.h>
#include <memory>
#include <algorithm>
#include <QtRemoteObjects/qremoteobjectsource.h>
#include <QtRemoteObjects/private/qremoteobjectsource_p.h>
#include <QtRemoteObjects/qremoteobjectnode.h>
#include <QtRemoteObjects/qremoteobjectdynamicreplica.h>
#include <QtRemoteObjects/private/qconnectionfactories_p.h>
#include <QtRemoteObjects/private/qremoteobjectsourceio_p.h>
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodeladapter_p.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/qabstractitemmodel.h>
#include <algorithm>
#include <iterator>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace QRemoteObjectStringLiterals;

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectnode.cpp, line 247, as _ZN15QtRemoteObjects37getTypeNameAndMetaobjectFromClassInfoERPK11QMetaObject
inline QString QtRemoteObjects::getTypeNameAndMetaobjectFromClassInfo(const QMetaObject *& meta) {
    QString typeName;
    const int ind = meta->indexOfClassInfo(QCLASSINFO_REMOTEOBJECT_TYPE);
    if (ind != -1) { //We have an object created from repc or at least with QCLASSINFO defined
        typeName = QString::fromLatin1(meta->classInfo(ind).value());
        while (true) {
            Q_ASSERT(meta->superClass());//This recurses to QObject, which doesn't have QCLASSINFO_REMOTEOBJECT_TYPE
            //At the point superclass doesn't have the same QCLASSINFO_REMOTEOBJECT_TYPE,
            //we have the metaobject we should work from
            if (ind != meta->superClass()->indexOfClassInfo(QCLASSINFO_REMOTEOBJECT_TYPE))
                break;
            meta = meta->superClass();
        }
    }
    return typeName;
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 609, as _ZNK13DynamicApiMap20signalParameterNamesEi
inline QByteArrayList DynamicApiMap::signalParameterNames(int index) const
{
    const int objectIndex = m_signals.at(index);
    checkCache(objectIndex);
    return m_cachedMetamethod.parameterNames();
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 634, as _ZNK13DynamicApiMap10methodTypeEi
inline QMetaMethod::MethodType DynamicApiMap::methodType(int index) const
{
    const int objectIndex = m_methods.at(index);
    checkCache(objectIndex);
    return m_cachedMetamethod.methodType();
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 641, as _ZNK13DynamicApiMap8typeNameEi
inline const QByteArray DynamicApiMap::typeName(int index) const
{
    const int objectIndex = m_methods.at(index);
    checkCache(objectIndex);
    return m_cachedMetamethod.typeName();
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 648, as _ZNK13DynamicApiMap20methodParameterNamesEi
inline QByteArrayList DynamicApiMap::methodParameterNames(int index) const
{
    const int objectIndex = m_methods.at(index);
    checkCache(objectIndex);
    return m_cachedMetamethod.parameterNames();
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 616, as _ZNK13DynamicApiMap14parameterCountEi
inline int DynamicApiMap::parameterCount(int objectIndex) const
{
    checkCache(objectIndex);
    return m_cachedMetamethod.parameterCount();
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 622, as _ZNK13DynamicApiMap13parameterTypeEii
inline int DynamicApiMap::parameterType(int objectIndex, int paramIndex) const
{
    checkCache(objectIndex);
    return m_cachedMetamethod.parameterType(paramIndex);
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 628, as _ZNK13DynamicApiMap9signatureEi
inline const QByteArray DynamicApiMap::signature(int objectIndex) const
{
    checkCache(objectIndex);
    return m_cachedMetamethod.methodSignature();
}
//  -----------------------------------------------------------------------

//  DynamicApiMap::~DynamicApiMap()
extern "C" Q_DECL_EXPORT
void ritual_ZN13DynamicApiMapD1Ev(DynamicApiMap *self) {
  delete self;
}

//  QString DynamicApiMap::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13DynamicApiMap4nameEv(const DynamicApiMap *self) {
  return new QString(self->name());
}

//  QString DynamicApiMap::typeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13DynamicApiMap8typeNameEv(const DynamicApiMap *self) {
  return new QString(self->typeName());
}

//  QByteArray DynamicApiMap::className() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK13DynamicApiMap9classNameEv(
    const DynamicApiMap *self) {
  return new QByteArray(self->className());
}

//  int DynamicApiMap::enumCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap9enumCountEv(const DynamicApiMap *self) {
  return self->enumCount();
}

//  int DynamicApiMap::propertyCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap13propertyCountEv(const DynamicApiMap *self) {
  return self->propertyCount();
}

//  int DynamicApiMap::signalCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap11signalCountEv(const DynamicApiMap *self) {
  return self->signalCount();
}

//  int DynamicApiMap::methodCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap11methodCountEv(const DynamicApiMap *self) {
  return self->methodCount();
}

//  int DynamicApiMap::sourceEnumIndex(int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap15sourceEnumIndexEi(
    const DynamicApiMap *self,
    int index) {
  return self->sourceEnumIndex(index);
}

//  int DynamicApiMap::sourcePropertyIndex(int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap19sourcePropertyIndexEi(
    const DynamicApiMap *self,
    int index) {
  return self->sourcePropertyIndex(index);
}

//  int DynamicApiMap::sourceSignalIndex(int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap17sourceSignalIndexEi(
    const DynamicApiMap *self,
    int index) {
  return self->sourceSignalIndex(index);
}

//  int DynamicApiMap::sourceMethodIndex(int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap17sourceMethodIndexEi(
    const DynamicApiMap *self,
    int index) {
  return self->sourceMethodIndex(index);
}

//  int DynamicApiMap::signalParameterCount(int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap20signalParameterCountEi(
    const DynamicApiMap *self,
    int index) {
  return self->signalParameterCount(index);
}

//  int DynamicApiMap::signalParameterType(int sigIndex, int paramIndex)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap19signalParameterTypeEii(
    const DynamicApiMap *self,
    int sigIndex,
    int paramIndex) {
  return self->signalParameterType(sigIndex, paramIndex);
}

//  const QByteArray DynamicApiMap::signalSignature(int index) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK13DynamicApiMap15signalSignatureEi(
    const DynamicApiMap *self,
    int index) {
  return new QByteArray(self->signalSignature(index));
}

//  QByteArrayList DynamicApiMap::signalParameterNames(int index) const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK13DynamicApiMap20signalParameterNamesEi(
    const DynamicApiMap *self,
    int index) {
  return new QList<QByteArray>(self->signalParameterNames(index));
}

//  int DynamicApiMap::methodParameterCount(int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap20methodParameterCountEi(
    const DynamicApiMap *self,
    int index) {
  return self->methodParameterCount(index);
}

//  int DynamicApiMap::methodParameterType(int methodIndex, int paramIndex)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap19methodParameterTypeEii(
    const DynamicApiMap *self,
    int methodIndex,
    int paramIndex) {
  return self->methodParameterType(methodIndex, paramIndex);
}

//  const QByteArray DynamicApiMap::methodSignature(int index) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK13DynamicApiMap15methodSignatureEi(
    const DynamicApiMap *self,
    int index) {
  return new QByteArray(self->methodSignature(index));
}

//  QMetaMethod::MethodType DynamicApiMap::methodType(int index) const
extern "C" Q_DECL_EXPORT
QMetaMethod::MethodType ritual_ZNK13DynamicApiMap10methodTypeEi(
    const DynamicApiMap *self,
    int index) {
  return self->methodType(index);
}

//  const QByteArray DynamicApiMap::typeName(int index) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK13DynamicApiMap8typeNameEi(
    const DynamicApiMap *self,
    int index) {
  return new QByteArray(self->typeName(index));
}

//  QByteArrayList DynamicApiMap::methodParameterNames(int index) const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK13DynamicApiMap20methodParameterNamesEi(
    const DynamicApiMap *self,
    int index) {
  return new QList<QByteArray>(self->methodParameterNames(index));
}

//  int DynamicApiMap::propertyIndexFromSignal(int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap23propertyIndexFromSignalEi(
    const DynamicApiMap *self,
    int index) {
  return self->propertyIndexFromSignal(index);
}

//  int DynamicApiMap::propertyRawIndexFromSignal(int index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap26propertyRawIndexFromSignalEi(
    const DynamicApiMap *self,
    int index) {
  return self->propertyRawIndexFromSignal(index);
}

//  QByteArray DynamicApiMap::objectSignature() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK13DynamicApiMap15objectSignatureEv(
    const DynamicApiMap *self) {
  return new QByteArray(self->objectSignature());
}

//  bool DynamicApiMap::isDynamic() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13DynamicApiMap9isDynamicEv(const DynamicApiMap *self) {
  return self->isDynamic();
}

//  int DynamicApiMap::parameterCount(int objectIndex) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap14parameterCountEi(
    const DynamicApiMap *self,
    int objectIndex) {
  return self->parameterCount(objectIndex);
}

//  int DynamicApiMap::parameterType(int objectIndex, int paramIndex) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DynamicApiMap13parameterTypeEii(
    const DynamicApiMap *self,
    int objectIndex,
    int paramIndex) {
  return self->parameterType(objectIndex, paramIndex);
}

//  const QByteArray DynamicApiMap::signature(int objectIndex) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK13DynamicApiMap9signatureEi(
    const DynamicApiMap *self,
    int objectIndex) {
  return new QByteArray(self->signature(objectIndex));
}

//  void DynamicApiMap::checkCache(int objectIndex) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13DynamicApiMap10checkCacheEi(
    const DynamicApiMap *self,
    int objectIndex) {
  self->checkCache(objectIndex);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  DynamicApiMap::DynamicApiMap(const DynamicApiMap &other)
extern "C" Q_DECL_EXPORT
DynamicApiMap *ritual_ZN13DynamicApiMapC1ERKS_(const DynamicApiMap *other) {
  return new DynamicApiMap(*other);
}

//  reads the data member QString DynamicApiMap::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DynamicApiMap6m_name(DynamicApiMap *self) {
  return new QString(self->m_name);
}

//  writes the data member QString DynamicApiMap::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_13DynamicApiMap6m_name(
    DynamicApiMap *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QString DynamicApiMap::m_typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DynamicApiMap10m_typeName(DynamicApiMap *self) {
  return new QString(self->m_typeName);
}

//  writes the data member QString DynamicApiMap::m_typeName
extern "C" Q_DECL_EXPORT
void ritual_set_13DynamicApiMap10m_typeName(
    DynamicApiMap *self,
    const QString *value) {
  self->m_typeName = *value;
}

//  reads the data member int DynamicApiMap::m_enumCount
extern "C" Q_DECL_EXPORT
int ritual_get_13DynamicApiMap11m_enumCount(DynamicApiMap *self) {
  return self->m_enumCount;
}

//  writes the data member int DynamicApiMap::m_enumCount
extern "C" Q_DECL_EXPORT
void ritual_set_13DynamicApiMap11m_enumCount(
    DynamicApiMap *self,
    int value) {
  self->m_enumCount = value;
}

//  reads the data member int DynamicApiMap::m_enumOffset
extern "C" Q_DECL_EXPORT
int ritual_get_13DynamicApiMap12m_enumOffset(DynamicApiMap *self) {
  return self->m_enumOffset;
}

//  writes the data member int DynamicApiMap::m_enumOffset
extern "C" Q_DECL_EXPORT
void ritual_set_13DynamicApiMap12m_enumOffset(
    DynamicApiMap *self,
    int value) {
  self->m_enumOffset = value;
}

//  reads the data member QList<int> DynamicApiMap::m_properties
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_13DynamicApiMap12m_properties(DynamicApiMap *self) {
  return &self->m_properties;
}

//  writes the data member QList<int> DynamicApiMap::m_properties
extern "C" Q_DECL_EXPORT
void ritual_set_13DynamicApiMap12m_properties(
    DynamicApiMap *self,
    const QList<int> *value) {
  self->m_properties = *value;
}

//  reads the data member QList<int> DynamicApiMap::m_signals
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_13DynamicApiMap9m_signals(DynamicApiMap *self) {
  return &self->m_signals;
}

//  writes the data member QList<int> DynamicApiMap::m_signals
extern "C" Q_DECL_EXPORT
void ritual_set_13DynamicApiMap9m_signals(
    DynamicApiMap *self,
    const QList<int> *value) {
  self->m_signals = *value;
}

//  reads the data member QList<int> DynamicApiMap::m_methods
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_13DynamicApiMap9m_methods(DynamicApiMap *self) {
  return &self->m_methods;
}

//  writes the data member QList<int> DynamicApiMap::m_methods
extern "C" Q_DECL_EXPORT
void ritual_set_13DynamicApiMap9m_methods(
    DynamicApiMap *self,
    const QList<int> *value) {
  self->m_methods = *value;
}

//  reads the data member QList<int>
//      DynamicApiMap::m_propertyAssociatedWithSignal
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_13DynamicApiMap30m_propertyAssociatedWithSignal(
    DynamicApiMap *self) {
  return &self->m_propertyAssociatedWithSignal;
}

//  writes the data member QList<int>
//      DynamicApiMap::m_propertyAssociatedWithSignal
extern "C" Q_DECL_EXPORT
void ritual_set_13DynamicApiMap30m_propertyAssociatedWithSignal(
    DynamicApiMap *self,
    const QList<int> *value) {
  self->m_propertyAssociatedWithSignal = *value;
}

//  reads the data member const QMetaObject * DynamicApiMap::m_metaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_13DynamicApiMap12m_metaObject(
    DynamicApiMap *self) {
  return self->m_metaObject;
}

//  writes the data member const QMetaObject * DynamicApiMap::m_metaObject
extern "C" Q_DECL_EXPORT
void ritual_set_13DynamicApiMap12m_metaObject(
    DynamicApiMap *self,
    const QMetaObject *value) {
  self->m_metaObject = value;
}

//  reads the data member QMetaMethod DynamicApiMap::m_cachedMetamethod
extern "C" Q_DECL_EXPORT
QMetaMethod *ritual_get_13DynamicApiMap18m_cachedMetamethod(
    DynamicApiMap *self) {
  return &self->m_cachedMetamethod;
}

//  writes the data member QMetaMethod DynamicApiMap::m_cachedMetamethod
extern "C" Q_DECL_EXPORT
void ritual_set_13DynamicApiMap18m_cachedMetamethod(
    DynamicApiMap *self,
    const QMetaMethod *value) {
  self->m_cachedMetamethod = *value;
}

//  reads the data member int DynamicApiMap::m_cachedMetamethodIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13DynamicApiMap23m_cachedMetamethodIndex(
    DynamicApiMap *self) {
  return self->m_cachedMetamethodIndex;
}

//  writes the data member int DynamicApiMap::m_cachedMetamethodIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13DynamicApiMap23m_cachedMetamethodIndex(
    DynamicApiMap *self,
    int value) {
  self->m_cachedMetamethodIndex = value;
}

//  reads the data member QByteArray DynamicApiMap::m_objectSignature
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13DynamicApiMap17m_objectSignature(
    DynamicApiMap *self) {
  return &self->m_objectSignature;
}

//  writes the data member QByteArray DynamicApiMap::m_objectSignature
extern "C" Q_DECL_EXPORT
void ritual_set_13DynamicApiMap17m_objectSignature(
    DynamicApiMap *self,
    const QByteArray *value) {
  self->m_objectSignature = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DynamicApiMap, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DynamicApiMap() {
  return new QMetaType(QMetaType::fromType<DynamicApiMap>());
}
