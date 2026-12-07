//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qcanbusdevice.h, Qt 6.12.0. Changes made here are lost.
#include <QtSerialBus/qcanbusdevice.h>

//  bool operator==(const Filter &a, const Filter &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN13QCanBusDevice6FilterES2_(
    const QCanBusDevice::Filter *a,
    const QCanBusDevice::Filter *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const Filter &a, const Filter &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN13QCanBusDevice6FilterES2_(
    const QCanBusDevice::Filter *a,
    const QCanBusDevice::Filter *b) {
  return operator!=(*a, *b);
}

//  QCanBusDevice::Filter::~Filter()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QCanBusDevice6FilterD1Ev(QCanBusDevice::Filter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCanBusDevice::Filter::Filter()
extern "C" Q_DECL_EXPORT
QCanBusDevice::Filter *ritual_ZN13QCanBusDevice6FilterC1Ev() {
  return new QCanBusDevice::Filter();
}

//  QCanBusDevice::Filter::Filter(const QCanBusDevice::Filter &other)
extern "C" Q_DECL_EXPORT
QCanBusDevice::Filter *ritual_ZN13QCanBusDevice6FilterC1ERKS0_(
    const QCanBusDevice::Filter *other) {
  return new QCanBusDevice::Filter(*other);
}

//  reads the data member QCanBusFrame::FrameId
//      QCanBusDevice::Filter::frameId
extern "C" Q_DECL_EXPORT
QCanBusFrame::FrameId ritual_get_13QCanBusDevice6Filter7frameId(
    QCanBusDevice::Filter *self) {
  return self->frameId;
}

//  writes the data member QCanBusFrame::FrameId
//      QCanBusDevice::Filter::frameId
extern "C" Q_DECL_EXPORT
void ritual_set_13QCanBusDevice6Filter7frameId(
    QCanBusDevice::Filter *self,
    QCanBusFrame::FrameId value) {
  self->frameId = value;
}

//  reads the data member QCanBusFrame::FrameId
//      QCanBusDevice::Filter::frameIdMask
extern "C" Q_DECL_EXPORT
QCanBusFrame::FrameId ritual_get_13QCanBusDevice6Filter11frameIdMask(
    QCanBusDevice::Filter *self) {
  return self->frameIdMask;
}

//  writes the data member QCanBusFrame::FrameId
//      QCanBusDevice::Filter::frameIdMask
extern "C" Q_DECL_EXPORT
void ritual_set_13QCanBusDevice6Filter11frameIdMask(
    QCanBusDevice::Filter *self,
    QCanBusFrame::FrameId value) {
  self->frameIdMask = value;
}

//  reads the data member QCanBusFrame::FrameType QCanBusDevice::Filter::type
extern "C" Q_DECL_EXPORT
QCanBusFrame::FrameType ritual_get_13QCanBusDevice6Filter4type(
    QCanBusDevice::Filter *self) {
  return self->type;
}

//  writes the data member QCanBusFrame::FrameType
//      QCanBusDevice::Filter::type
extern "C" Q_DECL_EXPORT
void ritual_set_13QCanBusDevice6Filter4type(
    QCanBusDevice::Filter *self,
    QCanBusFrame::FrameType value) {
  self->type = value;
}

//  reads the data member FormatFilter QCanBusDevice::Filter::format
extern "C" Q_DECL_EXPORT
QCanBusDevice::Filter::FormatFilter ritual_get_13QCanBusDevice6Filter6format(
    QCanBusDevice::Filter *self) {
  return self->format;
}

//  writes the data member FormatFilter QCanBusDevice::Filter::format
extern "C" Q_DECL_EXPORT
void ritual_set_13QCanBusDevice6Filter6format(
    QCanBusDevice::Filter *self,
    QCanBusDevice::Filter::FormatFilter value) {
  self->format = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanBusDevice::Filter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanBusDevice_Filter() {
  return new QMetaType(QMetaType::fromType<QCanBusDevice::Filter>());
}
