//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/qkeyframe.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DAnimation/qkeyframe.h>
#include <QtGui/qvectornd.h>

//  Qt3DAnimation::QKeyFrame::QKeyFrame()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyFrame *ritual_ZN13Qt3DAnimation9QKeyFrameC1Ev() {
  return new Qt3DAnimation::QKeyFrame();
}

//  Qt3DAnimation::QKeyFrame::QKeyFrame(QVector2D coords)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyFrame *ritual_ZN13Qt3DAnimation9QKeyFrameC1E9QVector2D(
    const QVector2D *coords) {
  return new Qt3DAnimation::QKeyFrame(*coords);
}

//  Qt3DAnimation::QKeyFrame::QKeyFrame(QVector2D coords, QVector2D lh,
//      QVector2D rh)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyFrame *ritual_ZN13Qt3DAnimation9QKeyFrameC1E9QVector2DS1_S1_(
    const QVector2D *coords,
    const QVector2D *lh,
    const QVector2D *rh) {
  return new Qt3DAnimation::QKeyFrame(*coords, *lh, *rh);
}

//  void Qt3DAnimation::QKeyFrame::setCoordinates(QVector2D coords)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9QKeyFrame14setCoordinatesE9QVector2D(
    Qt3DAnimation::QKeyFrame *self,
    const QVector2D *coords) {
  self->setCoordinates(*coords);
}

//  QVector2D Qt3DAnimation::QKeyFrame::coordinates() const
extern "C" Q_DECL_EXPORT
QVector2D *ritual_ZNK13Qt3DAnimation9QKeyFrame11coordinatesEv(
    const Qt3DAnimation::QKeyFrame *self) {
  return new QVector2D(self->coordinates());
}

//  void Qt3DAnimation::QKeyFrame::setLeftControlPoint(QVector2D lh)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9QKeyFrame19setLeftControlPointE9QVector2D(
    Qt3DAnimation::QKeyFrame *self,
    const QVector2D *lh) {
  self->setLeftControlPoint(*lh);
}

//  QVector2D Qt3DAnimation::QKeyFrame::leftControlPoint() const
extern "C" Q_DECL_EXPORT
QVector2D *ritual_ZNK13Qt3DAnimation9QKeyFrame16leftControlPointEv(
    const Qt3DAnimation::QKeyFrame *self) {
  return new QVector2D(self->leftControlPoint());
}

//  void Qt3DAnimation::QKeyFrame::setRightControlPoint(QVector2D rh)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9QKeyFrame20setRightControlPointE9QVector2D(
    Qt3DAnimation::QKeyFrame *self,
    const QVector2D *rh) {
  self->setRightControlPoint(*rh);
}

//  QVector2D Qt3DAnimation::QKeyFrame::rightControlPoint() const
extern "C" Q_DECL_EXPORT
QVector2D *ritual_ZNK13Qt3DAnimation9QKeyFrame17rightControlPointEv(
    const Qt3DAnimation::QKeyFrame *self) {
  return new QVector2D(self->rightControlPoint());
}

//  void Qt3DAnimation::QKeyFrame::setInterpolationType(InterpolationType
//      interp)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9QKeyFrame20setInterpolationTypeENS0_17InterpolationTypeE(
    Qt3DAnimation::QKeyFrame *self,
    Qt3DAnimation::QKeyFrame::InterpolationType interp) {
  self->setInterpolationType(interp);
}

//  InterpolationType Qt3DAnimation::QKeyFrame::interpolationType() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyFrame::InterpolationType ritual_ZNK13Qt3DAnimation9QKeyFrame17interpolationTypeEv(
    const Qt3DAnimation::QKeyFrame *self) {
  return self->interpolationType();
}

//  bool operator==(const QKeyFrame &a0, const QKeyFrame &a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13Qt3DAnimationeqERKNS_9QKeyFrameES2_(
    const Qt3DAnimation::QKeyFrame *a0,
    const Qt3DAnimation::QKeyFrame *a1) {
  return operator==(*a0, *a1);
}

//  bool operator!=(const QKeyFrame &a0, const QKeyFrame &a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13Qt3DAnimationneERKNS_9QKeyFrameES2_(
    const Qt3DAnimation::QKeyFrame *a0,
    const Qt3DAnimation::QKeyFrame *a1) {
  return operator!=(*a0, *a1);
}

//  Qt3DAnimation::QKeyFrame::~QKeyFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9QKeyFrameD1Ev(Qt3DAnimation::QKeyFrame *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DAnimation::QKeyFrame::QKeyFrame(const Qt3DAnimation::QKeyFrame
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyFrame *ritual_ZN13Qt3DAnimation9QKeyFrameC1ERKS0_(
    const Qt3DAnimation::QKeyFrame *other) {
  return new Qt3DAnimation::QKeyFrame(*other);
}

//  reads the data member QVector2D Qt3DAnimation::QKeyFrame::m_coordinates
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_13Qt3DAnimation9QKeyFrame13m_coordinates(
    Qt3DAnimation::QKeyFrame *self) {
  return &self->m_coordinates;
}

//  writes the data member QVector2D Qt3DAnimation::QKeyFrame::m_coordinates
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9QKeyFrame13m_coordinates(
    Qt3DAnimation::QKeyFrame *self,
    const QVector2D *value) {
  self->m_coordinates = *value;
}

//  reads the data member QVector2D
//      Qt3DAnimation::QKeyFrame::m_leftControlPoint
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_13Qt3DAnimation9QKeyFrame18m_leftControlPoint(
    Qt3DAnimation::QKeyFrame *self) {
  return &self->m_leftControlPoint;
}

//  writes the data member QVector2D
//      Qt3DAnimation::QKeyFrame::m_leftControlPoint
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9QKeyFrame18m_leftControlPoint(
    Qt3DAnimation::QKeyFrame *self,
    const QVector2D *value) {
  self->m_leftControlPoint = *value;
}

//  reads the data member QVector2D
//      Qt3DAnimation::QKeyFrame::m_rightControlPoint
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_13Qt3DAnimation9QKeyFrame19m_rightControlPoint(
    Qt3DAnimation::QKeyFrame *self) {
  return &self->m_rightControlPoint;
}

//  writes the data member QVector2D
//      Qt3DAnimation::QKeyFrame::m_rightControlPoint
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9QKeyFrame19m_rightControlPoint(
    Qt3DAnimation::QKeyFrame *self,
    const QVector2D *value) {
  self->m_rightControlPoint = *value;
}

//  reads the data member InterpolationType
//      Qt3DAnimation::QKeyFrame::m_interpolationType
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyFrame::InterpolationType ritual_get_13Qt3DAnimation9QKeyFrame19m_interpolationType(
    Qt3DAnimation::QKeyFrame *self) {
  return self->m_interpolationType;
}

//  writes the data member InterpolationType
//      Qt3DAnimation::QKeyFrame::m_interpolationType
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9QKeyFrame19m_interpolationType(
    Qt3DAnimation::QKeyFrame *self,
    Qt3DAnimation::QKeyFrame::InterpolationType value) {
  self->m_interpolationType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QKeyFrame, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QKeyFrame() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QKeyFrame>());
}
