//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qcameradevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qcameradevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qcameradevice.h>

//  const QCameraDevicePrivate *QCameraDevicePrivate::handle(const
//      QCameraDevice &device)
extern "C" Q_DECL_EXPORT
const QCameraDevicePrivate *ritual_ZN20QCameraDevicePrivate6handleERK13QCameraDevice(
    const QCameraDevice *device) {
  return QCameraDevicePrivate::handle(*device);
}

//  QCameraDevicePrivate *QCameraDevicePrivate::handle(QCameraDevice &device)
extern "C" Q_DECL_EXPORT
QCameraDevicePrivate *ritual_ZN20QCameraDevicePrivate6handleER13QCameraDevice(
    QCameraDevice *device) {
  return QCameraDevicePrivate::handle(*device);
}

//  bool QCameraDevicePrivate::operator==(const QCameraDevicePrivate &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QCameraDevicePrivateeqERKS_(
    const QCameraDevicePrivate *self,
    const QCameraDevicePrivate *other) {
  return self->operator==(*other);
}

//  QCameraDevice QCameraDevicePrivate::create()
extern "C" Q_DECL_EXPORT
QCameraDevice *ritual_ZN20QCameraDevicePrivate6createEv(
    QCameraDevicePrivate *self) {
  return new QCameraDevice(self->create());
}

//  QCameraDevicePrivate::~QCameraDevicePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCameraDevicePrivateD1Ev(QCameraDevicePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  QCameraDevicePrivate::QCameraDevicePrivate()
extern "C" Q_DECL_EXPORT
QCameraDevicePrivate *ritual_ZN20QCameraDevicePrivateC1Ev() {
  return new QCameraDevicePrivate();
}

//  QCameraDevicePrivate::QCameraDevicePrivate(const QCameraDevicePrivate
//      &other)
extern "C" Q_DECL_EXPORT
QCameraDevicePrivate *ritual_ZN20QCameraDevicePrivateC1ERKS_(
    const QCameraDevicePrivate *other) {
  return new QCameraDevicePrivate(*other);
}

//  reads the data member QByteArray QCameraDevicePrivate::id
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QCameraDevicePrivate2id(
    QCameraDevicePrivate *self) {
  return &self->id;
}

//  writes the data member QByteArray QCameraDevicePrivate::id
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraDevicePrivate2id(
    QCameraDevicePrivate *self,
    const QByteArray *value) {
  self->id = *value;
}

//  reads the data member QString QCameraDevicePrivate::description
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QCameraDevicePrivate11description(
    QCameraDevicePrivate *self) {
  return new QString(self->description);
}

//  writes the data member QString QCameraDevicePrivate::description
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraDevicePrivate11description(
    QCameraDevicePrivate *self,
    const QString *value) {
  self->description = *value;
}

//  reads the data member bool QCameraDevicePrivate::isDefault
extern "C" Q_DECL_EXPORT
bool ritual_get_20QCameraDevicePrivate9isDefault(
    QCameraDevicePrivate *self) {
  return self->isDefault;
}

//  writes the data member bool QCameraDevicePrivate::isDefault
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraDevicePrivate9isDefault(
    QCameraDevicePrivate *self,
    bool value) {
  self->isDefault = value;
}

//  reads the data member QCameraDevice::Position
//      QCameraDevicePrivate::position
extern "C" Q_DECL_EXPORT
QCameraDevice::Position ritual_get_20QCameraDevicePrivate8position(
    QCameraDevicePrivate *self) {
  return self->position;
}

//  writes the data member QCameraDevice::Position
//      QCameraDevicePrivate::position
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraDevicePrivate8position(
    QCameraDevicePrivate *self,
    QCameraDevice::Position value) {
  self->position = value;
}

//  reads the data member int QCameraDevicePrivate::orientation
extern "C" Q_DECL_EXPORT
int ritual_get_20QCameraDevicePrivate11orientation(
    QCameraDevicePrivate *self) {
  return self->orientation;
}

//  writes the data member int QCameraDevicePrivate::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraDevicePrivate11orientation(
    QCameraDevicePrivate *self,
    int value) {
  self->orientation = value;
}

//  reads the data member QList<QSize> QCameraDevicePrivate::photoResolutions
extern "C" Q_DECL_EXPORT
QList<QSize> *ritual_get_20QCameraDevicePrivate16photoResolutions(
    QCameraDevicePrivate *self) {
  return &self->photoResolutions;
}

//  writes the data member QList<QSize>
//      QCameraDevicePrivate::photoResolutions
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraDevicePrivate16photoResolutions(
    QCameraDevicePrivate *self,
    const QList<QSize> *value) {
  self->photoResolutions = *value;
}

//  reads the data member QList<QCameraFormat>
//      QCameraDevicePrivate::videoFormats
extern "C" Q_DECL_EXPORT
QList<QCameraFormat> *ritual_get_20QCameraDevicePrivate12videoFormats(
    QCameraDevicePrivate *self) {
  return &self->videoFormats;
}

//  writes the data member QList<QCameraFormat>
//      QCameraDevicePrivate::videoFormats
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraDevicePrivate12videoFormats(
    QCameraDevicePrivate *self,
    const QList<QCameraFormat> *value) {
  self->videoFormats = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCameraDevicePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCameraDevicePrivate() {
  return new QMetaType(QMetaType::fromType<QCameraDevicePrivate>());
}
