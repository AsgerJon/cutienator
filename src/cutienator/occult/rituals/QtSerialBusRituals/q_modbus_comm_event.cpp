//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/6.12.0/QtSerialBus/private/qmodbuscommevent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSerialBus/QtSerialBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/private/qmodbuscommevent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QModbusCommEvent::QModbusCommEvent(QModbusCommEvent::EventByte byte)
extern "C" Q_DECL_EXPORT
QModbusCommEvent *ritual_ZN16QModbusCommEventC1ENS_9EventByteE(
    QModbusCommEvent::EventByte byte) {
  return new QModbusCommEvent(byte);
}

//  quint8 QModbusCommEvent::operator unsigned char() const
extern "C" Q_DECL_EXPORT
quint8 ritual_ZNK16QModbusCommEventcvhEv(const QModbusCommEvent *self) {
  return self->operator quint8();
}

//  QModbusCommEvent::EventByte QModbusCommEvent::operator
//      QModbusCommEvent::EventByte() const
extern "C" Q_DECL_EXPORT
QModbusCommEvent::EventByte ritual_ZNK16QModbusCommEventcvNS_9EventByteEEv(
    const QModbusCommEvent *self) {
  return self->operator QModbusCommEvent::EventByte();
}

//  QModbusCommEvent &QModbusCommEvent::operator=(QModbusCommEvent::EventByte
//      byte)
extern "C" Q_DECL_EXPORT
QModbusCommEvent *ritual_ZN16QModbusCommEventaSENS_9EventByteE(
    QModbusCommEvent *self,
    QModbusCommEvent::EventByte byte) {
  return &(self->operator=(byte));
}

//  QModbusCommEvent &QModbusCommEvent::operator|=(QModbusCommEvent::SendFlag
//      sf)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QModbusCommEventoRENS_8SendFlagE(
    QModbusCommEvent *self,
    QModbusCommEvent::SendFlag sf) {
  self->operator|=(sf);
}

//  QModbusCommEvent
//      &QModbusCommEvent::operator|=(QModbusCommEvent::ReceiveFlag rf)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QModbusCommEventoRENS_11ReceiveFlagE(
    QModbusCommEvent *self,
    QModbusCommEvent::ReceiveFlag rf) {
  self->operator|=(rf);
}

//  QModbusCommEvent::~QModbusCommEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QModbusCommEventD1Ev(QModbusCommEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QModbusCommEvent::QModbusCommEvent(const QModbusCommEvent &other)
extern "C" Q_DECL_EXPORT
QModbusCommEvent *ritual_ZN16QModbusCommEventC1ERKS_(
    const QModbusCommEvent *other) {
  return new QModbusCommEvent(*other);
}

//  reads the data member quint8 QModbusCommEvent::m_eventByte
extern "C" Q_DECL_EXPORT
quint8 ritual_get_16QModbusCommEvent11m_eventByte(QModbusCommEvent *self) {
  return self->m_eventByte;
}

//  writes the data member quint8 QModbusCommEvent::m_eventByte
extern "C" Q_DECL_EXPORT
void ritual_set_16QModbusCommEvent11m_eventByte(
    QModbusCommEvent *self,
    quint8 value) {
  self->m_eventByte = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QModbusCommEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QModbusCommEvent() {
  return new QMetaType(QMetaType::fromType<QModbusCommEvent>());
}
