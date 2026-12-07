//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(metal)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhimetal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMetalShaderResourceBindings::BoundUniformBufferData::~BoundUniformBuffer
//      Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QMetalShaderResourceBindings22BoundUniformBufferDataD1Ev(
    QMetalShaderResourceBindings::BoundUniformBufferData *self) {
  delete self;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)

//  QMetalShaderResourceBindings::BoundUniformBufferData::BoundUniformBufferD
//      ata()
extern "C" Q_DECL_EXPORT
QMetalShaderResourceBindings::BoundUniformBufferData *ritual_ZN28QMetalShaderResourceBindings22BoundUniformBufferDataC1Ev() {
  return new QMetalShaderResourceBindings::BoundUniformBufferData();
}

//  QMetalShaderResourceBindings::BoundUniformBufferData::BoundUniformBufferD
//      ata(const QMetalShaderResourceBindings::BoundUniformBufferData
//      &other)
extern "C" Q_DECL_EXPORT
QMetalShaderResourceBindings::BoundUniformBufferData *ritual_ZN28QMetalShaderResourceBindings22BoundUniformBufferDataC1ERKS0_(
    const QMetalShaderResourceBindings::BoundUniformBufferData *other) {
  return new QMetalShaderResourceBindings::BoundUniformBufferData(*other);
}

//  reads the data member quint64
//      QMetalShaderResourceBindings::BoundUniformBufferData::id
extern "C" Q_DECL_EXPORT
quint64 ritual_get_28QMetalShaderResourceBindings22BoundUniformBufferData2id(
    QMetalShaderResourceBindings::BoundUniformBufferData *self) {
  return self->id;
}

//  writes the data member quint64
//      QMetalShaderResourceBindings::BoundUniformBufferData::id
extern "C" Q_DECL_EXPORT
void ritual_set_28QMetalShaderResourceBindings22BoundUniformBufferData2id(
    QMetalShaderResourceBindings::BoundUniformBufferData *self,
    quint64 value) {
  self->id = value;
}

//  reads the data member uint
//      QMetalShaderResourceBindings::BoundUniformBufferData::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_28QMetalShaderResourceBindings22BoundUniformBufferData10generation(
    QMetalShaderResourceBindings::BoundUniformBufferData *self) {
  return self->generation;
}

//  writes the data member uint
//      QMetalShaderResourceBindings::BoundUniformBufferData::generation
extern "C" Q_DECL_EXPORT
void ritual_set_28QMetalShaderResourceBindings22BoundUniformBufferData10generation(
    QMetalShaderResourceBindings::BoundUniformBufferData *self,
    uint value) {
  self->generation = value;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal)

//  the QMetaType of QMetalShaderResourceBindings::BoundUniformBufferData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetalShaderResourceBindings_BoundUniformBufferData() {
  return new QMetaType(QMetaType::fromType<QMetalShaderResourceBindings::BoundUniformBufferData>());
}

#endif  // QT_CONFIG(metal)
