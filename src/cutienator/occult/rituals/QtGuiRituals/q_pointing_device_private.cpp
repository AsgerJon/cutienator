//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpointingdevice_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/qpointingdevice.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpointingdevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qeventpoint.h>
#include <cstring>

//  A QPointingDevicePrivate that Python can take functions over in. Every QPointingDevicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQPointingDevicePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQPointingDevicePrivate : public QPointingDevicePrivate {
public:
  using QPointingDevicePrivate::QPointingDevicePrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPointingDevicePrivateCall0 cuteCall = reinterpret_cast<CuteQPointingDevicePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QPointingDevice *QPointingDevicePrivate::q_func()
extern "C" Q_DECL_EXPORT
QPointingDevice *ritual_ZN22QPointingDevicePrivate6q_funcEv(
    QPointingDevicePrivate *self) {
  return self->q_func();
}

//  const QPointingDevice *QPointingDevicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPointingDevice *ritual_ZNK22QPointingDevicePrivate6q_funcEv(
    const QPointingDevicePrivate *self) {
  return self->q_func();
}

//  QPointingDevicePrivate::QPointingDevicePrivate(const QString &name,
//      qint64 id, QInputDevice::DeviceType type,
//      QPointingDevice::PointerType pType, QPointingDevice::Capabilities
//      caps, int maxPoints, int buttonCount, const QString &seatName,
//      QPointingDeviceUniqueId uniqueId)
extern "C" Q_DECL_EXPORT
QPointingDevicePrivate *ritual_ZN22QPointingDevicePrivateC1ERK7QStringxN12QInputDevice10DeviceTypeEN15QPointingDevice11PointerTypeE6QFlagsINS3_10CapabilityEEiiS2_23QPointingDeviceUniqueId(
    const QString *name,
    qint64 id,
    QInputDevice::DeviceType type,
    QPointingDevice::PointerType pType,
    int caps,
    int maxPoints,
    int buttonCount,
    const QString *seatName,
    const QPointingDeviceUniqueId *uniqueId) {
  return new CuteQPointingDevicePrivate(
      *name,
      id,
      type,
      pType,
      QFlags<QInputDevice::Capability>::fromInt(caps),
      maxPoints,
      buttonCount,
      *seatName,
      *uniqueId);
}

//  QPointingDevicePrivate::~QPointingDevicePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPointingDevicePrivateD1Ev(QPointingDevicePrivate *self) {
  delete self;
}

//  void QPointingDevicePrivate::sendTouchCancelEvent(QTouchEvent
//      *cancelEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPointingDevicePrivate20sendTouchCancelEventEP11QTouchEvent(
    QPointingDevicePrivate *self,
    QTouchEvent *cancelEvent) {
  self->sendTouchCancelEvent(cancelEvent);
}

//  EventPointData *QPointingDevicePrivate::queryPointById(int id) const
extern "C" Q_DECL_EXPORT
QPointingDevicePrivate::EventPointData *ritual_ZNK22QPointingDevicePrivate14queryPointByIdEi(
    const QPointingDevicePrivate *self,
    int id) {
  return self->queryPointById(id);
}

//  EventPointData *QPointingDevicePrivate::pointById(int id) const
extern "C" Q_DECL_EXPORT
QPointingDevicePrivate::EventPointData *ritual_ZNK22QPointingDevicePrivate9pointByIdEi(
    const QPointingDevicePrivate *self,
    int id) {
  return self->pointById(id);
}

//  void QPointingDevicePrivate::removePointById(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPointingDevicePrivate15removePointByIdEi(
    QPointingDevicePrivate *self,
    int id) {
  self->removePointById(id);
}

//  QObject *QPointingDevicePrivate::firstActiveTarget() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK22QPointingDevicePrivate17firstActiveTargetEv(
    const QPointingDevicePrivate *self) {
  return self->firstActiveTarget();
}

//  QWindow *QPointingDevicePrivate::firstActiveWindow() const
extern "C" Q_DECL_EXPORT
QWindow *ritual_ZNK22QPointingDevicePrivate17firstActiveWindowEv(
    const QPointingDevicePrivate *self) {
  return self->firstActiveWindow();
}

//  QObject *QPointingDevicePrivate::firstPointExclusiveGrabber() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK22QPointingDevicePrivate26firstPointExclusiveGrabberEv(
    const QPointingDevicePrivate *self) {
  return self->firstPointExclusiveGrabber();
}

//  void QPointingDevicePrivate::setExclusiveGrabber(const QPointerEvent
//      *event, const QEventPoint &point, QObject *exclusiveGrabber)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPointingDevicePrivate19setExclusiveGrabberEPK13QPointerEventRK11QEventPointP7QObject(
    QPointingDevicePrivate *self,
    const QPointerEvent *event,
    const QEventPoint *point,
    QObject *exclusiveGrabber) {
  self->setExclusiveGrabber(event, *point, exclusiveGrabber);
}

//  bool QPointingDevicePrivate::removeExclusiveGrabber(const QPointerEvent
//      *event, const QObject *grabber)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QPointingDevicePrivate22removeExclusiveGrabberEPK13QPointerEventPK7QObject(
    QPointingDevicePrivate *self,
    const QPointerEvent *event,
    const QObject *grabber) {
  return self->removeExclusiveGrabber(event, grabber);
}

//  bool QPointingDevicePrivate::addPassiveGrabber(const QPointerEvent
//      *event, const QEventPoint &point, QObject *grabber)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QPointingDevicePrivate17addPassiveGrabberEPK13QPointerEventRK11QEventPointP7QObject(
    QPointingDevicePrivate *self,
    const QPointerEvent *event,
    const QEventPoint *point,
    QObject *grabber) {
  return self->addPassiveGrabber(event, *point, grabber);
}

//  bool QPointingDevicePrivate::setPassiveGrabberContext(EventPointData
//      *epd, QObject *grabber, QObject *context)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QPointingDevicePrivate24setPassiveGrabberContextEPNS_14EventPointDataEP7QObjectS3_(
    QPointingDevicePrivate::EventPointData *epd,
    QObject *grabber,
    QObject *context) {
  return QPointingDevicePrivate::setPassiveGrabberContext(
      epd,
      grabber,
      context);
}

//  bool QPointingDevicePrivate::removePassiveGrabber(const QPointerEvent
//      *event, const QEventPoint &point, QObject *grabber)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QPointingDevicePrivate20removePassiveGrabberEPK13QPointerEventRK11QEventPointP7QObject(
    QPointingDevicePrivate *self,
    const QPointerEvent *event,
    const QEventPoint *point,
    QObject *grabber) {
  return self->removePassiveGrabber(event, *point, grabber);
}

//  void QPointingDevicePrivate::clearPassiveGrabbers(const QPointerEvent
//      *event, const QEventPoint &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPointingDevicePrivate20clearPassiveGrabbersEPK13QPointerEventRK11QEventPoint(
    QPointingDevicePrivate *self,
    const QPointerEvent *event,
    const QEventPoint *point) {
  self->clearPassiveGrabbers(event, *point);
}

//  void QPointingDevicePrivate::removeGrabber(QObject *grabber, bool cancel)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPointingDevicePrivate13removeGrabberEP7QObjectb(
    QPointingDevicePrivate *self,
    QObject *grabber,
    bool cancel) {
  self->removeGrabber(grabber, cancel);
}

//  QPointingDevicePrivate *QPointingDevicePrivate::get(QPointingDevice *q)
extern "C" Q_DECL_EXPORT
QPointingDevicePrivate *ritual_ZN22QPointingDevicePrivate3getEP15QPointingDevice(
    QPointingDevice *q) {
  return QPointingDevicePrivate::get(q);
}

//  const QPointingDevicePrivate *QPointingDevicePrivate::get(const
//      QPointingDevice *q)
extern "C" Q_DECL_EXPORT
const QPointingDevicePrivate *ritual_ZN22QPointingDevicePrivate3getEPK15QPointingDevice(
    const QPointingDevice *q) {
  return QPointingDevicePrivate::get(q);
}

//  const QPointingDevice
//      *QPointingDevicePrivate::tabletDevice(QInputDevice::DeviceType
//      deviceType, QPointingDevice::PointerType pointerType,
//      QPointingDeviceUniqueId uniqueId)
extern "C" Q_DECL_EXPORT
const QPointingDevice *ritual_ZN22QPointingDevicePrivate12tabletDeviceEN12QInputDevice10DeviceTypeEN15QPointingDevice11PointerTypeE23QPointingDeviceUniqueId(
    QInputDevice::DeviceType deviceType,
    QPointingDevice::PointerType pointerType,
    const QPointingDeviceUniqueId *uniqueId) {
  return QPointingDevicePrivate::tabletDevice(
      deviceType,
      pointerType,
      *uniqueId);
}

//  const QPointingDevice
//      *QPointingDevicePrivate::queryTabletDevice(QInputDevice::DeviceType
//      deviceType, QPointingDevice::PointerType pointerType,
//      QPointingDeviceUniqueId uniqueId, QInputDevice::Capabilities
//      capabilities, qint64 systemId)
extern "C" Q_DECL_EXPORT
const QPointingDevice *ritual_ZN22QPointingDevicePrivate17queryTabletDeviceEN12QInputDevice10DeviceTypeEN15QPointingDevice11PointerTypeE23QPointingDeviceUniqueId6QFlagsINS0_10CapabilityEEx(
    QInputDevice::DeviceType deviceType,
    QPointingDevice::PointerType pointerType,
    const QPointingDeviceUniqueId *uniqueId,
    int capabilities,
    qint64 systemId) {
  return QPointingDevicePrivate::queryTabletDevice(
      deviceType,
      pointerType,
      *uniqueId,
      QFlags<QInputDevice::Capability>::fromInt(capabilities),
      systemId);
}

//  const QPointingDevice *QPointingDevicePrivate::pointingDeviceById(qint64
//      systemId)
extern "C" Q_DECL_EXPORT
const QPointingDevice *ritual_ZN22QPointingDevicePrivate18pointingDeviceByIdEx(
    qint64 systemId) {
  return QPointingDevicePrivate::pointingDeviceById(systemId);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPointingDeviceUniqueId
//      QPointingDevicePrivate::uniqueId
extern "C" Q_DECL_EXPORT
QPointingDeviceUniqueId *ritual_get_22QPointingDevicePrivate8uniqueId(
    QPointingDevicePrivate *self) {
  return &self->uniqueId;
}

//  writes the data member QPointingDeviceUniqueId
//      QPointingDevicePrivate::uniqueId
extern "C" Q_DECL_EXPORT
void ritual_set_22QPointingDevicePrivate8uniqueId(
    QPointingDevicePrivate *self,
    const QPointingDeviceUniqueId *value) {
  self->uniqueId = *value;
}

//  reads the data member quint32 QPointingDevicePrivate::toolId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_22QPointingDevicePrivate6toolId(
    QPointingDevicePrivate *self) {
  return self->toolId;
}

//  writes the data member quint32 QPointingDevicePrivate::toolId
extern "C" Q_DECL_EXPORT
void ritual_set_22QPointingDevicePrivate6toolId(
    QPointingDevicePrivate *self,
    quint32 value) {
  self->toolId = value;
}

//  reads the data member qint8 QPointingDevicePrivate::maximumTouchPoints
extern "C" Q_DECL_EXPORT
qint8 ritual_get_22QPointingDevicePrivate18maximumTouchPoints(
    QPointingDevicePrivate *self) {
  return self->maximumTouchPoints;
}

//  writes the data member qint8 QPointingDevicePrivate::maximumTouchPoints
extern "C" Q_DECL_EXPORT
void ritual_set_22QPointingDevicePrivate18maximumTouchPoints(
    QPointingDevicePrivate *self,
    qint8 value) {
  self->maximumTouchPoints = value;
}

//  reads the data member qint8 QPointingDevicePrivate::buttonCount
extern "C" Q_DECL_EXPORT
qint8 ritual_get_22QPointingDevicePrivate11buttonCount(
    QPointingDevicePrivate *self) {
  return self->buttonCount;
}

//  writes the data member qint8 QPointingDevicePrivate::buttonCount
extern "C" Q_DECL_EXPORT
void ritual_set_22QPointingDevicePrivate11buttonCount(
    QPointingDevicePrivate *self,
    qint8 value) {
  self->buttonCount = value;
}

//  reads the data member QPointingDevice::PointerType
//      QPointingDevicePrivate::pointerType
extern "C" Q_DECL_EXPORT
QPointingDevice::PointerType ritual_get_22QPointingDevicePrivate11pointerType(
    QPointingDevicePrivate *self) {
  return self->pointerType;
}

//  writes the data member QPointingDevice::PointerType
//      QPointingDevicePrivate::pointerType
extern "C" Q_DECL_EXPORT
void ritual_set_22QPointingDevicePrivate11pointerType(
    QPointingDevicePrivate *self,
    QPointingDevice::PointerType value) {
  self->pointerType = value;
}

//  reads the data member bool QPointingDevicePrivate::toolProximity
extern "C" Q_DECL_EXPORT
bool ritual_get_22QPointingDevicePrivate13toolProximity(
    QPointingDevicePrivate *self) {
  return self->toolProximity;
}

//  writes the data member bool QPointingDevicePrivate::toolProximity
extern "C" Q_DECL_EXPORT
void ritual_set_22QPointingDevicePrivate13toolProximity(
    QPointingDevicePrivate *self,
    bool value) {
  self->toolProximity = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQPointingDevicePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPointingDevicePrivate(
    QPointingDevicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPointingDevicePrivate *>(self)->take(key, call);
}

//  the QMetaType of QPointingDevicePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPointingDevicePrivate() {
  return new QMetaType(QMetaType::fromType<QPointingDevicePrivate>());
}
