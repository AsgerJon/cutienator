//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qdmabuftextureimporter_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(linux_dmabuf)
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qdmabuftextureimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtMultimediaPrivate::DmaBufPlane::~DmaBufPlane()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate11DmaBufPlaneD1Ev(
    QtMultimediaPrivate::DmaBufPlane *self) {
  delete self;
}

#endif  // QT_CONFIG(linux_dmabuf)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(linux_dmabuf)

//  QtMultimediaPrivate::DmaBufPlane::DmaBufPlane()
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::DmaBufPlane *ritual_ZN19QtMultimediaPrivate11DmaBufPlaneC1Ev() {
  return new QtMultimediaPrivate::DmaBufPlane();
}

//  QtMultimediaPrivate::DmaBufPlane::DmaBufPlane(const
//      QtMultimediaPrivate::DmaBufPlane &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::DmaBufPlane *ritual_ZN19QtMultimediaPrivate11DmaBufPlaneC1ERKS0_(
    const QtMultimediaPrivate::DmaBufPlane *other) {
  return new QtMultimediaPrivate::DmaBufPlane(*other);
}

//  reads the data member int QtMultimediaPrivate::DmaBufPlane::fd
extern "C" Q_DECL_EXPORT
int ritual_get_19QtMultimediaPrivate11DmaBufPlane2fd(
    QtMultimediaPrivate::DmaBufPlane *self) {
  return self->fd;
}

//  writes the data member int QtMultimediaPrivate::DmaBufPlane::fd
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate11DmaBufPlane2fd(
    QtMultimediaPrivate::DmaBufPlane *self,
    int value) {
  self->fd = value;
}

//  reads the data member uint32_t QtMultimediaPrivate::DmaBufPlane::offset
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_19QtMultimediaPrivate11DmaBufPlane6offset(
    QtMultimediaPrivate::DmaBufPlane *self) {
  return self->offset;
}

//  writes the data member uint32_t QtMultimediaPrivate::DmaBufPlane::offset
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate11DmaBufPlane6offset(
    QtMultimediaPrivate::DmaBufPlane *self,
    uint32_t value) {
  self->offset = value;
}

//  reads the data member uint32_t QtMultimediaPrivate::DmaBufPlane::pitch
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_19QtMultimediaPrivate11DmaBufPlane5pitch(
    QtMultimediaPrivate::DmaBufPlane *self) {
  return self->pitch;
}

//  writes the data member uint32_t QtMultimediaPrivate::DmaBufPlane::pitch
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate11DmaBufPlane5pitch(
    QtMultimediaPrivate::DmaBufPlane *self,
    uint32_t value) {
  self->pitch = value;
}

//  reads the data member DRMFormat
//      QtMultimediaPrivate::DmaBufPlane::drmFormat
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::DRMFormat ritual_get_19QtMultimediaPrivate11DmaBufPlane9drmFormat(
    QtMultimediaPrivate::DmaBufPlane *self) {
  return self->drmFormat;
}

//  writes the data member DRMFormat
//      QtMultimediaPrivate::DmaBufPlane::drmFormat
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate11DmaBufPlane9drmFormat(
    QtMultimediaPrivate::DmaBufPlane *self,
    QtMultimediaPrivate::DRMFormat value) {
  self->drmFormat = value;
}

//  reads the data member uint64_t QtMultimediaPrivate::DmaBufPlane::modifier
extern "C" Q_DECL_EXPORT
unsigned long long ritual_get_19QtMultimediaPrivate11DmaBufPlane8modifier(
    QtMultimediaPrivate::DmaBufPlane *self) {
  return self->modifier;
}

//  writes the data member uint64_t
//      QtMultimediaPrivate::DmaBufPlane::modifier
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate11DmaBufPlane8modifier(
    QtMultimediaPrivate::DmaBufPlane *self,
    unsigned long long value) {
  self->modifier = value;
}

#endif  // QT_CONFIG(linux_dmabuf)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(linux_dmabuf)

//  the QMetaType of QtMultimediaPrivate::DmaBufPlane, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_DmaBufPlane() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::DmaBufPlane>());
}

#endif  // QT_CONFIG(linux_dmabuf)
