//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectsourceio_p.h,
//  Qt 6.12.0.
//  Edited by hand on 2026-11-26: added are 1 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectsourceio_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qbytearrayview.h>
#include <QtRemoteObjects/private/qremoteobjectcontainers_p.h>
#include <QtRemoteObjects/qremoteobjectpendingcall.h>
#include <QtRemoteObjects/qremoteobjectsource.h>
#include <QtRemoteObjects/private/qremoteobjectsource_p.h>
#include <QtRemoteObjects/private/qremoteobjectpacket_p.h>
#include <QtRemoteObjects/qconnectionfactories.h>
#include <QtRemoteObjects/private/qconnectionfactories_p.h>
#include <cstring>
#include <QtRemoteObjects/private/qremoteobjectsourceio_p.h>
#include <QtRemoteObjects/private/qremoteobjectpacket_p.h>
#include <QtRemoteObjects/private/qremoteobjectsource_p.h>
#include <QtRemoteObjects/private/qremoteobjectnode_p.h>
#include <QtRemoteObjects/qremoteobjectpendingcall.h>
#include <QtRemoteObjects/qtremoteobjectglobal.h>
#include <QtRemoteObjects/private/qconnection_local_backend_p.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qloggingcategory.h>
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
#include <QtRemoteObjects/private/qconnection_local_backend_p.h>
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

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 358, as local:qremoteobjectpacket.cpp:deserializeQVariantList
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline bool deserializeQVariantList(QDataStream &s, QVariantList &l)
{
    // note: optimized version of: QDataStream operator>>(QDataStream& s, QList<T>& l)
    quint32 c;
    s >> c;

    const qsizetype count = static_cast<qsizetype>(c);
    const qsizetype listSize = l.size();
    if (listSize < count)
        l.reserve(count);
    else if (listSize > count)
        l.resize(count);

    for (int i = 0; i < l.size(); ++i)
    {
        if (s.atEnd())
            return false;
        s >> l[i];
    }
    for (auto i = l.size(); i < count; ++i)
    {
        if (s.atEnd())
            return false;
        s >> l.emplace_back();
    }
    return true;
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 1101, as _ZN20QRemoteObjectPackets16DataStreamPacketC1Et
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline DataStreamPacket::DataStreamPacket(quint16 id)
    : QDataStream(&array, QIODevice::WriteOnly), baseAddress(0), size(0)
{
    this->setVersion(QtRemoteObjects::dataStreamVersion);
    this->setByteOrder(QDataStream::LittleEndian);
    *this << quint32(0);
    *this << id;
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsourceio.cpp, line 272, as _ZN21QRemoteObjectSourceIo16handleConnectionEv
inline void QRemoteObjectSourceIo::handleConnection()
{
    qRODebug(this) << "handleConnection" << m_connections;

    QtROServerIoDevice *conn = m_server->nextPendingConnection();
    newConnection(conn);
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsourceio.cpp, line 135, as _ZN21QRemoteObjectSourceIo18onServerDisconnectEP7QObject
inline void QRemoteObjectSourceIo::onServerDisconnect(QObject *conn)
{
    QtROIoDeviceBase *connection = qobject_cast<QtROIoDeviceBase*>(conn);
    m_connections.remove(connection);

    qRODebug(this) << "OnServerDisconnect";

    for (QRemoteObjectRootSource *root : std::as_const(m_sourceRoots))
        root->removeListener(connection);

    const QUrl location = m_registryMapping.value(connection);
    emit serverRemoved(location);
    m_registryMapping.remove(connection);
    connection->close();
    connection->deleteLater();
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsourceio.cpp, line 36, as _ZN21QRemoteObjectSourceIoD0Ev
inline QRemoteObjectSourceIo::~QRemoteObjectSourceIo()
{
    qDeleteAll(m_sourceRoots.values());
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 849, as _ZN20QRemoteObjectPackets16QDataStreamCodec25serializeObjectListPacketERK5QListINS_10ObjectInfoEE
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::serializeObjectListPacket(const ObjectInfoList &objects)
{
    m_packet.setId(ObjectList);
    m_packet << objects;
    m_packet.finishPacket();
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 856, as _ZN20QRemoteObjectPackets16QDataStreamCodec27deserializeObjectListPacketER11QDataStreamR5QListINS_10ObjectInfoEE
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::deserializeObjectListPacket(QDataStream &in, ObjectInfoList &objects)
{
    in >> objects;
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 338, as _ZN20QRemoteObjectPackets16QDataStreamCodec19serializeInitPacketEPK23QRemoteObjectRootSource
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::serializeInitPacket(const QRemoteObjectRootSource *source)
{
    m_packet.setId(InitPacket);
    m_packet << source->name();
    serializeProperties(source);
    m_packet.finishPacket();
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 393, as _ZN20QRemoteObjectPackets16QDataStreamCodec26serializeInitDynamicPacketEPK23QRemoteObjectRootSource
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::serializeInitDynamicPacket(const QRemoteObjectRootSource *source)
{
    m_packet.setId(InitDynamicPacket);
    m_packet << source->name();
    serializeDefinition(m_packet, source);
    serializeProperties(source);
    m_packet.finishPacket();
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 833, as _ZN20QRemoteObjectPackets16QDataStreamCodec29serializePropertyChangePacketEP23QRemoteObjectSourceBasei
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::serializePropertyChangePacket(QRemoteObjectSourceBase *source, int signalIndex)
{
    int internalIndex = source->m_api->propertyRawIndexFromSignal(signalIndex);
    m_packet.setId(PropertyChangePacket);
    m_packet << source->name();
    m_packet << internalIndex;
    serializeProperty(source, internalIndex);
    m_packet.finishPacket();
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 843, as _ZN20QRemoteObjectPackets16QDataStreamCodec31deserializePropertyChangePacketER11QDataStreamRiR8QVariant
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::deserializePropertyChangePacket(QDataStream& in, int &index, QVariant &value)
{
    in >> index;
    in >> value;
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 281, as _ZN20QRemoteObjectPackets16QDataStreamCodec17serializePropertyEPK23QRemoteObjectSourceBasei
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::serializeProperty(const QRemoteObjectSourceBase *source, int internalIndex)
{
    serializeProperty(m_packet, source, internalIndex);
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 861, as _ZN20QRemoteObjectPackets16QDataStreamCodec19serializePingPacketERK7QString
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::serializePingPacket(const QString &name)
{
    m_packet.setId(Ping);
    m_packet << name;
    m_packet.finishPacket();
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 868, as _ZN20QRemoteObjectPackets16QDataStreamCodec19serializePongPacketERK7QString
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::serializePongPacket(const QString &name)
{
    m_packet.setId(Pong);
    m_packet << name;
    m_packet.finishPacket();
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 792, as _ZN20QRemoteObjectPackets16QDataStreamCodec21serializeInvokePacketERK7QStringiiRK5QListI8QVariantEii
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::serializeInvokePacket(const QString &name, int call, int index, const QVariantList &args, int serialId, int propertyIndex)
{
    m_packet.setId(InvokePacket);
    m_packet << name;
    m_packet << call;
    m_packet << index;

    m_packet << quint32(args.size());
    for (const auto &arg : args)
        m_packet << encodeVariant(arg);

    m_packet << serialId;
    m_packet << propertyIndex;
    m_packet.finishPacket();
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 808, as _ZN20QRemoteObjectPackets16QDataStreamCodec23deserializeInvokePacketER11QDataStreamRiS3_R5QListI8QVariantES3_S3_
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::deserializeInvokePacket(QDataStream& in, int &call, int &index, QVariantList &args, int &serialId, int &propertyIndex)
{
    in >> call;
    in >> index;
    const bool success = deserializeQVariantList(in, args);
    Q_ASSERT(success);
    Q_UNUSED(success)
    in >> serialId;
    in >> propertyIndex;
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 819, as _ZN20QRemoteObjectPackets16QDataStreamCodec26serializeInvokeReplyPacketERK7QStringiRK8QVariant
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::serializeInvokeReplyPacket(const QString &name, int ackedSerialId, const QVariant &value)
{
    m_packet.setId(InvokeReplyPacket);
    m_packet << name;
    m_packet << ackedSerialId;
    m_packet << value;
    m_packet.finishPacket();
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 331, as _ZN20QRemoteObjectPackets16QDataStreamCodec24serializeHandshakePacketEv
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::serializeHandshakePacket()
{
    m_packet.setId(Handshake);
    m_packet << QString(protocolVersion);
    m_packet.finishPacket();
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 784, as _ZN20QRemoteObjectPackets16QDataStreamCodec27serializeRemoveObjectPacketERK7QString
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::serializeRemoveObjectPacket(const QString &name)
{
    m_packet.setId(RemoveObject);
    m_packet << name;
    m_packet.finishPacket();
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 771, as _ZN20QRemoteObjectPackets16QDataStreamCodec24serializeAddObjectPacketERK7QStringb
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::serializeAddObjectPacket(const QString &name, bool isDynamic)
{
    m_packet.setId(AddObject);
    m_packet << name;
    m_packet << isDynamic;
    m_packet.finishPacket();
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 779, as _ZN20QRemoteObjectPackets16QDataStreamCodec26deserializeAddObjectPacketER11QDataStreamRb
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::deserializeAddObjectPacket(QDataStream &ds, bool &isDynamic)
{
    ds >> isDynamic;
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 828, as _ZN20QRemoteObjectPackets16QDataStreamCodec28deserializeInvokeReplyPacketER11QDataStreamRiR8QVariant
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void QDataStreamCodec::deserializeInvokeReplyPacket(QDataStream& in, int &ackedSerialId, QVariant &value){
    in >> ackedSerialId;
    in >> value;
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qtremoteobjectglobal.cpp, line 13, as _Z15QT_REMOTEOBJECTv
inline const QLoggingCategory &QT_REMOTEOBJECT()
{
    static const QLoggingCategory category("qt.remoteobjects", QtWarningMsg);
    return category;
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsource.cpp, line 526, as _ZN13DynamicApiMapC1EP7QObjectPK11QMetaObjectRK7QStringS7_
inline DynamicApiMap::DynamicApiMap(QObject *object, const QMetaObject *metaObject, const QString &name, const QString &typeName)
    : m_name(name),
      m_typeName(typeName),
      m_metaObject(metaObject),
      m_cachedMetamethodIndex(-1)
{
    m_enumOffset = metaObject->enumeratorOffset();
    m_enumCount = metaObject->enumeratorCount() - m_enumOffset;

    const int propCount = metaObject->propertyCount();
    const int propOffset = metaObject->propertyOffset();
    m_properties.reserve(propCount-propOffset);
    QSet<int> invalidSignals;
    for (int i = propOffset; i < propCount; ++i) {
        const QMetaProperty property = metaObject->property(i);
        const auto metaType = property.metaType();
        if (metaType.flags().testFlag(QMetaType::PointerToQObject)) {
            auto propertyMeta = metaType.metaObject();
            QObject *child = property.read(object).value<QObject *>();
            const QMetaObject *meta = child ? child->metaObject() : propertyMeta;
            if (!meta) {
                const int notifyIndex = metaObject->property(i).notifySignalIndex();
                if (notifyIndex != -1)
                    invalidSignals << notifyIndex;
                continue;
            }
            if (meta->inherits(&QAbstractItemModel::staticMetaObject)) {
                const QByteArray name = QByteArray::fromRawData(property.name(),
                                                                qsizetype(qstrlen(property.name())));
                const QByteArray infoName = name.toUpper() + QByteArrayLiteral("_ROLES");
                const int infoIndex = metaObject->indexOfClassInfo(infoName.constData());
                QByteArray roleInfo;
                if (infoIndex >= 0) {
                    auto ci = metaObject->classInfo(infoIndex);
                    roleInfo = QByteArray::fromRawData(ci.value(), qsizetype(qstrlen(ci.value())));
                }
                m_models << ModelInfo({qobject_cast<QAbstractItemModel *>(child),
                                       QString::fromLatin1(property.name()),
                                       roleInfo});
            } else {
                QString typeName = QtRemoteObjects::getTypeNameAndMetaobjectFromClassInfo(meta);
                if (typeName.isNull()) {
                    typeName = QString::fromLatin1(meta->className());
                    if (typeName.contains(QLatin1String("QQuick")))
                        typeName.remove(QLatin1String("QQuick"));
                    else if (int index = typeName.indexOf(QLatin1String("_QMLTYPE_")))
                        typeName.truncate(index);
                    // TODO better way to ensure we have consistent typenames between source/replicas?
                    else if (typeName.endsWith(QLatin1String("Source")))
                        typeName.chop(6);
                }

                m_subclasses << new DynamicApiMap(child, meta, QString::fromLatin1(property.name()), typeName);
            }
        }
        m_properties << i;
        const int notifyIndex = metaObject->property(i).notifySignalIndex();
        if (notifyIndex != -1) {
            m_signals << notifyIndex;
            m_propertyAssociatedWithSignal.append(i-propOffset);
            //The starting values of _signals will be the notify signals
            //So if we are processing _signal with index i, api->sourcePropertyIndex(_propertyAssociatedWithSignal.at(i))
            //will be the property that changed.  This is only valid if i < _propertyAssociatedWithSignal.size().
        }
    }
    const int methodCount = metaObject->methodCount();
    const int methodOffset = metaObject->methodOffset();
    for (int i = methodOffset; i < methodCount; ++i) {
        const QMetaMethod mm = metaObject->method(i);
        const QMetaMethod::MethodType m = mm.methodType();
        if (m == QMetaMethod::Signal) {
            if (m_signals.indexOf(i) >= 0)  // Already added as a property notifier
                continue;
            if (invalidSignals.contains(i)) // QObject with no metatype
                continue;
            m_signals << i;
        } else if (m == QMetaMethod::Slot || m == QMetaMethod::Method)
            m_methods << i;
    }

    m_objectSignature = QtPrivate::qtro_classinfo_signature(metaObject);
}

//  from ../qtremoteobjects/src/remoteobjects/qconnection_local_backend.cpp, line 174, as _ZN15LocalServerImpl16setSocketOptionsE6QFlagsIN12QLocalServer12SocketOptionEE
inline void LocalServerImpl::setSocketOptions(QLocalServer::SocketOptions options)
{
    m_server.setSocketOptions(options);
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsourceio.cpp, line 81, as _ZN21QRemoteObjectSourceIo15disableRemotingEP7QObject
inline bool QRemoteObjectSourceIo::disableRemoting(QObject *object)
{
    QRemoteObjectRootSource *source = m_objectToSourceMap.take(object);
    if (!source)
        return false;

    delete source;
    return true;
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsourceio.cpp, line 91, as _ZN21QRemoteObjectSourceIo16setSocketOptionsE6QFlagsIN12QLocalServer12SocketOptionEE
inline void QRemoteObjectSourceIo::setSocketOptions(QLocalServer::SocketOptions options)
{
    if (!m_server.isNull()) {
        LocalServerImpl *server = qobject_cast<LocalServerImpl *>(m_server.get());
        if (server != nullptr) {
            server->setSocketOptions(options);
        } else {
            qROWarning(this)
                    << "Attempting to set socket options to a backend that is non-localserver";
        }
    }
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectsourceio.cpp, line 303, as _ZNK21QRemoteObjectSourceIo13serverAddressEv
inline QUrl QRemoteObjectSourceIo::serverAddress() const
{
    if (m_server)
        return m_server->address();
    return m_address;
}
//  -----------------------------------------------------------------------

//  A QRemoteObjectSourceIo that Python can take functions over in. Every QRemoteObjectSourceIo
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectSourceIoCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRemoteObjectSourceIoCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectSourceIoCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectSourceIoCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectSourceIoCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectSourceIoCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRemoteObjectSourceIoCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQRemoteObjectSourceIo : public QRemoteObjectSourceIo {
public:
  using QRemoteObjectSourceIo::QRemoteObjectSourceIo;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQRemoteObjectSourceIoCall0 call = reinterpret_cast<CuteQRemoteObjectSourceIoCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQRemoteObjectSourceIoCall1 call = reinterpret_cast<CuteQRemoteObjectSourceIoCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQRemoteObjectSourceIoCall2 call = reinterpret_cast<CuteQRemoteObjectSourceIoCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQRemoteObjectSourceIoCall3 call = reinterpret_cast<CuteQRemoteObjectSourceIoCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQRemoteObjectSourceIoCall4 call = reinterpret_cast<CuteQRemoteObjectSourceIoCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQRemoteObjectSourceIoCall5 call = reinterpret_cast<CuteQRemoteObjectSourceIoCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQRemoteObjectSourceIoCall6 call = reinterpret_cast<CuteQRemoteObjectSourceIoCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QRemoteObjectSourceIo::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QRemoteObjectSourceIo::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRemoteObjectSourceIo::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QRemoteObjectSourceIo10metaObjectEv(
    const QRemoteObjectSourceIo *self) {
  return self->metaObject();
}

//  void *QRemoteObjectSourceIo::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QRemoteObjectSourceIo11qt_metacastEPKc(
    QRemoteObjectSourceIo *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRemoteObjectSourceIo::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QRemoteObjectSourceIo11qt_metacallEN11QMetaObject4CallEiPPv(
    QRemoteObjectSourceIo *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QRemoteObjectSourceIo::~QRemoteObjectSourceIo()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectSourceIoD1Ev(QRemoteObjectSourceIo *self) {
  delete self;
}

//  bool QRemoteObjectSourceIo::disableRemoting(QObject *object)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QRemoteObjectSourceIo15disableRemotingEP7QObject(
    QRemoteObjectSourceIo *self,
    QObject *object) {
  return self->disableRemoting(object);
}

//  void QRemoteObjectSourceIo::setSocketOptions(QLocalServer::SocketOptions
//      options)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectSourceIo16setSocketOptionsE6QFlagsIN12QLocalServer12SocketOptionEE(
    QRemoteObjectSourceIo *self,
    int options) {
  self->setSocketOptions(
      QFlags<QLocalServer::SocketOption>::fromInt(options));
}

//  QUrl QRemoteObjectSourceIo::serverAddress() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK21QRemoteObjectSourceIo13serverAddressEv(
    const QRemoteObjectSourceIo *self) {
  return new QUrl(self->serverAddress());
}

//  void QRemoteObjectSourceIo::handleConnection()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectSourceIo16handleConnectionEv(
    QRemoteObjectSourceIo *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QRemoteObjectSourceIo")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "handleConnection()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "handleConnection()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QRemoteObjectSourceIo::onServerDisconnect(QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectSourceIo18onServerDisconnectEP7QObject(
    QRemoteObjectSourceIo *self,
    QObject *obj) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QRemoteObjectSourceIo")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "onServerDisconnect(QObject *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "onServerDisconnect(QObject *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&obj)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QRemoteObjectSourceIo::onServerRead(QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectSourceIo12onServerReadEP7QObject(
    QRemoteObjectSourceIo *self,
    QObject *obj) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QRemoteObjectSourceIo")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "onServerRead(QObject *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "onServerRead(QObject *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&obj)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QRemoteObjectSourceIo::remoteObjectAdded(const
//      QRemoteObjectSourceLocation &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectSourceIo17remoteObjectAddedERKSt4pairI7QString31QRemoteObjectSourceLocationInfoE(
    QRemoteObjectSourceIo *self,
    const QRemoteObjectSourceLocation *a0) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QRemoteObjectSourceIo")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "remoteObjectAdded(const QRemoteObjectSourceLocation &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "remoteObjectAdded(const QRemoteObjectSourceLocation &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(a0)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QRemoteObjectSourceIo::remoteObjectRemoved(const
//      QRemoteObjectSourceLocation &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectSourceIo19remoteObjectRemovedERKSt4pairI7QString31QRemoteObjectSourceLocationInfoE(
    QRemoteObjectSourceIo *self,
    const QRemoteObjectSourceLocation *a0) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QRemoteObjectSourceIo")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "remoteObjectRemoved(const QRemoteObjectSourceLocation &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "remoteObjectRemoved(const QRemoteObjectSourceLocation &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(a0)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QRemoteObjectSourceIo::serverRemoved(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QRemoteObjectSourceIo13serverRemovedERK4QUrl(
    QRemoteObjectSourceIo *self,
    const QUrl *url) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QRemoteObjectSourceIo")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "serverRemoved(const QUrl &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "serverRemoved(const QUrl &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(url)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  a Python function taken by a CuteQRemoteObjectSourceIo, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRemoteObjectSourceIo(
    QRemoteObjectSourceIo *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRemoteObjectSourceIo *>(self)->take(key, call);
}

//  the method list moc wrote for QRemoteObjectSourceIo, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRemoteObjectSourceIo() {
  return &QRemoteObjectSourceIo::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectsource_p.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>

//  reads the data member QMap<QString, QRemoteObjectSourceBase *>
//      QRemoteObjectSourceIo::m_sourceObjects
extern "C" Q_DECL_EXPORT
QMap<QString, QRemoteObjectSourceBase *> *ritual_get_21QRemoteObjectSourceIo15m_sourceObjects(
    QRemoteObjectSourceIo *self) {
  return &self->m_sourceObjects;
}

//  writes the data member QMap<QString, QRemoteObjectSourceBase *>
//      QRemoteObjectSourceIo::m_sourceObjects
extern "C" Q_DECL_EXPORT
void ritual_set_21QRemoteObjectSourceIo15m_sourceObjects(
    QRemoteObjectSourceIo *self,
    const QMap<QString, QRemoteObjectSourceBase *> *value) {
  self->m_sourceObjects = *value;
}

//  reads the data member QMap<QString, QRemoteObjectRootSource *>
//      QRemoteObjectSourceIo::m_sourceRoots
extern "C" Q_DECL_EXPORT
QMap<QString, QRemoteObjectRootSource *> *ritual_get_21QRemoteObjectSourceIo13m_sourceRoots(
    QRemoteObjectSourceIo *self) {
  return &self->m_sourceRoots;
}

//  writes the data member QMap<QString, QRemoteObjectRootSource *>
//      QRemoteObjectSourceIo::m_sourceRoots
extern "C" Q_DECL_EXPORT
void ritual_set_21QRemoteObjectSourceIo13m_sourceRoots(
    QRemoteObjectSourceIo *self,
    const QMap<QString, QRemoteObjectRootSource *> *value) {
  self->m_sourceRoots = *value;
}

//  reads the data member QString QRemoteObjectSourceIo::m_rxName
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QRemoteObjectSourceIo8m_rxName(
    QRemoteObjectSourceIo *self) {
  return new QString(self->m_rxName);
}

//  writes the data member QString QRemoteObjectSourceIo::m_rxName
extern "C" Q_DECL_EXPORT
void ritual_set_21QRemoteObjectSourceIo8m_rxName(
    QRemoteObjectSourceIo *self,
    const QString *value) {
  self->m_rxName = *value;
}

//  reads the data member QVariantList QRemoteObjectSourceIo::m_rxArgs
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_get_21QRemoteObjectSourceIo8m_rxArgs(
    QRemoteObjectSourceIo *self) {
  return &self->m_rxArgs;
}

//  writes the data member QVariantList QRemoteObjectSourceIo::m_rxArgs
extern "C" Q_DECL_EXPORT
void ritual_set_21QRemoteObjectSourceIo8m_rxArgs(
    QRemoteObjectSourceIo *self,
    const QList<QVariant> *value) {
  self->m_rxArgs = *value;
}

//  reads the data member QUrl QRemoteObjectSourceIo::m_address
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_21QRemoteObjectSourceIo9m_address(
    QRemoteObjectSourceIo *self) {
  return &self->m_address;
}

//  writes the data member QUrl QRemoteObjectSourceIo::m_address
extern "C" Q_DECL_EXPORT
void ritual_set_21QRemoteObjectSourceIo9m_address(
    QRemoteObjectSourceIo *self,
    const QUrl *value) {
  self->m_address = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qiodevice.h>
#include <QtCore/qobject.h>

//  reads the data member QHash<QIODevice *, quint32>
//      QRemoteObjectSourceIo::m_readSize
extern "C" Q_DECL_EXPORT
QHash<QIODevice *, unsigned int> *ritual_get_21QRemoteObjectSourceIo10m_readSize(
    QRemoteObjectSourceIo *self) {
  return &self->m_readSize;
}

//  writes the data member QHash<QIODevice *, quint32>
//      QRemoteObjectSourceIo::m_readSize
extern "C" Q_DECL_EXPORT
void ritual_set_21QRemoteObjectSourceIo10m_readSize(
    QRemoteObjectSourceIo *self,
    const QHash<QIODevice *, unsigned int> *value) {
  self->m_readSize = *value;
}

//  reads the data member QSet<QtROIoDeviceBase *>
//      QRemoteObjectSourceIo::m_connections
extern "C" Q_DECL_EXPORT
QSet<QtROIoDeviceBase *> *ritual_get_21QRemoteObjectSourceIo13m_connections(
    QRemoteObjectSourceIo *self) {
  return &self->m_connections;
}

//  writes the data member QSet<QtROIoDeviceBase *>
//      QRemoteObjectSourceIo::m_connections
extern "C" Q_DECL_EXPORT
void ritual_set_21QRemoteObjectSourceIo13m_connections(
    QRemoteObjectSourceIo *self,
    const QSet<QtROIoDeviceBase *> *value) {
  self->m_connections = *value;
}

//  reads the data member QHash<QObject *, QRemoteObjectRootSource *>
//      QRemoteObjectSourceIo::m_objectToSourceMap
extern "C" Q_DECL_EXPORT
QHash<QObject *, QRemoteObjectRootSource *> *ritual_get_21QRemoteObjectSourceIo19m_objectToSourceMap(
    QRemoteObjectSourceIo *self) {
  return &self->m_objectToSourceMap;
}

//  writes the data member QHash<QObject *, QRemoteObjectRootSource *>
//      QRemoteObjectSourceIo::m_objectToSourceMap
extern "C" Q_DECL_EXPORT
void ritual_set_21QRemoteObjectSourceIo19m_objectToSourceMap(
    QRemoteObjectSourceIo *self,
    const QHash<QObject *, QRemoteObjectRootSource *> *value) {
  self->m_objectToSourceMap = *value;
}

//  reads the data member QHash<QtROIoDeviceBase *, QUrl>
//      QRemoteObjectSourceIo::m_registryMapping
extern "C" Q_DECL_EXPORT
QHash<QtROIoDeviceBase *, QUrl> *ritual_get_21QRemoteObjectSourceIo17m_registryMapping(
    QRemoteObjectSourceIo *self) {
  return &self->m_registryMapping;
}

//  writes the data member QHash<QtROIoDeviceBase *, QUrl>
//      QRemoteObjectSourceIo::m_registryMapping
extern "C" Q_DECL_EXPORT
void ritual_set_21QRemoteObjectSourceIo17m_registryMapping(
    QRemoteObjectSourceIo *self,
    const QHash<QtROIoDeviceBase *, QUrl> *value) {
  self->m_registryMapping = *value;
}
