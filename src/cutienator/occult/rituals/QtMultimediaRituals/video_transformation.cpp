//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qvideotransformation_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qvideotransformation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void VideoTransformation::rotate(QtVideo::Rotation rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN19VideoTransformation6rotateEN7QtVideo8RotationE(
    VideoTransformation *self,
    QtVideo::Rotation rotation) {
  self->rotate(rotation);
}

//  void VideoTransformation::mirrorHorizontally(bool mirror)
extern "C" Q_DECL_EXPORT
void ritual_ZN19VideoTransformation18mirrorHorizontallyEb(
    VideoTransformation *self,
    bool mirror) {
  self->mirrorHorizontally(mirror);
}

//  void VideoTransformation::mirrorVertically(bool mirror)
extern "C" Q_DECL_EXPORT
void ritual_ZN19VideoTransformation16mirrorVerticallyEb(
    VideoTransformation *self,
    bool mirror) {
  self->mirrorVertically(mirror);
}

//  int VideoTransformation::rotationIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19VideoTransformation13rotationIndexEv(
    const VideoTransformation *self) {
  return self->rotationIndex();
}

//  void VideoTransformation::appendRotation(quint32 angle)
extern "C" Q_DECL_EXPORT
void ritual_ZN19VideoTransformation14appendRotationEj(
    VideoTransformation *self,
    quint32 angle) {
  self->appendRotation(angle);
}

//  VideoTransformation::~VideoTransformation()
extern "C" Q_DECL_EXPORT
void ritual_ZN19VideoTransformationD1Ev(VideoTransformation *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  VideoTransformation::VideoTransformation()
extern "C" Q_DECL_EXPORT
VideoTransformation *ritual_ZN19VideoTransformationC1Ev() {
  return new VideoTransformation();
}

//  VideoTransformation::VideoTransformation(const VideoTransformation
//      &other)
extern "C" Q_DECL_EXPORT
VideoTransformation *ritual_ZN19VideoTransformationC1ERKS_(
    const VideoTransformation *other) {
  return new VideoTransformation(*other);
}

//  reads the data member QtVideo::Rotation VideoTransformation::rotation
extern "C" Q_DECL_EXPORT
QtVideo::Rotation ritual_get_19VideoTransformation8rotation(
    VideoTransformation *self) {
  return self->rotation;
}

//  writes the data member QtVideo::Rotation VideoTransformation::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_19VideoTransformation8rotation(
    VideoTransformation *self,
    QtVideo::Rotation value) {
  self->rotation = value;
}

//  reads the data member bool
//      VideoTransformation::mirroredHorizontallyAfterRotation
extern "C" Q_DECL_EXPORT
bool ritual_get_19VideoTransformation33mirroredHorizontallyAfterRotation(
    VideoTransformation *self) {
  return self->mirroredHorizontallyAfterRotation;
}

//  writes the data member bool
//      VideoTransformation::mirroredHorizontallyAfterRotation
extern "C" Q_DECL_EXPORT
void ritual_set_19VideoTransformation33mirroredHorizontallyAfterRotation(
    VideoTransformation *self,
    bool value) {
  self->mirroredHorizontallyAfterRotation = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of VideoTransformation, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_VideoTransformation() {
  return new QMetaType(QMetaType::fromType<VideoTransformation>());
}
