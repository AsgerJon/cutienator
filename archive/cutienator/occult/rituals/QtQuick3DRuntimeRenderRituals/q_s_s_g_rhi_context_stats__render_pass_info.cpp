//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRhiContextStats::RenderPassInfo::~RenderPassInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRhiContextStats14RenderPassInfoD1Ev(
    QSSGRhiContextStats::RenderPassInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>

//  QSSGRhiContextStats::RenderPassInfo::RenderPassInfo()
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::RenderPassInfo *ritual_ZN19QSSGRhiContextStats14RenderPassInfoC1Ev() {
  return new QSSGRhiContextStats::RenderPassInfo();
}

//  QSSGRhiContextStats::RenderPassInfo::RenderPassInfo(const
//      QSSGRhiContextStats::RenderPassInfo &other)
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::RenderPassInfo *ritual_ZN19QSSGRhiContextStats14RenderPassInfoC1ERKS0_(
    const QSSGRhiContextStats::RenderPassInfo *other) {
  return new QSSGRhiContextStats::RenderPassInfo(*other);
}

//  reads the data member QByteArray
//      QSSGRhiContextStats::RenderPassInfo::rtName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QSSGRhiContextStats14RenderPassInfo6rtName(
    QSSGRhiContextStats::RenderPassInfo *self) {
  return &self->rtName;
}

//  writes the data member QByteArray
//      QSSGRhiContextStats::RenderPassInfo::rtName
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats14RenderPassInfo6rtName(
    QSSGRhiContextStats::RenderPassInfo *self,
    const QByteArray *value) {
  self->rtName = *value;
}

//  reads the data member QSize
//      QSSGRhiContextStats::RenderPassInfo::pixelSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_19QSSGRhiContextStats14RenderPassInfo9pixelSize(
    QSSGRhiContextStats::RenderPassInfo *self) {
  return &self->pixelSize;
}

//  writes the data member QSize
//      QSSGRhiContextStats::RenderPassInfo::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats14RenderPassInfo9pixelSize(
    QSSGRhiContextStats::RenderPassInfo *self,
    const QSize *value) {
  self->pixelSize = *value;
}

//  reads the data member DrawInfo
//      QSSGRhiContextStats::RenderPassInfo::indexedDraws
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::DrawInfo *ritual_get_19QSSGRhiContextStats14RenderPassInfo12indexedDraws(
    QSSGRhiContextStats::RenderPassInfo *self) {
  return &self->indexedDraws;
}

//  writes the data member DrawInfo
//      QSSGRhiContextStats::RenderPassInfo::indexedDraws
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats14RenderPassInfo12indexedDraws(
    QSSGRhiContextStats::RenderPassInfo *self,
    const QSSGRhiContextStats::DrawInfo *value) {
  self->indexedDraws = *value;
}

//  reads the data member DrawInfo QSSGRhiContextStats::RenderPassInfo::draws
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::DrawInfo *ritual_get_19QSSGRhiContextStats14RenderPassInfo5draws(
    QSSGRhiContextStats::RenderPassInfo *self) {
  return &self->draws;
}

//  writes the data member DrawInfo
//      QSSGRhiContextStats::RenderPassInfo::draws
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats14RenderPassInfo5draws(
    QSSGRhiContextStats::RenderPassInfo *self,
    const QSSGRhiContextStats::DrawInfo *value) {
  self->draws = *value;
}

//  reads the data member InstancedDrawInfo
//      QSSGRhiContextStats::RenderPassInfo::instancedIndexedDraws
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::InstancedDrawInfo *ritual_get_19QSSGRhiContextStats14RenderPassInfo21instancedIndexedDraws(
    QSSGRhiContextStats::RenderPassInfo *self) {
  return &self->instancedIndexedDraws;
}

//  writes the data member InstancedDrawInfo
//      QSSGRhiContextStats::RenderPassInfo::instancedIndexedDraws
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats14RenderPassInfo21instancedIndexedDraws(
    QSSGRhiContextStats::RenderPassInfo *self,
    const QSSGRhiContextStats::InstancedDrawInfo *value) {
  self->instancedIndexedDraws = *value;
}

//  reads the data member InstancedDrawInfo
//      QSSGRhiContextStats::RenderPassInfo::instancedDraws
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::InstancedDrawInfo *ritual_get_19QSSGRhiContextStats14RenderPassInfo14instancedDraws(
    QSSGRhiContextStats::RenderPassInfo *self) {
  return &self->instancedDraws;
}

//  writes the data member InstancedDrawInfo
//      QSSGRhiContextStats::RenderPassInfo::instancedDraws
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRhiContextStats14RenderPassInfo14instancedDraws(
    QSSGRhiContextStats::RenderPassInfo *self,
    const QSSGRhiContextStats::InstancedDrawInfo *value) {
  self->instancedDraws = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGRhiContextStats::RenderPassInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRhiContextStats::RenderPassInfo> *ritual_list_make_QSSGRhiContextStats__RenderPassInfo() {
  return new QList<QSSGRhiContextStats::RenderPassInfo>();
}

//  void QList<QSSGRhiContextStats::RenderPassInfo>::append(const
//      QSSGRhiContextStats::RenderPassInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRhiContextStats__RenderPassInfo(
    QList<QSSGRhiContextStats::RenderPassInfo> *self,
    const QSSGRhiContextStats::RenderPassInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGRhiContextStats::RenderPassInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRhiContextStats__RenderPassInfo(
    const QList<QSSGRhiContextStats::RenderPassInfo> *self) {
  return self->size();
}

//  const QSSGRhiContextStats::RenderPassInfo
//      &QList<QSSGRhiContextStats::RenderPassInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRhiContextStats::RenderPassInfo *ritual_list_at_QSSGRhiContextStats__RenderPassInfo(
    const QList<QSSGRhiContextStats::RenderPassInfo> *self,
    long long index) {
  return new QSSGRhiContextStats::RenderPassInfo(self->at(index));
}

//  QList<QSSGRhiContextStats::RenderPassInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRhiContextStats__RenderPassInfo(
    QList<QSSGRhiContextStats::RenderPassInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiContextStats::RenderPassInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiContextStats_RenderPassInfo() {
  return new QMetaType(QMetaType::fromType<QSSGRhiContextStats::RenderPassInfo>());
}

//  the QMetaType of QList<QSSGRhiContextStats::RenderPassInfo>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRhiContextStats__RenderPassInfo() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRhiContextStats::RenderPassInfo>>());
}

//  the QMetaSequence of QList<QSSGRhiContextStats::RenderPassInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRhiContextStats__RenderPassInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRhiContextStats::RenderPassInfo>>());
}
