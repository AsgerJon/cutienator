//  Written by dev_tooling.RitualGenerator from the records of
//  QtProtobuf/6.12.0/QtProtobuf/private/qprotobufserializer_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-30: the constructor, with the code its
//  table of virtual functions needs, is added at the end. Kept as it
//  is when the generator runs again.
#include <QtCore/private/qglobal_p.h>
#include <QtProtobuf/QtProtobuf>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtProtobuf/private/qprotobufserializer_p.h>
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

//  Added by hand on 2026-11-30: the constructor, and what the tables of
//  virtual functions of QProtobufSerializerImpl and of its base name
//  that this file did not have, taken from qprotobufserializer.cpp and
//  qprotobufserializerbase.cpp. Qt's library keeps both classes to
//  itself, so their tables are written here, from these copies made
//  'inline'.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it. Taken by hand.

using namespace QtProtobufPrivate;
using namespace ProtobufScalarSerializers;

//  from ../qtgrpc/src/protobuf/protobufscalarserializers_p.cpp, line 8, as _ZN25ProtobufScalarSerializers25serializeVarintCommonImplEy
inline QByteArray ProtobufScalarSerializers::serializeVarintCommonImpl(quint64 value)
{
    if (value == 0)
        return { 1, char(0) };

    QByteArray result;
    while (value != 0) {
        // Put 7 bits to result buffer and mark as "not last" (0b10000000)
        result.append((value & 0b01111111) | 0b10000000);
        // Divide values to chunks of 7 bits and move to next chunk
        value >>= 7;
    }

    result.back() &= ~0b10000000;
    return result;
}

//  from ../qtgrpc/src/protobuf/protobufscalarserializers_p.cpp, line 31, as _ZN25ProtobufScalarSerializers26prependLengthDelimitedSizeERK10QByteArray
inline QByteArray ProtobufScalarSerializers::prependLengthDelimitedSize(const QByteArray &data)
{
    return serializeVarintCommonImpl(data.size()) + data;
}

//  from ../qtgrpc/src/protobuf/protobufscalarserializers_p.cpp, line 36, as _ZN25ProtobufScalarSerializers26deserializeLengthDelimitedER26QProtobufSelfcheckIterator
inline std::optional<QByteArray>
ProtobufScalarSerializers::deserializeLengthDelimited(QProtobufSelfcheckIterator &it)
{
    if (it.bytesLeft() != 0) {
        if (auto opt = deserializeVarintCommon<QtProtobuf::uint64>(it); opt) {
            if (quint64 length = opt.value(); it.isValid() && quint64(it.bytesLeft()) >= length
                && length <= quint64(QByteArray::maxSize())) {
                QByteArray result(it.data(), qsizetype(length));
                it += length;
                return { std::move(result) };
            }
        }
    }
    return std::nullopt;
}

//  from ../qtgrpc/src/protobuf/qprotobufserializer.cpp, line 44, as local:qprotobufserializer.cpp:findIntegratedTypeHandler
template<std::size_t N>
using SerializerRegistryType =
        std::array<QProtobufSerializerPrivate::ProtobufSerializationHandler, N>;

namespace {

#define QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(Type, WireType)             \
    { QMetaType::fromType<Type>(),                                              \
      QProtobufSerializerPrivate::serializeWrapper<Type, serializeBasic<Type>>, \
      deserializeBasic<Type>, ProtobufFieldPresenceChecker::isPresent<Type>, WireType }
#define QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(ListType, Type)               \
    { QMetaType::fromType<ListType>(),                                                 \
      QProtobufSerializerPrivate::serializeWrapper<ListType, serializeListType<Type>>, \
      deserializeList<Type>, ProtobufFieldPresenceChecker::isPresent<ListType>,        \
      QtProtobuf::WireTypes::LengthDelimited }

#define QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(ListType, Type, WireType) \
    { QMetaType::fromType<ListType>(),                                                        \
      QProtobufSerializerPrivate::serializeNonPackedWrapper<ListType,                         \
                                                            serializeNonPackedList<Type>>,    \
      deserializeNonPackedList<Type>, ProtobufFieldPresenceChecker::isPresent<ListType>,      \
      WireType }

constexpr SerializerRegistryType<30> IntegratedTypesSerializers = { {
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(float, QtProtobuf::WireTypes::Fixed32),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(double, QtProtobuf::WireTypes::Fixed64),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QtProtobuf::int32,
                                                    QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QtProtobuf::int64,
                                                    QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QtProtobuf::uint32,
                                                    QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QtProtobuf::uint64,
                                                    QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QtProtobuf::sint32,
                                                    QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QtProtobuf::sint64,
                                                    QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QtProtobuf::fixed32,
                                                    QtProtobuf::WireTypes::Fixed32),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QtProtobuf::fixed64,
                                                    QtProtobuf::WireTypes::Fixed64),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QtProtobuf::sfixed32,
                                                    QtProtobuf::WireTypes::Fixed32),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QtProtobuf::sfixed64,
                                                    QtProtobuf::WireTypes::Fixed64),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QtProtobuf::boolean,
                                                    QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QString,
                                                    QtProtobuf::WireTypes::LengthDelimited),
        QT_CONSTRUCT_PROTOBUF_SERIALIZATION_HANDLER(QByteArray,
                                                    QtProtobuf::WireTypes::LengthDelimited),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::floatList, float),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::doubleList, double),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::int32List, QtProtobuf::int32),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::int64List, QtProtobuf::int64),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::uint32List,
                                                         QtProtobuf::uint32),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::uint64List,
                                                         QtProtobuf::uint64),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::sint32List,
                                                         QtProtobuf::sint32),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::sint64List,
                                                         QtProtobuf::sint64),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::fixed32List,
                                                         QtProtobuf::fixed32),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::fixed64List,
                                                         QtProtobuf::fixed64),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::sfixed32List,
                                                         QtProtobuf::sfixed32),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::sfixed64List,
                                                         QtProtobuf::sfixed64),
        QT_CONSTRUCT_PROTOBUF_LIST_SERIALIZATION_HANDLER(QtProtobuf::boolList, QtProtobuf::boolean),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QStringList, QString, QtProtobuf::WireTypes::LengthDelimited),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QByteArrayList, QByteArray, QtProtobuf::WireTypes::LengthDelimited),
} };

constexpr SerializerRegistryType<13> IntegratedNonPackedSerializers = { {
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(QtProtobuf::floatList, float,
                                                                    QtProtobuf::WireTypes::Fixed32),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(QtProtobuf::doubleList, double,
                                                                    QtProtobuf::WireTypes::Fixed64),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QtProtobuf::int32List, QtProtobuf::int32, QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QtProtobuf::int64List, QtProtobuf::int64, QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QtProtobuf::uint32List, QtProtobuf::uint32, QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QtProtobuf::uint64List, QtProtobuf::uint64, QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QtProtobuf::sint32List, QtProtobuf::sint32, QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QtProtobuf::sint64List, QtProtobuf::sint64, QtProtobuf::WireTypes::Varint),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QtProtobuf::fixed32List, QtProtobuf::fixed32, QtProtobuf::WireTypes::Fixed32),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QtProtobuf::fixed64List, QtProtobuf::fixed64, QtProtobuf::WireTypes::Fixed64),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QtProtobuf::sfixed32List, QtProtobuf::sfixed32, QtProtobuf::WireTypes::Fixed32),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QtProtobuf::sfixed64List, QtProtobuf::sfixed64, QtProtobuf::WireTypes::Fixed64),
        QT_CONSTRUCT_PROTOBUF_NON_PACKED_LIST_SERIALIZATION_HANDLER(
                QtProtobuf::boolList, QtProtobuf::boolean, QtProtobuf::WireTypes::Varint),
} };

template<std::size_t N>
std::optional<QProtobufSerializerPrivate::ProtobufSerializationHandler>
findIntegratedTypeHandlerImpl(QMetaType metaType, const SerializerRegistryType<N> &registry)
{
    typename SerializerRegistryType<N>::const_iterator it = std::find_if(
            registry.begin(), registry.end(),
            [&metaType](const QProtobufSerializerPrivate::ProtobufSerializationHandler &handler) {
                return handler.metaType == metaType;
            });
    if (it == registry.end())
        return std::nullopt;
    return { *it };
}

std::optional<QProtobufSerializerPrivate::ProtobufSerializationHandler>
findIntegratedTypeHandler(QMetaType metaType, bool nonPacked)
{
    if (nonPacked)
        return findIntegratedTypeHandlerImpl(metaType, IntegratedNonPackedSerializers);

    return findIntegratedTypeHandlerImpl(metaType, IntegratedTypesSerializers);
}
} // namespace

//  from ../qtgrpc/src/protobuf/qprotobufserializerbase.cpp, line 21, as _ZN23QProtobufSerializerBase16serializeMessageEPK16QProtobufMessage
inline void QProtobufSerializerBase::serializeMessage(const QProtobufMessage *message)
{
    Q_ASSERT(message != nullptr);

    const auto *ordering = message->propertyOrdering();
    Q_ASSERT(ordering != nullptr);

    for (int index = 0; index < ordering->fieldCount(); ++index) {
        int fieldNumber = ordering->fieldNumber(index);
        Q_ASSERT_X(fieldNumber <= ProtobufFieldNumMax && fieldNumber >= ProtobufFieldNumMin, "",
                   "Protobuf field number is out of range");
        QtProtobufPrivate::QProtobufFieldInfo fieldInfo(*ordering, index);
        QVariant value = QtProtobufSerializerHelpers::messageProperty(message, fieldInfo);
        QMetaType metaType = value.metaType();

        // Empty value
        if (metaType.id() == QMetaType::UnknownType || value.isNull())
            continue;

        if (metaType.flags().testFlag(QMetaType::IsPointer)) {
            serializeMessageField(value.value<QProtobufMessage *>(), fieldInfo);
            continue;
        }

        if (value.canView(QMetaType::fromType<QProtobufRepeatedIterator>())) {
            QProtobufRepeatedIterator propertyIt = value.view<QProtobufRepeatedIterator>();
            while (propertyIt.hasNext())
                serializeMessageField(propertyIt.next(), fieldInfo);
            continue;
        }

        QtProtobufPrivate::FieldFlags flags = fieldInfo.fieldFlags();
        // Convert enums to something known by scalar type serializers
        if (flags.testFlag(QtProtobufPrivate::FieldFlag::Enum)) {
            if (!serializeEnum(value, fieldInfo))
                qProtoWarning() << metaType << " is not registered as protobuf enum";
            continue;
        }

        if (serializeScalarField(value, fieldInfo))
            continue;

        auto handler = QtProtobufPrivate::findHandler(metaType);
        if (!handler.serializer) {
            qProtoWarning("No serializer found for type %s", value.typeName());
            continue;
        }

        handler.serializer([this](const QProtobufMessage *message,
                                  const QtProtobufPrivate::QProtobufFieldInfo
                                      &fieldInfo) { serializeMessageField(message, fieldInfo); },
                           value.constData(), fieldInfo);
    }
}

//  from ../qtgrpc/src/protobuf/qprotobufserializer.cpp, line 176, as _ZN23QProtobufSerializerImplC1EP26QProtobufSerializerPrivate
inline QProtobufSerializerImpl::QProtobufSerializerImpl(QProtobufSerializerPrivate *parent) : m_parent(parent)
{

}

//  from ../qtgrpc/src/protobuf/qprotobufserializer.cpp, line 200, as _ZN23QProtobufSerializerImpl13serializeEnumER8QVariantRKN17QtProtobufPrivate18QProtobufFieldInfoE
inline bool QProtobufSerializerImpl::serializeEnum(QVariant &value,
                                            const QtProtobufPrivate::QProtobufFieldInfo &fieldInfo)
{
    const auto fieldFlags = fieldInfo.fieldFlags();
    if (fieldFlags.testFlag(QtProtobufPrivate::FieldFlag::Repeated)) {
        if (!value.canConvert<QList<QtProtobuf::int64>>())
            return false;
        QList<QtProtobuf::int64> listValue = value.value<QList<QtProtobuf::int64>>();
        if (listValue.isEmpty())
            return true;

        if (fieldFlags.testFlag(QtProtobufPrivate::FieldFlag::NonPacked)) {
            const auto header = encodeHeader(fieldInfo.fieldNumber(),
                                             QtProtobuf::WireTypes::Varint);
            m_result.append(serializeNonPackedList<QtProtobuf::int64>(listValue, header));
        } else {
            m_result.append(encodeHeader(fieldInfo.fieldNumber(),
                                         QtProtobuf::WireTypes::LengthDelimited));
            m_result.append(serializeListType<QtProtobuf::int64>(listValue));
        }
    } else {
        if (!value.canConvert<QtProtobuf::int64>())
            return false;

        if (!ProtobufFieldPresenceChecker::isPresent<QtProtobuf::int64>(value)
            && !isOneofOrOptionalField(fieldInfo.fieldFlags())) {
            return true;
        }

        m_result.append(encodeHeader(fieldInfo.fieldNumber(), QtProtobuf::WireTypes::Varint));
        m_result.append(serializeBasic<QtProtobuf::int64>(value.value<QtProtobuf::int64>()));
    }
    return true;
}

//  from ../qtgrpc/src/protobuf/qprotobufserializer.cpp, line 235, as _ZN23QProtobufSerializerImpl20serializeScalarFieldERK8QVariantRKN17QtProtobufPrivate18QProtobufFieldInfoE
inline bool QProtobufSerializerImpl::serializeScalarField(const QVariant &value,
                                                   const QProtobufFieldInfo &fieldInfo)
{
    const QtProtobufPrivate::FieldFlags flags = fieldInfo.fieldFlags();
    const bool isPacked = flags.testFlag(QtProtobufPrivate::FieldFlag::NonPacked);
    auto basicHandler = findIntegratedTypeHandler(value.metaType(), isPacked);
    // Is not a protobuf scalar value type
    if (!basicHandler)
        return false;

    // Field is empty
    if (!basicHandler->isPresent(value) && !isOneofOrOptionalField(flags))
        return true;

    const QByteArray header = encodeHeader(fieldInfo.fieldNumber(), basicHandler->wireType);
    m_result.append(basicHandler->serializer(value, header));
    return true;
}

//  from ../qtgrpc/src/protobuf/qprotobufserializer.cpp, line 260, as _ZN23QProtobufSerializerImpl24serializeMessageFieldEndEPK16QProtobufMessageRKN17QtProtobufPrivate18QProtobufFieldInfoE
inline void QProtobufSerializerImpl::serializeMessageFieldEnd(const QProtobufMessage *message,
                                                       const QProtobufFieldInfo &fieldInfo)
{
    Q_ASSERT(!m_state.isEmpty());

    serializeUnknownFields(message);

    QByteArray last = m_state.takeLast();
    last.append(encodeHeader(fieldInfo.fieldNumber(), QtProtobuf::WireTypes::LengthDelimited));
    last.append(serializeVarintCommon<uint32_t>(m_result.size()));
    last.append(m_result);
    m_result = std::move(last);
}

//  from ../qtgrpc/src/protobuf/qprotobufserializer.cpp, line 274, as _ZN23QProtobufSerializerImpl12encodeHeaderEiN10QtProtobuf9WireTypesE
inline QByteArray QProtobufSerializerImpl::encodeHeader(int fieldNumber, QtProtobuf::WireTypes wireType)
{
    // Encodes a property field number and its type into output bytes.

    // Header byte
    // Meaning    |  Field number |  Type
    // ---------- | ------------- | --------
    // bit number | 7  6  5  4  3 | 2  1  0

    // fieldNumber: The index of a property in parent object
    // wireType:    Serialization type used for the property with fieldNumber

    // Returns a varint-encoded fieldIndex and wireType
    [[maybe_unused]] static constexpr int32_t MaxFieldNumber =
        std::numeric_limits<uint32_t>::max() >> 3u;
    Q_ASSERT(fieldNumber >= 1 && fieldNumber <= MaxFieldNumber
             && (fieldNumber < 19000 || fieldNumber > 19999));
    uint32_t header = (uint(fieldNumber) << 3u) | uint32_t(wireType);
    return serializeVarintCommon<uint32_t>(header);
}

//  -----------------------------------------------------------------------

//  QProtobufSerializerImpl::QProtobufSerializerImpl(
//      QProtobufSerializerPrivate *parent)
extern "C" Q_DECL_EXPORT
QProtobufSerializerImpl *ritual_ZN23QProtobufSerializerImplC1EP26QProtobufSerializerPrivate(
    QProtobufSerializerPrivate *parent) {
  return new QProtobufSerializerImpl(parent);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QProtobufSerializerImpl, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProtobufSerializerImpl() {
  return new QMetaType(QMetaType::fromType<QProtobufSerializerImpl>());
}
