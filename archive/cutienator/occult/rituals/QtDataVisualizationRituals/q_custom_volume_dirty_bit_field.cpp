//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/qcustom3dvolume_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/qcustom3dvolume_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCustomVolumeDirtyBitField::QCustomVolumeDirtyBitField()
extern "C" Q_DECL_EXPORT
QCustomVolumeDirtyBitField *ritual_ZN26QCustomVolumeDirtyBitFieldC1Ev() {
  return new QCustomVolumeDirtyBitField();
}

//  QCustomVolumeDirtyBitField::~QCustomVolumeDirtyBitField()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCustomVolumeDirtyBitFieldD1Ev(
    QCustomVolumeDirtyBitField *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCustomVolumeDirtyBitField::QCustomVolumeDirtyBitField(const
//      QCustomVolumeDirtyBitField &other)
extern "C" Q_DECL_EXPORT
QCustomVolumeDirtyBitField *ritual_ZN26QCustomVolumeDirtyBitFieldC1ERKS_(
    const QCustomVolumeDirtyBitField *other) {
  return new QCustomVolumeDirtyBitField(*other);
}

//  reads the data member bool
//      QCustomVolumeDirtyBitField::textureDimensionsDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_26QCustomVolumeDirtyBitField22textureDimensionsDirty(
    QCustomVolumeDirtyBitField *self) {
  return self->textureDimensionsDirty;
}

//  writes the data member bool
//      QCustomVolumeDirtyBitField::textureDimensionsDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QCustomVolumeDirtyBitField22textureDimensionsDirty(
    QCustomVolumeDirtyBitField *self,
    bool value) {
  self->textureDimensionsDirty = value;
}

//  reads the data member bool QCustomVolumeDirtyBitField::slicesDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_26QCustomVolumeDirtyBitField11slicesDirty(
    QCustomVolumeDirtyBitField *self) {
  return self->slicesDirty;
}

//  writes the data member bool QCustomVolumeDirtyBitField::slicesDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QCustomVolumeDirtyBitField11slicesDirty(
    QCustomVolumeDirtyBitField *self,
    bool value) {
  self->slicesDirty = value;
}

//  reads the data member bool QCustomVolumeDirtyBitField::colorTableDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_26QCustomVolumeDirtyBitField15colorTableDirty(
    QCustomVolumeDirtyBitField *self) {
  return self->colorTableDirty;
}

//  writes the data member bool QCustomVolumeDirtyBitField::colorTableDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QCustomVolumeDirtyBitField15colorTableDirty(
    QCustomVolumeDirtyBitField *self,
    bool value) {
  self->colorTableDirty = value;
}

//  reads the data member bool QCustomVolumeDirtyBitField::textureDataDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_26QCustomVolumeDirtyBitField16textureDataDirty(
    QCustomVolumeDirtyBitField *self) {
  return self->textureDataDirty;
}

//  writes the data member bool QCustomVolumeDirtyBitField::textureDataDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QCustomVolumeDirtyBitField16textureDataDirty(
    QCustomVolumeDirtyBitField *self,
    bool value) {
  self->textureDataDirty = value;
}

//  reads the data member bool QCustomVolumeDirtyBitField::textureFormatDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_26QCustomVolumeDirtyBitField18textureFormatDirty(
    QCustomVolumeDirtyBitField *self) {
  return self->textureFormatDirty;
}

//  writes the data member bool
//      QCustomVolumeDirtyBitField::textureFormatDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QCustomVolumeDirtyBitField18textureFormatDirty(
    QCustomVolumeDirtyBitField *self,
    bool value) {
  self->textureFormatDirty = value;
}

//  reads the data member bool QCustomVolumeDirtyBitField::alphaDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_26QCustomVolumeDirtyBitField10alphaDirty(
    QCustomVolumeDirtyBitField *self) {
  return self->alphaDirty;
}

//  writes the data member bool QCustomVolumeDirtyBitField::alphaDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QCustomVolumeDirtyBitField10alphaDirty(
    QCustomVolumeDirtyBitField *self,
    bool value) {
  self->alphaDirty = value;
}

//  reads the data member bool QCustomVolumeDirtyBitField::shaderDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_26QCustomVolumeDirtyBitField11shaderDirty(
    QCustomVolumeDirtyBitField *self) {
  return self->shaderDirty;
}

//  writes the data member bool QCustomVolumeDirtyBitField::shaderDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QCustomVolumeDirtyBitField11shaderDirty(
    QCustomVolumeDirtyBitField *self,
    bool value) {
  self->shaderDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCustomVolumeDirtyBitField, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCustomVolumeDirtyBitField() {
  return new QMetaType(QMetaType::fromType<QCustomVolumeDirtyBitField>());
}
