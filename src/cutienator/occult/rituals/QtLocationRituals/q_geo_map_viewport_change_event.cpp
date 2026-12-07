//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qdeclarativegeomapitembase_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qdeclarativegeomapitembase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGeoMapViewportChangeEvent::~QGeoMapViewportChangeEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGeoMapViewportChangeEventD1Ev(
    QGeoMapViewportChangeEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtLocation/private/qgeocameradata_p.h>
#include <QtCore/qsize.h>

//  QGeoMapViewportChangeEvent::QGeoMapViewportChangeEvent()
extern "C" Q_DECL_EXPORT
QGeoMapViewportChangeEvent *ritual_ZN26QGeoMapViewportChangeEventC1Ev() {
  return new QGeoMapViewportChangeEvent();
}

//  QGeoMapViewportChangeEvent::QGeoMapViewportChangeEvent(const
//      QGeoMapViewportChangeEvent &other)
extern "C" Q_DECL_EXPORT
QGeoMapViewportChangeEvent *ritual_ZN26QGeoMapViewportChangeEventC1ERKS_(
    const QGeoMapViewportChangeEvent *other) {
  return new QGeoMapViewportChangeEvent(*other);
}

//  reads the data member QGeoCameraData
//      QGeoMapViewportChangeEvent::cameraData
extern "C" Q_DECL_EXPORT
QGeoCameraData *ritual_get_26QGeoMapViewportChangeEvent10cameraData(
    QGeoMapViewportChangeEvent *self) {
  return &self->cameraData;
}

//  writes the data member QGeoCameraData
//      QGeoMapViewportChangeEvent::cameraData
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoMapViewportChangeEvent10cameraData(
    QGeoMapViewportChangeEvent *self,
    const QGeoCameraData *value) {
  self->cameraData = *value;
}

//  reads the data member QSizeF QGeoMapViewportChangeEvent::mapSize
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_26QGeoMapViewportChangeEvent7mapSize(
    QGeoMapViewportChangeEvent *self) {
  return &self->mapSize;
}

//  writes the data member QSizeF QGeoMapViewportChangeEvent::mapSize
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoMapViewportChangeEvent7mapSize(
    QGeoMapViewportChangeEvent *self,
    const QSizeF *value) {
  self->mapSize = *value;
}

//  reads the data member bool QGeoMapViewportChangeEvent::zoomLevelChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_26QGeoMapViewportChangeEvent16zoomLevelChanged(
    QGeoMapViewportChangeEvent *self) {
  return self->zoomLevelChanged;
}

//  writes the data member bool QGeoMapViewportChangeEvent::zoomLevelChanged
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoMapViewportChangeEvent16zoomLevelChanged(
    QGeoMapViewportChangeEvent *self,
    bool value) {
  self->zoomLevelChanged = value;
}

//  reads the data member bool QGeoMapViewportChangeEvent::centerChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_26QGeoMapViewportChangeEvent13centerChanged(
    QGeoMapViewportChangeEvent *self) {
  return self->centerChanged;
}

//  writes the data member bool QGeoMapViewportChangeEvent::centerChanged
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoMapViewportChangeEvent13centerChanged(
    QGeoMapViewportChangeEvent *self,
    bool value) {
  self->centerChanged = value;
}

//  reads the data member bool QGeoMapViewportChangeEvent::mapSizeChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_26QGeoMapViewportChangeEvent14mapSizeChanged(
    QGeoMapViewportChangeEvent *self) {
  return self->mapSizeChanged;
}

//  writes the data member bool QGeoMapViewportChangeEvent::mapSizeChanged
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoMapViewportChangeEvent14mapSizeChanged(
    QGeoMapViewportChangeEvent *self,
    bool value) {
  self->mapSizeChanged = value;
}

//  reads the data member bool QGeoMapViewportChangeEvent::tiltChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_26QGeoMapViewportChangeEvent11tiltChanged(
    QGeoMapViewportChangeEvent *self) {
  return self->tiltChanged;
}

//  writes the data member bool QGeoMapViewportChangeEvent::tiltChanged
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoMapViewportChangeEvent11tiltChanged(
    QGeoMapViewportChangeEvent *self,
    bool value) {
  self->tiltChanged = value;
}

//  reads the data member bool QGeoMapViewportChangeEvent::bearingChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_26QGeoMapViewportChangeEvent14bearingChanged(
    QGeoMapViewportChangeEvent *self) {
  return self->bearingChanged;
}

//  writes the data member bool QGeoMapViewportChangeEvent::bearingChanged
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoMapViewportChangeEvent14bearingChanged(
    QGeoMapViewportChangeEvent *self,
    bool value) {
  self->bearingChanged = value;
}

//  reads the data member bool QGeoMapViewportChangeEvent::rollChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_26QGeoMapViewportChangeEvent11rollChanged(
    QGeoMapViewportChangeEvent *self) {
  return self->rollChanged;
}

//  writes the data member bool QGeoMapViewportChangeEvent::rollChanged
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoMapViewportChangeEvent11rollChanged(
    QGeoMapViewportChangeEvent *self,
    bool value) {
  self->rollChanged = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoMapViewportChangeEvent, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoMapViewportChangeEvent() {
  return new QMetaType(QMetaType::fromType<QGeoMapViewportChangeEvent>());
}
