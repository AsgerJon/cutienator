//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/animationutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <Qt3DCore/qnodeid.h>

//  Qt3DAnimation::Animation::ChannelNameAndType::ChannelNameAndType()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ChannelNameAndType *ritual_ZN13Qt3DAnimation9Animation18ChannelNameAndTypeC1Ev() {
  return new Qt3DAnimation::Animation::ChannelNameAndType();
}

//  Qt3DAnimation::Animation::ChannelNameAndType::ChannelNameAndType(const
//      QString &_name, int _type, int componentCount, Qt3DCore::QNodeId
//      _mappingId, int _jointIndex)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ChannelNameAndType *ritual_ZN13Qt3DAnimation9Animation18ChannelNameAndTypeC1ERK7QStringiiN8Qt3DCore7QNodeIdEi(
    const QString *_name,
    int _type,
    int componentCount,
    const Qt3DCore::QNodeId *_mappingId,
    int _jointIndex) {
  return new Qt3DAnimation::Animation::ChannelNameAndType(
      *_name,
      _type,
      componentCount,
      *_mappingId,
      _jointIndex);
}

//  Qt3DAnimation::Animation::ChannelNameAndType::ChannelNameAndType(const
//      QString &_name, int _type, JointTransformComponent
//      _jointTransformComponent)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ChannelNameAndType *ritual_ZN13Qt3DAnimation9Animation18ChannelNameAndTypeC1ERK7QStringiNS0_23JointTransformComponentE(
    const QString *_name,
    int _type,
    Qt3DAnimation::Animation::JointTransformComponent _jointTransformComponent) {
  return new Qt3DAnimation::Animation::ChannelNameAndType(
      *_name,
      _type,
      _jointTransformComponent);
}

//  bool Qt3DAnimation::Animation::ChannelNameAndType::operator==(const
//      ChannelNameAndType &rhs) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13Qt3DAnimation9Animation18ChannelNameAndTypeeqERKS1_(
    const Qt3DAnimation::Animation::ChannelNameAndType *self,
    const Qt3DAnimation::Animation::ChannelNameAndType *rhs) {
  return self->operator==(*rhs);
}

//  Qt3DAnimation::Animation::ChannelNameAndType::~ChannelNameAndType()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation18ChannelNameAndTypeD1Ev(
    Qt3DAnimation::Animation::ChannelNameAndType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DAnimation::Animation::ChannelNameAndType::ChannelNameAndType(const
//      Qt3DAnimation::Animation::ChannelNameAndType &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ChannelNameAndType *ritual_ZN13Qt3DAnimation9Animation18ChannelNameAndTypeC1ERKS1_(
    const Qt3DAnimation::Animation::ChannelNameAndType *other) {
  return new Qt3DAnimation::Animation::ChannelNameAndType(*other);
}

//  reads the data member QString
//      Qt3DAnimation::Animation::ChannelNameAndType::jointName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType9jointName(
    Qt3DAnimation::Animation::ChannelNameAndType *self) {
  return new QString(self->jointName);
}

//  writes the data member QString
//      Qt3DAnimation::Animation::ChannelNameAndType::jointName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType9jointName(
    Qt3DAnimation::Animation::ChannelNameAndType *self,
    const QString *value) {
  self->jointName = *value;
}

//  reads the data member QString
//      Qt3DAnimation::Animation::ChannelNameAndType::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType4name(
    Qt3DAnimation::Animation::ChannelNameAndType *self) {
  return new QString(self->name);
}

//  writes the data member QString
//      Qt3DAnimation::Animation::ChannelNameAndType::name
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType4name(
    Qt3DAnimation::Animation::ChannelNameAndType *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member int
//      Qt3DAnimation::Animation::ChannelNameAndType::type
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType4type(
    Qt3DAnimation::Animation::ChannelNameAndType *self) {
  return self->type;
}

//  writes the data member int
//      Qt3DAnimation::Animation::ChannelNameAndType::type
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType4type(
    Qt3DAnimation::Animation::ChannelNameAndType *self,
    int value) {
  self->type = value;
}

//  reads the data member qsizetype
//      Qt3DAnimation::Animation::ChannelNameAndType::jointIndex
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType10jointIndex(
    Qt3DAnimation::Animation::ChannelNameAndType *self) {
  return self->jointIndex;
}

//  writes the data member qsizetype
//      Qt3DAnimation::Animation::ChannelNameAndType::jointIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType10jointIndex(
    Qt3DAnimation::Animation::ChannelNameAndType *self,
    qsizetype value) {
  self->jointIndex = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::Animation::ChannelNameAndType::mappingId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType9mappingId(
    Qt3DAnimation::Animation::ChannelNameAndType *self) {
  return &self->mappingId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::Animation::ChannelNameAndType::mappingId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType9mappingId(
    Qt3DAnimation::Animation::ChannelNameAndType *self,
    const Qt3DCore::QNodeId *value) {
  self->mappingId = *value;
}

//  reads the data member JointTransformComponent
//      Qt3DAnimation::Animation::ChannelNameAndType::jointTransformComponent
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::JointTransformComponent ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType23jointTransformComponent(
    Qt3DAnimation::Animation::ChannelNameAndType *self) {
  return self->jointTransformComponent;
}

//  writes the data member JointTransformComponent
//      Qt3DAnimation::Animation::ChannelNameAndType::jointTransformComponent
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType23jointTransformComponent(
    Qt3DAnimation::Animation::ChannelNameAndType *self,
    Qt3DAnimation::Animation::JointTransformComponent value) {
  self->jointTransformComponent = value;
}

//  reads the data member qsizetype
//      Qt3DAnimation::Animation::ChannelNameAndType::componentCount
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13Qt3DAnimation9Animation18ChannelNameAndType14componentCount(
    Qt3DAnimation::Animation::ChannelNameAndType *self) {
  return self->componentCount;
}

//  writes the data member qsizetype
//      Qt3DAnimation::Animation::ChannelNameAndType::componentCount
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation18ChannelNameAndType14componentCount(
    Qt3DAnimation::Animation::ChannelNameAndType *self,
    qsizetype value) {
  self->componentCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<Qt3DAnimation::Animation::ChannelNameAndType>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::ChannelNameAndType> *ritual_list_make_Qt3DAnimation__Animation__ChannelNameAndType() {
  return new QList<Qt3DAnimation::Animation::ChannelNameAndType>();
}

//  void QList<Qt3DAnimation::Animation::ChannelNameAndType>::append(const
//      Qt3DAnimation::Animation::ChannelNameAndType &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__ChannelNameAndType(
    QList<Qt3DAnimation::Animation::ChannelNameAndType> *self,
    const Qt3DAnimation::Animation::ChannelNameAndType *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DAnimation::Animation::ChannelNameAndType>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__ChannelNameAndType(
    const QList<Qt3DAnimation::Animation::ChannelNameAndType> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::ChannelNameAndType
//      &QList<Qt3DAnimation::Animation::ChannelNameAndType>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ChannelNameAndType *ritual_list_at_Qt3DAnimation__Animation__ChannelNameAndType(
    const QList<Qt3DAnimation::Animation::ChannelNameAndType> *self,
    long long index) {
  return new Qt3DAnimation::Animation::ChannelNameAndType(self->at(index));
}

//  QList<Qt3DAnimation::Animation::ChannelNameAndType>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__ChannelNameAndType(
    QList<Qt3DAnimation::Animation::ChannelNameAndType> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::ChannelNameAndType, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_ChannelNameAndType() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::ChannelNameAndType>());
}

//  the QMetaType of QList<Qt3DAnimation::Animation::ChannelNameAndType>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__ChannelNameAndType() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::ChannelNameAndType>>());
}

//  the QMetaSequence of QList<Qt3DAnimation::Animation::ChannelNameAndType>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__ChannelNameAndType() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::ChannelNameAndType>>());
}
