//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/animationutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::Animation::AnimationCallbackAndValue::~AnimationCallbackAn
//      dValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation25AnimationCallbackAndValueD1Ev(
    Qt3DAnimation::Animation::AnimationCallbackAndValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>

//  Qt3DAnimation::Animation::AnimationCallbackAndValue::AnimationCallbackAnd
//      Value()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::AnimationCallbackAndValue *ritual_ZN13Qt3DAnimation9Animation25AnimationCallbackAndValueC1Ev() {
  return new Qt3DAnimation::Animation::AnimationCallbackAndValue();
}

//  Qt3DAnimation::Animation::AnimationCallbackAndValue::AnimationCallbackAnd
//      Value(const Qt3DAnimation::Animation::AnimationCallbackAndValue
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::AnimationCallbackAndValue *ritual_ZN13Qt3DAnimation9Animation25AnimationCallbackAndValueC1ERKS1_(
    const Qt3DAnimation::Animation::AnimationCallbackAndValue *other) {
  return new Qt3DAnimation::Animation::AnimationCallbackAndValue(*other);
}

//  reads the data member QAnimationCallback *
//      Qt3DAnimation::Animation::AnimationCallbackAndValue::callback
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationCallback *ritual_get_13Qt3DAnimation9Animation25AnimationCallbackAndValue8callback(
    Qt3DAnimation::Animation::AnimationCallbackAndValue *self) {
  return self->callback;
}

//  writes the data member QAnimationCallback *
//      Qt3DAnimation::Animation::AnimationCallbackAndValue::callback
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation25AnimationCallbackAndValue8callback(
    Qt3DAnimation::Animation::AnimationCallbackAndValue *self,
    Qt3DAnimation::QAnimationCallback *value) {
  self->callback = value;
}

//  reads the data member QAnimationCallback::Flags
//      Qt3DAnimation::Animation::AnimationCallbackAndValue::flags
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation25AnimationCallbackAndValue5flags(
    Qt3DAnimation::Animation::AnimationCallbackAndValue *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QAnimationCallback::Flags
//      Qt3DAnimation::Animation::AnimationCallbackAndValue::flags
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation25AnimationCallbackAndValue5flags(
    Qt3DAnimation::Animation::AnimationCallbackAndValue *self,
    int value) {
  self->flags = QFlags<Qt3DAnimation::QAnimationCallback::Flag>::fromInt(value);
}

//  reads the data member QVariant
//      Qt3DAnimation::Animation::AnimationCallbackAndValue::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_13Qt3DAnimation9Animation25AnimationCallbackAndValue5value(
    Qt3DAnimation::Animation::AnimationCallbackAndValue *self) {
  return &self->value;
}

//  writes the data member QVariant
//      Qt3DAnimation::Animation::AnimationCallbackAndValue::value
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation25AnimationCallbackAndValue5value(
    Qt3DAnimation::Animation::AnimationCallbackAndValue *self,
    const QVariant *value) {
  self->value = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<Qt3DAnimation::Animation::AnimationCallbackAndValue>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::AnimationCallbackAndValue> *ritual_list_make_Qt3DAnimation__Animation__AnimationCallbackAndValue() {
  return new QList<Qt3DAnimation::Animation::AnimationCallbackAndValue>();
}

//  void
//      QList<Qt3DAnimation::Animation::AnimationCallbackAndValue>::append(co
//      nst Qt3DAnimation::Animation::AnimationCallbackAndValue &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__AnimationCallbackAndValue(
    QList<Qt3DAnimation::Animation::AnimationCallbackAndValue> *self,
    const Qt3DAnimation::Animation::AnimationCallbackAndValue *element) {
  self->append(*element);
}

//  qsizetype
//      QList<Qt3DAnimation::Animation::AnimationCallbackAndValue>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__AnimationCallbackAndValue(
    const QList<Qt3DAnimation::Animation::AnimationCallbackAndValue> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::AnimationCallbackAndValue
//      &QList<Qt3DAnimation::Animation::AnimationCallbackAndValue>::at(qsize
//      type i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::AnimationCallbackAndValue *ritual_list_at_Qt3DAnimation__Animation__AnimationCallbackAndValue(
    const QList<Qt3DAnimation::Animation::AnimationCallbackAndValue> *self,
    long long index) {
  return new Qt3DAnimation::Animation::AnimationCallbackAndValue(self->at(index));
}

//  QList<Qt3DAnimation::Animation::AnimationCallbackAndValue>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__AnimationCallbackAndValue(
    QList<Qt3DAnimation::Animation::AnimationCallbackAndValue> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::AnimationCallbackAndValue, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_AnimationCallbackAndValue() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::AnimationCallbackAndValue>());
}

//  the QMetaType of
//      QList<Qt3DAnimation::Animation::AnimationCallbackAndValue>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__AnimationCallbackAndValue() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::AnimationCallbackAndValue>>());
}

//  the QMetaSequence of
//      QList<Qt3DAnimation::Animation::AnimationCallbackAndValue>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__AnimationCallbackAndValue() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::AnimationCallbackAndValue>>());
}
