//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/animationutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::Animation::MappingData::~MappingData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation11MappingDataD1Ev(
    Qt3DAnimation::Animation::MappingData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::MappingData::MappingData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::MappingData *ritual_ZN13Qt3DAnimation9Animation11MappingDataC1Ev() {
  return new Qt3DAnimation::Animation::MappingData();
}

//  Qt3DAnimation::Animation::MappingData::MappingData(const
//      Qt3DAnimation::Animation::MappingData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::MappingData *ritual_ZN13Qt3DAnimation9Animation11MappingDataC1ERKS1_(
    const Qt3DAnimation::Animation::MappingData *other) {
  return new Qt3DAnimation::Animation::MappingData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::Animation::MappingData::targetId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation9Animation11MappingData8targetId(
    Qt3DAnimation::Animation::MappingData *self) {
  return &self->targetId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::Animation::MappingData::targetId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation11MappingData8targetId(
    Qt3DAnimation::Animation::MappingData *self,
    const Qt3DCore::QNodeId *value) {
  self->targetId = *value;
}

//  reads the data member Skeleton *
//      Qt3DAnimation::Animation::MappingData::skeleton
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::Skeleton *ritual_get_13Qt3DAnimation9Animation11MappingData8skeleton(
    Qt3DAnimation::Animation::MappingData *self) {
  return self->skeleton;
}

//  writes the data member Skeleton *
//      Qt3DAnimation::Animation::MappingData::skeleton
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation11MappingData8skeleton(
    Qt3DAnimation::Animation::MappingData *self,
    Qt3DAnimation::Animation::Skeleton *value) {
  self->skeleton = value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::MappingData::jointIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation11MappingData10jointIndex(
    Qt3DAnimation::Animation::MappingData *self) {
  return self->jointIndex;
}

//  writes the data member int
//      Qt3DAnimation::Animation::MappingData::jointIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation11MappingData10jointIndex(
    Qt3DAnimation::Animation::MappingData *self,
    int value) {
  self->jointIndex = value;
}

//  reads the data member JointTransformComponent
//      Qt3DAnimation::Animation::MappingData::jointTransformComponent
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::JointTransformComponent ritual_get_13Qt3DAnimation9Animation11MappingData23jointTransformComponent(
    Qt3DAnimation::Animation::MappingData *self) {
  return self->jointTransformComponent;
}

//  writes the data member JointTransformComponent
//      Qt3DAnimation::Animation::MappingData::jointTransformComponent
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation11MappingData23jointTransformComponent(
    Qt3DAnimation::Animation::MappingData *self,
    Qt3DAnimation::Animation::JointTransformComponent value) {
  self->jointTransformComponent = value;
}

//  reads the data member const char *
//      Qt3DAnimation::Animation::MappingData::propertyName
extern "C" Q_DECL_EXPORT
const char *ritual_get_13Qt3DAnimation9Animation11MappingData12propertyName(
    Qt3DAnimation::Animation::MappingData *self) {
  return self->propertyName;
}

//  writes the data member const char *
//      Qt3DAnimation::Animation::MappingData::propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation11MappingData12propertyName(
    Qt3DAnimation::Animation::MappingData *self,
    const char *value) {
  self->propertyName = value;
}

//  reads the data member QAnimationCallback *
//      Qt3DAnimation::Animation::MappingData::callback
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationCallback *ritual_get_13Qt3DAnimation9Animation11MappingData8callback(
    Qt3DAnimation::Animation::MappingData *self) {
  return self->callback;
}

//  writes the data member QAnimationCallback *
//      Qt3DAnimation::Animation::MappingData::callback
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation11MappingData8callback(
    Qt3DAnimation::Animation::MappingData *self,
    Qt3DAnimation::QAnimationCallback *value) {
  self->callback = value;
}

//  reads the data member QAnimationCallback::Flags
//      Qt3DAnimation::Animation::MappingData::callbackFlags
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation11MappingData13callbackFlags(
    Qt3DAnimation::Animation::MappingData *self) {
  return static_cast<int>(self->callbackFlags.toInt());
}

//  writes the data member QAnimationCallback::Flags
//      Qt3DAnimation::Animation::MappingData::callbackFlags
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation11MappingData13callbackFlags(
    Qt3DAnimation::Animation::MappingData *self,
    int value) {
  self->callbackFlags = QFlags<Qt3DAnimation::QAnimationCallback::Flag>::fromInt(value);
}

//  reads the data member int Qt3DAnimation::Animation::MappingData::type
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation11MappingData4type(
    Qt3DAnimation::Animation::MappingData *self) {
  return self->type;
}

//  writes the data member int Qt3DAnimation::Animation::MappingData::type
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation11MappingData4type(
    Qt3DAnimation::Animation::MappingData *self,
    int value) {
  self->type = value;
}

//  reads the data member ComponentIndices
//      Qt3DAnimation::Animation::MappingData::channelIndices
extern "C" Q_DECL_EXPORT
QList<long long> *ritual_get_13Qt3DAnimation9Animation11MappingData14channelIndices(
    Qt3DAnimation::Animation::MappingData *self) {
  return &self->channelIndices;
}

//  writes the data member ComponentIndices
//      Qt3DAnimation::Animation::MappingData::channelIndices
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation11MappingData14channelIndices(
    Qt3DAnimation::Animation::MappingData *self,
    const QList<long long> *value) {
  self->channelIndices = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<Qt3DAnimation::Animation::MappingData>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::MappingData> *ritual_list_make_Qt3DAnimation__Animation__MappingData() {
  return new QList<Qt3DAnimation::Animation::MappingData>();
}

//  void QList<Qt3DAnimation::Animation::MappingData>::append(const
//      Qt3DAnimation::Animation::MappingData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__MappingData(
    QList<Qt3DAnimation::Animation::MappingData> *self,
    const Qt3DAnimation::Animation::MappingData *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DAnimation::Animation::MappingData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__MappingData(
    const QList<Qt3DAnimation::Animation::MappingData> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::MappingData
//      &QList<Qt3DAnimation::Animation::MappingData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::MappingData *ritual_list_at_Qt3DAnimation__Animation__MappingData(
    const QList<Qt3DAnimation::Animation::MappingData> *self,
    long long index) {
  return new Qt3DAnimation::Animation::MappingData(self->at(index));
}

//  QList<Qt3DAnimation::Animation::MappingData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__MappingData(
    QList<Qt3DAnimation::Animation::MappingData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::MappingData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_MappingData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::MappingData>());
}

//  the QMetaType of QList<Qt3DAnimation::Animation::MappingData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__MappingData() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::MappingData>>());
}

//  the QMetaSequence of QList<Qt3DAnimation::Animation::MappingData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__MappingData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::MappingData>>());
}
