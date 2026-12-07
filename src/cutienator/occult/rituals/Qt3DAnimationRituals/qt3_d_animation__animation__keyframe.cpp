//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/keyframe_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/keyframe_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool Qt3DAnimation::Animation::Keyframe::operator==(const Keyframe &rhs)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13Qt3DAnimation9Animation8KeyframeeqERKS1_(
    const Qt3DAnimation::Animation::Keyframe *self,
    const Qt3DAnimation::Animation::Keyframe *rhs) {
  return self->operator==(*rhs);
}

//  Qt3DAnimation::Animation::Keyframe::~Keyframe()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation8KeyframeD1Ev(
    Qt3DAnimation::Animation::Keyframe *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::Keyframe::Keyframe()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::Keyframe *ritual_ZN13Qt3DAnimation9Animation8KeyframeC1Ev() {
  return new Qt3DAnimation::Animation::Keyframe();
}

//  Qt3DAnimation::Animation::Keyframe::Keyframe(const
//      Qt3DAnimation::Animation::Keyframe &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::Keyframe *ritual_ZN13Qt3DAnimation9Animation8KeyframeC1ERKS1_(
    const Qt3DAnimation::Animation::Keyframe *other) {
  return new Qt3DAnimation::Animation::Keyframe(*other);
}

//  reads the data member float Qt3DAnimation::Animation::Keyframe::value
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation9Animation8Keyframe5value(
    Qt3DAnimation::Animation::Keyframe *self) {
  return self->value;
}

//  writes the data member float Qt3DAnimation::Animation::Keyframe::value
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation8Keyframe5value(
    Qt3DAnimation::Animation::Keyframe *self,
    float value) {
  self->value = value;
}

//  reads the data member QVector2D
//      Qt3DAnimation::Animation::Keyframe::leftControlPoint
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_13Qt3DAnimation9Animation8Keyframe16leftControlPoint(
    Qt3DAnimation::Animation::Keyframe *self) {
  return &self->leftControlPoint;
}

//  writes the data member QVector2D
//      Qt3DAnimation::Animation::Keyframe::leftControlPoint
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation8Keyframe16leftControlPoint(
    Qt3DAnimation::Animation::Keyframe *self,
    const QVector2D *value) {
  self->leftControlPoint = *value;
}

//  reads the data member QVector2D
//      Qt3DAnimation::Animation::Keyframe::rightControlPoint
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_13Qt3DAnimation9Animation8Keyframe17rightControlPoint(
    Qt3DAnimation::Animation::Keyframe *self) {
  return &self->rightControlPoint;
}

//  writes the data member QVector2D
//      Qt3DAnimation::Animation::Keyframe::rightControlPoint
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation8Keyframe17rightControlPoint(
    Qt3DAnimation::Animation::Keyframe *self,
    const QVector2D *value) {
  self->rightControlPoint = *value;
}

//  reads the data member QKeyFrame::InterpolationType
//      Qt3DAnimation::Animation::Keyframe::interpolation
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QKeyFrame::InterpolationType ritual_get_13Qt3DAnimation9Animation8Keyframe13interpolation(
    Qt3DAnimation::Animation::Keyframe *self) {
  return self->interpolation;
}

//  writes the data member QKeyFrame::InterpolationType
//      Qt3DAnimation::Animation::Keyframe::interpolation
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation8Keyframe13interpolation(
    Qt3DAnimation::Animation::Keyframe *self,
    Qt3DAnimation::QKeyFrame::InterpolationType value) {
  self->interpolation = value;
}

//  QList<Qt3DAnimation::Animation::Keyframe>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::Keyframe> *ritual_list_make_Qt3DAnimation__Animation__Keyframe() {
  return new QList<Qt3DAnimation::Animation::Keyframe>();
}

//  void QList<Qt3DAnimation::Animation::Keyframe>::append(const
//      Qt3DAnimation::Animation::Keyframe &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__Keyframe(
    QList<Qt3DAnimation::Animation::Keyframe> *self,
    const Qt3DAnimation::Animation::Keyframe *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DAnimation::Animation::Keyframe>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__Keyframe(
    const QList<Qt3DAnimation::Animation::Keyframe> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::Keyframe
//      &QList<Qt3DAnimation::Animation::Keyframe>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::Keyframe *ritual_list_at_Qt3DAnimation__Animation__Keyframe(
    const QList<Qt3DAnimation::Animation::Keyframe> *self,
    long long index) {
  return new Qt3DAnimation::Animation::Keyframe(self->at(index));
}

//  QList<Qt3DAnimation::Animation::Keyframe>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__Keyframe(
    QList<Qt3DAnimation::Animation::Keyframe> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::Keyframe, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_Keyframe() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::Keyframe>());
}

//  the QMetaType of QList<Qt3DAnimation::Animation::Keyframe>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__Keyframe() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::Keyframe>>());
}

//  the QMetaSequence of QList<Qt3DAnimation::Animation::Keyframe>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__Keyframe() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::Keyframe>>());
}
