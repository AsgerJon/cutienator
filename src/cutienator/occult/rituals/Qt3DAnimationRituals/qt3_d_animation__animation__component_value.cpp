//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/animationutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::Animation::ComponentValue::~ComponentValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation14ComponentValueD1Ev(
    Qt3DAnimation::Animation::ComponentValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DAnimation::Animation::ComponentValue::ComponentValue()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ComponentValue *ritual_ZN13Qt3DAnimation9Animation14ComponentValueC1Ev() {
  return new Qt3DAnimation::Animation::ComponentValue();
}

//  Qt3DAnimation::Animation::ComponentValue::ComponentValue(const
//      Qt3DAnimation::Animation::ComponentValue &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ComponentValue *ritual_ZN13Qt3DAnimation9Animation14ComponentValueC1ERKS1_(
    const Qt3DAnimation::Animation::ComponentValue *other) {
  return new Qt3DAnimation::Animation::ComponentValue(*other);
}

//  reads the data member qsizetype
//      Qt3DAnimation::Animation::ComponentValue::componentIndex
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13Qt3DAnimation9Animation14ComponentValue14componentIndex(
    Qt3DAnimation::Animation::ComponentValue *self) {
  return self->componentIndex;
}

//  writes the data member qsizetype
//      Qt3DAnimation::Animation::ComponentValue::componentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation14ComponentValue14componentIndex(
    Qt3DAnimation::Animation::ComponentValue *self,
    qsizetype value) {
  self->componentIndex = value;
}

//  reads the data member float
//      Qt3DAnimation::Animation::ComponentValue::value
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation9Animation14ComponentValue5value(
    Qt3DAnimation::Animation::ComponentValue *self) {
  return self->value;
}

//  writes the data member float
//      Qt3DAnimation::Animation::ComponentValue::value
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation14ComponentValue5value(
    Qt3DAnimation::Animation::ComponentValue *self,
    float value) {
  self->value = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<Qt3DAnimation::Animation::ComponentValue>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::ComponentValue> *ritual_list_make_Qt3DAnimation__Animation__ComponentValue() {
  return new QList<Qt3DAnimation::Animation::ComponentValue>();
}

//  void QList<Qt3DAnimation::Animation::ComponentValue>::append(const
//      Qt3DAnimation::Animation::ComponentValue &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__ComponentValue(
    QList<Qt3DAnimation::Animation::ComponentValue> *self,
    const Qt3DAnimation::Animation::ComponentValue *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DAnimation::Animation::ComponentValue>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__ComponentValue(
    const QList<Qt3DAnimation::Animation::ComponentValue> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::ComponentValue
//      &QList<Qt3DAnimation::Animation::ComponentValue>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ComponentValue *ritual_list_at_Qt3DAnimation__Animation__ComponentValue(
    const QList<Qt3DAnimation::Animation::ComponentValue> *self,
    long long index) {
  return new Qt3DAnimation::Animation::ComponentValue(self->at(index));
}

//  QList<Qt3DAnimation::Animation::ComponentValue>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__ComponentValue(
    QList<Qt3DAnimation::Animation::ComponentValue> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::ComponentValue, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_ComponentValue() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::ComponentValue>());
}

//  the QMetaType of QList<Qt3DAnimation::Animation::ComponentValue>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__ComponentValue() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::ComponentValue>>());
}

//  the QMetaSequence of QList<Qt3DAnimation::Animation::ComponentValue>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__ComponentValue() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::ComponentValue>>());
}
