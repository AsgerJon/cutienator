//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/6.12.0/QtProtobuf/private/qprotobufserializer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtProtobuf/QtProtobuf>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtProtobuf/6.12.0/QtProtobuf/private/qprotobufserializer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtProtobuf/private/qprotobufserializerbase_p.h>
#include <QtProtobuf/private/qprotobufregistration_p.h>
#include <QtProtobuf/private/qtprotobufdefs_p.h>
#include <QtProtobuf/private/qtprotobuflogging_p.h>
#include <QtProtobuf/private/qtprotobufserializerhelpers_p.h>
#include <QtProtobuf/qprotobufmessage.h>
#include <QtProtobuf/qprotobufpropertyordering.h>
#include <QtProtobuf/qprotobufrepeatediterator.h>
#include <QtProtobuf/qtprotobuftypes.h>
#include <QtProtobuf/qprotobufserializer.h>
#include <QtProtobuf/private/protobufscalarserializers_p.h>
#include <QtProtobuf/private/qprotobufmessage_p.h>
#include <QtProtobuf/private/qprotobufregistration_p.h>
#include <QtProtobuf/private/qprotobufserializer_p.h>
#include <QtProtobuf/private/qprotobufserializerbase_p.h>
#include <QtProtobuf/private/qtprotobufdefs_p.h>
#include <QtProtobuf/private/qtprotobufserializerhelpers_p.h>
#include <QtProtobuf/qprotobufmessage.h>
#include <QtProtobuf/qtprotobuftypes.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qreadwritelock.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qtgrpc/src/protobuf/qprotobufserializerbase.cpp, line 18, as _ZN23QProtobufSerializerBaseC2Ev
inline QProtobufSerializerBase::QProtobufSerializerBase() = default;

//  from ../qtgrpc/src/protobuf/qprotobufserializer.cpp, line 181, as _ZN23QProtobufSerializerImplD1Ev
inline QProtobufSerializerImpl::~QProtobufSerializerImpl() = default;

//  from ../qtgrpc/src/protobuf/qprotobufserializer.cpp, line 254, as _ZN23QProtobufSerializerImpl26serializeMessageFieldBeginEv
inline void QProtobufSerializerImpl::serializeMessageFieldBegin()
{
    m_state.emplaceBack(std::move(m_result));
    m_result = {};
}

//  from ../qtgrpc/src/protobuf/qprotobufserializerbase.cpp, line 19, as _ZN23QProtobufSerializerBaseD2Ev
inline QProtobufSerializerBase::~QProtobufSerializerBase() = default;

//  from ../qtgrpc/src/protobuf/qprotobufserializerbase.cpp, line 76, as _ZN23QProtobufSerializerBase21serializeMessageFieldEPK16QProtobufMessageRKN17QtProtobufPrivate18QProtobufFieldInfoE
inline void QProtobufSerializerBase::serializeMessageField(const QProtobufMessage *message,
                                                    const QtProtobufPrivate::QProtobufFieldInfo
                                                        &fieldInfo)
{
    serializeMessageFieldBegin();
    serializeMessage(message);
    serializeMessageFieldEnd(message, fieldInfo);
}

//  from ../qtgrpc/src/protobuf/qprotobufserializer.cpp, line 183, as _ZN23QProtobufSerializerImpl5resetEv
inline void QProtobufSerializerImpl::reset()
{
    m_state.clear();
    m_result = {};
}

//  from ../qtgrpc/src/protobuf/qprotobufserializer.cpp, line 189, as _ZN23QProtobufSerializerImpl22serializeUnknownFieldsEPK16QProtobufMessage
inline void QProtobufSerializerImpl::serializeUnknownFields(const QProtobufMessage *message)
{
    if (m_parent->preserveUnknownFields) {
        // Restore any unknown fields we have stored away:
        for (const auto &fields :
             std::as_const(QProtobufMessagePrivate::get(message)->unknownEntries)) {
            m_result += fields.join();
        }
    }
}
//  -----------------------------------------------------------------------

//  QProtobufSerializerImpl::~QProtobufSerializerImpl()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QProtobufSerializerImplD1Ev(QProtobufSerializerImpl *self) {
  delete self;
}

//  const QByteArray &QProtobufSerializerImpl::result() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK23QProtobufSerializerImpl6resultEv(
    const QProtobufSerializerImpl *self) {
  return new QByteArray(self->result());
}

//  void QProtobufSerializerImpl::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QProtobufSerializerImpl5resetEv(
    QProtobufSerializerImpl *self) {
  self->reset();
}

//  void QProtobufSerializerImpl::serializeUnknownFields(const
//      QProtobufMessage *message)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QProtobufSerializerImpl22serializeUnknownFieldsEPK16QProtobufMessage(
    QProtobufSerializerImpl *self,
    const QProtobufMessage *message) {
  self->serializeUnknownFields(message);
}

//  void QProtobufSerializerImpl::serializeMessageFieldBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QProtobufSerializerImpl26serializeMessageFieldBeginEv(
    QProtobufSerializerImpl *self) {
  self->serializeMessageFieldBegin();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QProtobufSerializerPrivate *
//      QProtobufSerializerImpl::m_parent
extern "C" Q_DECL_EXPORT
QProtobufSerializerPrivate *ritual_get_23QProtobufSerializerImpl8m_parent(
    QProtobufSerializerImpl *self) {
  return self->m_parent;
}

//  writes the data member QProtobufSerializerPrivate *
//      QProtobufSerializerImpl::m_parent
extern "C" Q_DECL_EXPORT
void ritual_set_23QProtobufSerializerImpl8m_parent(
    QProtobufSerializerImpl *self,
    QProtobufSerializerPrivate *value) {
  self->m_parent = value;
}

//  reads the data member QByteArray QProtobufSerializerImpl::m_result
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QProtobufSerializerImpl8m_result(
    QProtobufSerializerImpl *self) {
  return &self->m_result;
}

//  writes the data member QByteArray QProtobufSerializerImpl::m_result
extern "C" Q_DECL_EXPORT
void ritual_set_23QProtobufSerializerImpl8m_result(
    QProtobufSerializerImpl *self,
    const QByteArray *value) {
  self->m_result = *value;
}

//  reads the data member QList<QByteArray> QProtobufSerializerImpl::m_state
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_23QProtobufSerializerImpl7m_state(
    QProtobufSerializerImpl *self) {
  return &self->m_state;
}

//  writes the data member QList<QByteArray> QProtobufSerializerImpl::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_23QProtobufSerializerImpl7m_state(
    QProtobufSerializerImpl *self,
    const QList<QByteArray> *value) {
  self->m_state = *value;
}
