//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtGui/qcolor.h>

//  QSSGDebugDrawSystem::LineData::LineData()
extern "C" Q_DECL_EXPORT
QSSGDebugDrawSystem::LineData *ritual_ZN19QSSGDebugDrawSystem8LineDataC1Ev() {
  return new QSSGDebugDrawSystem::LineData();
}

//  reads the data member QVector3D QSSGDebugDrawSystem::LineData::startPoint
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QSSGDebugDrawSystem8LineData10startPoint(
    QSSGDebugDrawSystem::LineData *self) {
  return &self->startPoint;
}

//  writes the data member QVector3D
//      QSSGDebugDrawSystem::LineData::startPoint
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem8LineData10startPoint(
    QSSGDebugDrawSystem::LineData *self,
    const QVector3D *value) {
  self->startPoint = *value;
}

//  reads the data member QVector3D QSSGDebugDrawSystem::LineData::endPoint
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_19QSSGDebugDrawSystem8LineData8endPoint(
    QSSGDebugDrawSystem::LineData *self) {
  return &self->endPoint;
}

//  writes the data member QVector3D QSSGDebugDrawSystem::LineData::endPoint
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem8LineData8endPoint(
    QSSGDebugDrawSystem::LineData *self,
    const QVector3D *value) {
  self->endPoint = *value;
}

//  reads the data member QColor QSSGDebugDrawSystem::LineData::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QSSGDebugDrawSystem8LineData5color(
    QSSGDebugDrawSystem::LineData *self) {
  return &self->color;
}

//  writes the data member QColor QSSGDebugDrawSystem::LineData::color
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGDebugDrawSystem8LineData5color(
    QSSGDebugDrawSystem::LineData *self,
    const QColor *value) {
  self->color = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QSSGDebugDrawSystem::LineData::~LineData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGDebugDrawSystem8LineDataD1Ev(
    QSSGDebugDrawSystem::LineData *self) {
  delete self;
}

//  QList<QSSGDebugDrawSystem::LineData>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGDebugDrawSystem::LineData> *ritual_list_make_QSSGDebugDrawSystem__LineData() {
  return new QList<QSSGDebugDrawSystem::LineData>();
}

//  void QList<QSSGDebugDrawSystem::LineData>::append(const
//      QSSGDebugDrawSystem::LineData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGDebugDrawSystem__LineData(
    QList<QSSGDebugDrawSystem::LineData> *self,
    const QSSGDebugDrawSystem::LineData *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGDebugDrawSystem::LineData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGDebugDrawSystem__LineData(
    const QList<QSSGDebugDrawSystem::LineData> *self) {
  return self->size();
}

//  const QSSGDebugDrawSystem::LineData
//      &QList<QSSGDebugDrawSystem::LineData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGDebugDrawSystem::LineData *ritual_list_at_QSSGDebugDrawSystem__LineData(
    const QList<QSSGDebugDrawSystem::LineData> *self,
    long long index) {
  return new QSSGDebugDrawSystem::LineData(self->at(index));
}

//  QList<QSSGDebugDrawSystem::LineData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGDebugDrawSystem__LineData(
    QList<QSSGDebugDrawSystem::LineData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGDebugDrawSystem::LineData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGDebugDrawSystem_LineData() {
  return new QMetaType(QMetaType::fromType<QSSGDebugDrawSystem::LineData>());
}

//  the QMetaType of QList<QSSGDebugDrawSystem::LineData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGDebugDrawSystem__LineData() {
  return new QMetaType(QMetaType::fromType<QList<QSSGDebugDrawSystem::LineData>>());
}

//  the QMetaSequence of QList<QSSGDebugDrawSystem::LineData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGDebugDrawSystem__LineData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGDebugDrawSystem::LineData>>());
}
