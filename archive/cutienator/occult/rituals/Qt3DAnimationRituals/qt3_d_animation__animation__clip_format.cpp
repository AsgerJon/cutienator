//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/animationutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::Animation::ClipFormat::~ClipFormat()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation9Animation10ClipFormatD1Ev(
    Qt3DAnimation::Animation::ClipFormat *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbitarray.h>
#include <QtCore/qlist.h>

//  Qt3DAnimation::Animation::ClipFormat::ClipFormat()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ClipFormat *ritual_ZN13Qt3DAnimation9Animation10ClipFormatC1Ev() {
  return new Qt3DAnimation::Animation::ClipFormat();
}

//  Qt3DAnimation::Animation::ClipFormat::ClipFormat(const
//      Qt3DAnimation::Animation::ClipFormat &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ClipFormat *ritual_ZN13Qt3DAnimation9Animation10ClipFormatC1ERKS1_(
    const Qt3DAnimation::Animation::ClipFormat *other) {
  return new Qt3DAnimation::Animation::ClipFormat(*other);
}

//  reads the data member ComponentIndices
//      Qt3DAnimation::Animation::ClipFormat::sourceClipIndices
extern "C" Q_DECL_EXPORT
QList<long long> *ritual_get_13Qt3DAnimation9Animation10ClipFormat17sourceClipIndices(
    Qt3DAnimation::Animation::ClipFormat *self) {
  return &self->sourceClipIndices;
}

//  writes the data member ComponentIndices
//      Qt3DAnimation::Animation::ClipFormat::sourceClipIndices
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation10ClipFormat17sourceClipIndices(
    Qt3DAnimation::Animation::ClipFormat *self,
    const QList<long long> *value) {
  self->sourceClipIndices = *value;
}

//  reads the data member QVector<QBitArray>
//      Qt3DAnimation::Animation::ClipFormat::sourceClipMask
extern "C" Q_DECL_EXPORT
QList<QBitArray> *ritual_get_13Qt3DAnimation9Animation10ClipFormat14sourceClipMask(
    Qt3DAnimation::Animation::ClipFormat *self) {
  return &self->sourceClipMask;
}

//  writes the data member QVector<QBitArray>
//      Qt3DAnimation::Animation::ClipFormat::sourceClipMask
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation10ClipFormat14sourceClipMask(
    Qt3DAnimation::Animation::ClipFormat *self,
    const QList<QBitArray> *value) {
  self->sourceClipMask = *value;
}

//  reads the data member QVector<ChannelNameAndType>
//      Qt3DAnimation::Animation::ClipFormat::namesAndTypes
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::ChannelNameAndType> *ritual_get_13Qt3DAnimation9Animation10ClipFormat13namesAndTypes(
    Qt3DAnimation::Animation::ClipFormat *self) {
  return &self->namesAndTypes;
}

//  writes the data member QVector<ChannelNameAndType>
//      Qt3DAnimation::Animation::ClipFormat::namesAndTypes
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation10ClipFormat13namesAndTypes(
    Qt3DAnimation::Animation::ClipFormat *self,
    const QList<Qt3DAnimation::Animation::ChannelNameAndType> *value) {
  self->namesAndTypes = *value;
}

//  reads the data member QVector<ComponentValue>
//      Qt3DAnimation::Animation::ClipFormat::defaultComponentValues
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::ComponentValue> *ritual_get_13Qt3DAnimation9Animation10ClipFormat22defaultComponentValues(
    Qt3DAnimation::Animation::ClipFormat *self) {
  return &self->defaultComponentValues;
}

//  writes the data member QVector<ComponentValue>
//      Qt3DAnimation::Animation::ClipFormat::defaultComponentValues
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation9Animation10ClipFormat22defaultComponentValues(
    Qt3DAnimation::Animation::ClipFormat *self,
    const QList<Qt3DAnimation::Animation::ComponentValue> *value) {
  self->defaultComponentValues = *value;
}

//  QList<Qt3DAnimation::Animation::ClipFormat>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::Animation::ClipFormat> *ritual_list_make_Qt3DAnimation__Animation__ClipFormat() {
  return new QList<Qt3DAnimation::Animation::ClipFormat>();
}

//  void QList<Qt3DAnimation::Animation::ClipFormat>::append(const
//      Qt3DAnimation::Animation::ClipFormat &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__Animation__ClipFormat(
    QList<Qt3DAnimation::Animation::ClipFormat> *self,
    const Qt3DAnimation::Animation::ClipFormat *element) {
  self->append(*element);
}

//  qsizetype QList<Qt3DAnimation::Animation::ClipFormat>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__Animation__ClipFormat(
    const QList<Qt3DAnimation::Animation::ClipFormat> *self) {
  return self->size();
}

//  const Qt3DAnimation::Animation::ClipFormat
//      &QList<Qt3DAnimation::Animation::ClipFormat>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::Animation::ClipFormat *ritual_list_at_Qt3DAnimation__Animation__ClipFormat(
    const QList<Qt3DAnimation::Animation::ClipFormat> *self,
    long long index) {
  return new Qt3DAnimation::Animation::ClipFormat(self->at(index));
}

//  QList<Qt3DAnimation::Animation::ClipFormat>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__Animation__ClipFormat(
    QList<Qt3DAnimation::Animation::ClipFormat> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::Animation::ClipFormat, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_Animation_ClipFormat() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::Animation::ClipFormat>());
}

//  the QMetaType of QList<Qt3DAnimation::Animation::ClipFormat>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__Animation__ClipFormat() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::Animation::ClipFormat>>());
}

//  the QMetaSequence of QList<Qt3DAnimation::Animation::ClipFormat>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__Animation__ClipFormat() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::Animation::ClipFormat>>());
}
