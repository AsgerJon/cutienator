//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectpacket_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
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
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 1110, as _ZN20QRemoteObjectPackets9CodecBase4sendERK4QSetIP16QtROIoDeviceBaseE
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void CodecBase::send(const QSet<QtROIoDeviceBase *> &connections)
{
    const auto bytearray = getPayload();
    for (auto conn : connections)
        conn->write(bytearray);
    reset();
}
}  // namespace QRemoteObjectPackets

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 1126, as _ZN20QRemoteObjectPackets9CodecBase4sendEP16QtROIoDeviceBase
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline void CodecBase::send(QtROIoDeviceBase *connection)
{
    const auto bytearray = getPayload();
    connection->write(bytearray);
    reset();
}
}  // namespace QRemoteObjectPackets
//  -----------------------------------------------------------------------

//  Only a class built on QRemoteObjectPackets::CodecBase may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQRemoteObjectPackets_CodecBase : QRemoteObjectPackets::CodecBase {
  using QRemoteObjectPackets::CodecBase::reset;
};

//  A QRemoteObjectPackets::CodecBase that Python can take functions over in. Every QRemoteObjectPackets::CodecBase
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall0)(const void *, const QList<QRemoteObjectPackets::ObjectInfo> *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall1)(const void *, QDataStream *, QRemoteObjectPackets::ObjectInfoList *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall2)(const void *, const QRemoteObjectRootSource *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall3)(const void *, const QRemoteObjectRootSource *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall4)(const void *, QRemoteObjectSourceBase *, int, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall5)(const void *, QDataStream *, int *, QVariant *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall6)(const void *, const QRemoteObjectSourceBase *, int, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall7)(const void *, const QString *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall8)(const void *, const QString *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall9)(const void *, const QString *, int, int, const QList<QVariant> *, int, int, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall10)(const void *, QDataStream *, int *, int *, QVariantList *, int *, int *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall11)(const void *, const QString *, int, const QVariant *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall12)(const void *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall13)(const void *, const QString *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall14)(const void *, const QString *, bool, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall15)(const void *, QDataStream *, bool *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall16)(const void *, QDataStream *, QVariantList *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall17)(const void *, QDataStream *, int *, QVariant *, int *);
typedef const QByteArray * (*CuteQRemoteObjectPackets_CodecBaseCall18)(const void *, int *);
typedef void (*CuteQRemoteObjectPackets_CodecBaseCall19)(const void *, int *);
class CuteQRemoteObjectPackets_CodecBase : public QRemoteObjectPackets::CodecBase {
public:
  using QRemoteObjectPackets::CodecBase::CodecBase;
  CuteQRemoteObjectPackets_CodecBase(const QRemoteObjectPackets::CodecBase & other) : QRemoteObjectPackets::CodecBase(other) {}
  CuteQRemoteObjectPackets_CodecBase(QRemoteObjectPackets::CodecBase && other) : QRemoteObjectPackets::CodecBase(std::move(other)) {}
  void *taken[20] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase25serializeObjectListPacketERK5QListINS_10ObjectInfoEE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase27deserializeObjectListPacketER11QDataStreamR5QListINS_10ObjectInfoEE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase19serializeInitPacketEPK23QRemoteObjectRootSource")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase26serializeInitDynamicPacketEPK23QRemoteObjectRootSource")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase29serializePropertyChangePacketEP23QRemoteObjectSourceBasei")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase31deserializePropertyChangePacketER11QDataStreamRiR8QVariant")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase17serializePropertyEPK23QRemoteObjectSourceBasei")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase19serializePingPacketERK7QString")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase19serializePongPacketERK7QString")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase21serializeInvokePacketERK7QStringiiRK5QListI8QVariantEii")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase23deserializeInvokePacketER11QDataStreamRiS3_R5QListI8QVariantES3_S3_")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase26serializeInvokeReplyPacketERK7QStringiRK8QVariant")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase24serializeHandshakePacketEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase27serializeRemoveObjectPacketERK7QString")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase24serializeAddObjectPacketERK7QStringb")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase26deserializeAddObjectPacketER11QDataStreamRb")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase21deserializeInitPacketER11QDataStreamR5QListI8QVariantE")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase28deserializeInvokeReplyPacketER11QDataStreamRiR8QVariant")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase10getPayloadEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRemoteObjectPackets9CodecBase5resetEv")) {
      taken[19] = call;
      return true;
    }
    return false;
  }

  //  void QRemoteObjectPackets::CodecBase::serializeObjectListPacket(const
  //      ObjectInfoList &a0)
  void serializeObjectListPacket(
      const QRemoteObjectPackets::ObjectInfoList &a0) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall0 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QRemoteObjectPackets::CodecBase::deserializeObjectListPacket(QDa
  //      taStream &in, ObjectInfoList &a1)
  void deserializeObjectListPacket(
      QDataStream &in,
      QRemoteObjectPackets::ObjectInfoList &a1) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall1 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall1>(taken[1]);
      cuteCall(this, &in, &a1, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QRemoteObjectPackets::CodecBase::serializeInitPacket(const
  //      QRemoteObjectRootSource *a0)
  void serializeInitPacket(const QRemoteObjectRootSource *a0) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall2 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall2>(taken[2]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void
  //      QRemoteObjectPackets::CodecBase::serializeInitDynamicPacket(const
  //      QRemoteObjectRootSource *a0)
  void serializeInitDynamicPacket(
      const QRemoteObjectRootSource *a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall3 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall3>(taken[3]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QRemoteObjectPackets::CodecBase::serializePropertyChangePacket(Q
  //      RemoteObjectSourceBase *source, int signalIndex)
  void serializePropertyChangePacket(
      QRemoteObjectSourceBase *source,
      int signalIndex) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall4 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall4>(taken[4]);
      cuteCall(this, source, signalIndex, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QRemoteObjectPackets::CodecBase::deserializePropertyChangePacket
  //      (QDataStream &in, int &index, QVariant &value)
  void deserializePropertyChangePacket(
      QDataStream &in,
      int &index,
      QVariant &value) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall5 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall5>(taken[5]);
      cuteCall(this, &in, &index, &value, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QRemoteObjectPackets::CodecBase::serializeProperty(const
  //      QRemoteObjectSourceBase *source, int internalIndex)
  void serializeProperty(
      const QRemoteObjectSourceBase *source,
      int internalIndex) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall6 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall6>(taken[6]);
      cuteCall(this, source, internalIndex, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QRemoteObjectPackets::CodecBase::serializePingPacket(const
  //      QString &name)
  void serializePingPacket(const QString &name) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall7 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall7>(taken[7]);
      cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QRemoteObjectPackets::CodecBase::serializePongPacket(const
  //      QString &name)
  void serializePongPacket(const QString &name) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall8 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall8>(taken[8]);
      cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QRemoteObjectPackets::CodecBase::serializeInvokePacket(const
  //      QString &name, int call, int index, const QVariantList &args, int
  //      serialId, int propertyIndex)
  void serializeInvokePacket(
      const QString &name,
      int call,
      int index,
      const QVariantList &args,
      int serialId,
      int propertyIndex) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall9 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall9>(taken[9]);
      cuteCall(this, &name, call, index, &args, serialId, propertyIndex, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void
  //      QRemoteObjectPackets::CodecBase::deserializeInvokePacket(QDataStr
  //      eam &in, int &call, int &index, QVariantList &args, int
  //      &serialId, int &propertyIndex)
  void deserializeInvokePacket(
      QDataStream &in,
      int &call,
      int &index,
      QVariantList &args,
      int &serialId,
      int &propertyIndex) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall10 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall10>(taken[10]);
      cuteCall(this, &in, &call, &index, &args, &serialId, &propertyIndex, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void
  //      QRemoteObjectPackets::CodecBase::serializeInvokeReplyPacket(const
  //      QString &name, int ackedSerialId, const QVariant &value)
  void serializeInvokeReplyPacket(
      const QString &name,
      int ackedSerialId,
      const QVariant &value) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall11 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall11>(taken[11]);
      cuteCall(this, &name, ackedSerialId, &value, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QRemoteObjectPackets::CodecBase::serializeHandshakePacket()
  void serializeHandshakePacket() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall12 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall12>(taken[12]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void
  //      QRemoteObjectPackets::CodecBase::serializeRemoveObjectPacket(cons
  //      t QString &name)
  void serializeRemoveObjectPacket(const QString &name) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall13 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall13>(taken[13]);
      cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QRemoteObjectPackets::CodecBase::serializeAddObjectPacket(const
  //      QString &name, bool isDynamic)
  void serializeAddObjectPacket(
      const QString &name,
      bool isDynamic) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall14 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall14>(taken[14]);
      cuteCall(this, &name, isDynamic, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QRemoteObjectPackets::CodecBase::deserializeAddObjectPacket(QDat
  //      aStream &a0, bool &isDynamic)
  void deserializeAddObjectPacket(
      QDataStream &a0,
      bool &isDynamic) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall15 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall15>(taken[15]);
      cuteCall(this, &a0, &isDynamic, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void
  //      QRemoteObjectPackets::CodecBase::deserializeInitPacket(QDataStrea
  //      m &a0, QVariantList &a1)
  void deserializeInitPacket(QDataStream &a0, QVariantList &a1) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall16 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall16>(taken[16]);
      cuteCall(this, &a0, &a1, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QRemoteObjectPackets::CodecBase::deserializeInvokeReplyPacket(QD
  //      ataStream &in, int &ackedSerialId, QVariant &value)
  void deserializeInvokeReplyPacket(
      QDataStream &in,
      int &ackedSerialId,
      QVariant &value) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall17 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall17>(taken[17]);
      cuteCall(this, &in, &ackedSerialId, &value, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  const QByteArray &QRemoteObjectPackets::CodecBase::getPayload()
  const QByteArray &getPayload() override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall18 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall18>(taken[18]);
      const QByteArray * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return {};
  }

  //  void QRemoteObjectPackets::CodecBase::reset()
  void reset() override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQRemoteObjectPackets_CodecBaseCall19 cuteCall = reinterpret_cast<CuteQRemoteObjectPackets_CodecBaseCall19>(taken[19]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QRemoteObjectPackets::CodecBase::reset();
  }
};

//  CodecBase &QRemoteObjectPackets::CodecBase::operator=(const CodecBase
//      &a0)
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::CodecBase *ritual_ZN20QRemoteObjectPackets9CodecBaseaSERKS0_(
    QRemoteObjectPackets::CodecBase *self,
    const QRemoteObjectPackets::CodecBase *a0) {
  return &(self->operator=(*a0));
}

//  CodecBase &QRemoteObjectPackets::CodecBase::operator=(CodecBase &&a0)
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::CodecBase *ritual_ZN20QRemoteObjectPackets9CodecBaseaSEOS0_(
    QRemoteObjectPackets::CodecBase *self,
    QRemoteObjectPackets::CodecBase *a0) {
  return &(self->operator=(std::move(*a0)));
}

//  QRemoteObjectPackets::CodecBase::~CodecBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBaseD1Ev(
    QRemoteObjectPackets::CodecBase *self) {
  delete self;
}

//  void QRemoteObjectPackets::CodecBase::serializeObjectListPacket(const
//      ObjectInfoList &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase25serializeObjectListPacketERK5QListINS_10ObjectInfoEE(
    QRemoteObjectPackets::CodecBase *self,
    const QRemoteObjectPackets::ObjectInfoList *a0) {
  self->serializeObjectListPacket(*a0);
}

//  void
//      QRemoteObjectPackets::CodecBase::deserializeObjectListPacket(QDataStr
//      eam &in, ObjectInfoList &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase27deserializeObjectListPacketER11QDataStreamR5QListINS_10ObjectInfoEE(
    QRemoteObjectPackets::CodecBase *self,
    QDataStream *in,
    QRemoteObjectPackets::ObjectInfoList *a1) {
  self->deserializeObjectListPacket(*in, *a1);
}

//  void QRemoteObjectPackets::CodecBase::serializeInitPacket(const
//      QRemoteObjectRootSource *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase19serializeInitPacketEPK23QRemoteObjectRootSource(
    QRemoteObjectPackets::CodecBase *self,
    const QRemoteObjectRootSource *a0) {
  self->serializeInitPacket(a0);
}

//  void QRemoteObjectPackets::CodecBase::serializeInitDynamicPacket(const
//      QRemoteObjectRootSource *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase26serializeInitDynamicPacketEPK23QRemoteObjectRootSource(
    QRemoteObjectPackets::CodecBase *self,
    const QRemoteObjectRootSource *a0) {
  self->serializeInitDynamicPacket(a0);
}

//  void QRemoteObjectPackets::CodecBase::serializePropertyChangePacket(QRemo
//      teObjectSourceBase *source, int signalIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase29serializePropertyChangePacketEP23QRemoteObjectSourceBasei(
    QRemoteObjectPackets::CodecBase *self,
    QRemoteObjectSourceBase *source,
    int signalIndex) {
  self->serializePropertyChangePacket(source, signalIndex);
}

//  void QRemoteObjectPackets::CodecBase::deserializePropertyChangePacket(QDa
//      taStream &in, int &index, QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase31deserializePropertyChangePacketER11QDataStreamRiR8QVariant(
    QRemoteObjectPackets::CodecBase *self,
    QDataStream *in,
    int *index,
    QVariant *value) {
  self->deserializePropertyChangePacket(*in, *index, *value);
}

//  void QRemoteObjectPackets::CodecBase::serializeProperty(const
//      QRemoteObjectSourceBase *source, int internalIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase17serializePropertyEPK23QRemoteObjectSourceBasei(
    QRemoteObjectPackets::CodecBase *self,
    const QRemoteObjectSourceBase *source,
    int internalIndex) {
  self->serializeProperty(source, internalIndex);
}

//  void QRemoteObjectPackets::CodecBase::serializePingPacket(const QString
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase19serializePingPacketERK7QString(
    QRemoteObjectPackets::CodecBase *self,
    const QString *name) {
  self->serializePingPacket(*name);
}

//  void QRemoteObjectPackets::CodecBase::serializePongPacket(const QString
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase19serializePongPacketERK7QString(
    QRemoteObjectPackets::CodecBase *self,
    const QString *name) {
  self->serializePongPacket(*name);
}

//  void QRemoteObjectPackets::CodecBase::serializeInvokePacket(const QString
//      &name, int call, int index, const QVariantList &args, int serialId,
//      int propertyIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase21serializeInvokePacketERK7QStringiiRK5QListI8QVariantEii(
    QRemoteObjectPackets::CodecBase *self,
    const QString *name,
    int call,
    int index,
    const QList<QVariant> *args,
    int serialId,
    int propertyIndex) {
  self->serializeInvokePacket(
      *name,
      call,
      index,
      *args,
      serialId,
      propertyIndex);
}

//  void QRemoteObjectPackets::CodecBase::deserializeInvokePacket(QDataStream
//      &in, int &call, int &index, QVariantList &args, int &serialId, int
//      &propertyIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase23deserializeInvokePacketER11QDataStreamRiS3_R5QListI8QVariantES3_S3_(
    QRemoteObjectPackets::CodecBase *self,
    QDataStream *in,
    int *call,
    int *index,
    QVariantList *args,
    int *serialId,
    int *propertyIndex) {
  self->deserializeInvokePacket(
      *in,
      *call,
      *index,
      *args,
      *serialId,
      *propertyIndex);
}

//  void QRemoteObjectPackets::CodecBase::serializeInvokeReplyPacket(const
//      QString &name, int ackedSerialId, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase26serializeInvokeReplyPacketERK7QStringiRK8QVariant(
    QRemoteObjectPackets::CodecBase *self,
    const QString *name,
    int ackedSerialId,
    const QVariant *value) {
  self->serializeInvokeReplyPacket(*name, ackedSerialId, *value);
}

//  void QRemoteObjectPackets::CodecBase::serializeHandshakePacket()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase24serializeHandshakePacketEv(
    QRemoteObjectPackets::CodecBase *self) {
  self->serializeHandshakePacket();
}

//  void QRemoteObjectPackets::CodecBase::serializeRemoveObjectPacket(const
//      QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase27serializeRemoveObjectPacketERK7QString(
    QRemoteObjectPackets::CodecBase *self,
    const QString *name) {
  self->serializeRemoveObjectPacket(*name);
}

//  void QRemoteObjectPackets::CodecBase::serializeAddObjectPacket(const
//      QString &name, bool isDynamic)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase24serializeAddObjectPacketERK7QStringb(
    QRemoteObjectPackets::CodecBase *self,
    const QString *name,
    bool isDynamic) {
  self->serializeAddObjectPacket(*name, isDynamic);
}

//  void
//      QRemoteObjectPackets::CodecBase::deserializeAddObjectPacket(QDataStre
//      am &a0, bool &isDynamic)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase26deserializeAddObjectPacketER11QDataStreamRb(
    QRemoteObjectPackets::CodecBase *self,
    QDataStream *a0,
    bool *isDynamic) {
  self->deserializeAddObjectPacket(*a0, *isDynamic);
}

//  void QRemoteObjectPackets::CodecBase::deserializeInitPacket(QDataStream
//      &a0, QVariantList &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase21deserializeInitPacketER11QDataStreamR5QListI8QVariantE(
    QRemoteObjectPackets::CodecBase *self,
    QDataStream *a0,
    QVariantList *a1) {
  self->deserializeInitPacket(*a0, *a1);
}

//  void
//      QRemoteObjectPackets::CodecBase::deserializeInvokeReplyPacket(QDataSt
//      ream &in, int &ackedSerialId, QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase28deserializeInvokeReplyPacketER11QDataStreamRiR8QVariant(
    QRemoteObjectPackets::CodecBase *self,
    QDataStream *in,
    int *ackedSerialId,
    QVariant *value) {
  self->deserializeInvokeReplyPacket(*in, *ackedSerialId, *value);
}

//  void QRemoteObjectPackets::CodecBase::send(const QSet<QtROIoDeviceBase *>
//      &connections)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase4sendERK4QSetIP16QtROIoDeviceBaseE(
    QRemoteObjectPackets::CodecBase *self,
    const QSet<QtROIoDeviceBase *> *connections) {
  self->send(*connections);
}

//  void QRemoteObjectPackets::CodecBase::send(QtROIoDeviceBase *connection)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase4sendEP16QtROIoDeviceBase(
    QRemoteObjectPackets::CodecBase *self,
    QtROIoDeviceBase *connection) {
  self->send(connection);
}

//  const QByteArray &QRemoteObjectPackets::CodecBase::getPayload()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN20QRemoteObjectPackets9CodecBase10getPayloadEv(
    QRemoteObjectPackets::CodecBase *self) {
  return new QByteArray(self->getPayload());
}

//  void QRemoteObjectPackets::CodecBase::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets9CodecBase5resetEv(
    QRemoteObjectPackets::CodecBase *self) {
  self->reset();
}

//  a Python function taken by a CuteQRemoteObjectPackets_CodecBase, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRemoteObjectPackets_CodecBase(
    QRemoteObjectPackets::CodecBase *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRemoteObjectPackets_CodecBase *>(self)->take(key, call);
}

//  void QRemoteObjectPackets::CodecBase::reset()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QRemoteObjectPackets9CodecBase5resetEv(
    QRemoteObjectPackets::CodecBase *self) {
  static_cast<OwnQRemoteObjectPackets_CodecBase *>(self)->OwnQRemoteObjectPackets_CodecBase::reset();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QRemoteObjectPackets::CodecBase::CodecBase()
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::CodecBase *ritual_ZN20QRemoteObjectPackets9CodecBaseC1Ev() {
  return new CuteQRemoteObjectPackets_CodecBase();
}

//  QRemoteObjectPackets::CodecBase::CodecBase(const CodecBase &a0)
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::CodecBase *ritual_ZN20QRemoteObjectPackets9CodecBaseC1ERKS0_(
    const QRemoteObjectPackets::CodecBase *a0) {
  return new CuteQRemoteObjectPackets_CodecBase(*a0);
}

//  QRemoteObjectPackets::CodecBase::CodecBase(CodecBase &&a0)
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::CodecBase *ritual_ZN20QRemoteObjectPackets9CodecBaseC1EOS0_(
    QRemoteObjectPackets::CodecBase *a0) {
  return new CuteQRemoteObjectPackets_CodecBase(std::move(*a0));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectPackets::CodecBase, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectPackets_CodecBase() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectPackets::CodecBase>());
}
