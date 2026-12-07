//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectsource_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectsource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 655, as _ZN23QRemoteObjectSourceBase7PrivateC1EP21QRemoteObjectSourceIoP23QRemoteObjectRootSource
inline QRemoteObjectSourceBase::Private::Private(QRemoteObjectSourceIo *io, QRemoteObjectRootSource *root)
    : m_sourceIo(io), codec(io->m_codec.data()), isDynamic(false), root(root)
{
}
//  -----------------------------------------------------------------------

//  QRemoteObjectSourceBase::Private::Private(QRemoteObjectSourceIo *io,
//      QRemoteObjectRootSource *root)
extern "C" Q_DECL_EXPORT
QRemoteObjectSourceBase::Private *ritual_ZN23QRemoteObjectSourceBase7PrivateC1EP21QRemoteObjectSourceIoP23QRemoteObjectRootSource(
    QRemoteObjectSourceIo *io,
    QRemoteObjectRootSource *root) {
  return new QRemoteObjectSourceBase::Private(io, root);
}

//  QRemoteObjectSourceBase::Private::~Private()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRemoteObjectSourceBase7PrivateD1Ev(
    QRemoteObjectSourceBase::Private *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtRemoteObjects/qconnectionfactories.h>
#include <QtCore/qlist.h>

//  QRemoteObjectSourceBase::Private::Private(const
//      QRemoteObjectSourceBase::Private &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectSourceBase::Private *ritual_ZN23QRemoteObjectSourceBase7PrivateC1ERKS0_(
    const QRemoteObjectSourceBase::Private *other) {
  return new QRemoteObjectSourceBase::Private(*other);
}

//  reads the data member QRemoteObjectSourceIo *
//      QRemoteObjectSourceBase::Private::m_sourceIo
extern "C" Q_DECL_EXPORT
QRemoteObjectSourceIo *ritual_get_23QRemoteObjectSourceBase7Private10m_sourceIo(
    QRemoteObjectSourceBase::Private *self) {
  return self->m_sourceIo;
}

//  writes the data member QRemoteObjectSourceIo *
//      QRemoteObjectSourceBase::Private::m_sourceIo
extern "C" Q_DECL_EXPORT
void ritual_set_23QRemoteObjectSourceBase7Private10m_sourceIo(
    QRemoteObjectSourceBase::Private *self,
    QRemoteObjectSourceIo *value) {
  self->m_sourceIo = value;
}

//  reads the data member QList<QtROIoDeviceBase *>
//      QRemoteObjectSourceBase::Private::m_listeners
extern "C" Q_DECL_EXPORT
QList<QtROIoDeviceBase *> *ritual_get_23QRemoteObjectSourceBase7Private11m_listeners(
    QRemoteObjectSourceBase::Private *self) {
  return &self->m_listeners;
}

//  writes the data member QList<QtROIoDeviceBase *>
//      QRemoteObjectSourceBase::Private::m_listeners
extern "C" Q_DECL_EXPORT
void ritual_set_23QRemoteObjectSourceBase7Private11m_listeners(
    QRemoteObjectSourceBase::Private *self,
    const QList<QtROIoDeviceBase *> *value) {
  self->m_listeners = *value;
}

//  reads the data member QRemoteObjectPackets::CodecBase *
//      QRemoteObjectSourceBase::Private::codec
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::CodecBase *ritual_get_23QRemoteObjectSourceBase7Private5codec(
    QRemoteObjectSourceBase::Private *self) {
  return self->codec;
}

//  writes the data member QRemoteObjectPackets::CodecBase *
//      QRemoteObjectSourceBase::Private::codec
extern "C" Q_DECL_EXPORT
void ritual_set_23QRemoteObjectSourceBase7Private5codec(
    QRemoteObjectSourceBase::Private *self,
    QRemoteObjectPackets::CodecBase *value) {
  self->codec = value;
}

//  reads the data member bool QRemoteObjectSourceBase::Private::isDynamic
extern "C" Q_DECL_EXPORT
bool ritual_get_23QRemoteObjectSourceBase7Private9isDynamic(
    QRemoteObjectSourceBase::Private *self) {
  return self->isDynamic;
}

//  writes the data member bool QRemoteObjectSourceBase::Private::isDynamic
extern "C" Q_DECL_EXPORT
void ritual_set_23QRemoteObjectSourceBase7Private9isDynamic(
    QRemoteObjectSourceBase::Private *self,
    bool value) {
  self->isDynamic = value;
}

//  reads the data member QRemoteObjectRootSource *
//      QRemoteObjectSourceBase::Private::root
extern "C" Q_DECL_EXPORT
QRemoteObjectRootSource *ritual_get_23QRemoteObjectSourceBase7Private4root(
    QRemoteObjectSourceBase::Private *self) {
  return self->root;
}

//  writes the data member QRemoteObjectRootSource *
//      QRemoteObjectSourceBase::Private::root
extern "C" Q_DECL_EXPORT
void ritual_set_23QRemoteObjectSourceBase7Private4root(
    QRemoteObjectSourceBase::Private *self,
    QRemoteObjectRootSource *value) {
  self->root = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qstring.h>

//  reads the data member QSet<QString>
//      QRemoteObjectSourceBase::Private::sentTypes
extern "C" Q_DECL_EXPORT
QSet<QString> *ritual_get_23QRemoteObjectSourceBase7Private9sentTypes(
    QRemoteObjectSourceBase::Private *self) {
  return &self->sentTypes;
}

//  writes the data member QSet<QString>
//      QRemoteObjectSourceBase::Private::sentTypes
extern "C" Q_DECL_EXPORT
void ritual_set_23QRemoteObjectSourceBase7Private9sentTypes(
    QRemoteObjectSourceBase::Private *self,
    const QSet<QString> *value) {
  self->sentTypes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectSourceBase::Private, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectSourceBase_Private() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectSourceBase::Private>());
}
