//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qbackingstoredefaultcompositor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qbackingstoredefaultcompositor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QBackingStoreDefaultCompositor::PerQuadData::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QBackingStoreDefaultCompositor11PerQuadData7isValidEv(
    const QBackingStoreDefaultCompositor::PerQuadData *self) {
  return self->isValid();
}

//  void QBackingStoreDefaultCompositor::PerQuadData::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QBackingStoreDefaultCompositor11PerQuadData5resetEv(
    QBackingStoreDefaultCompositor::PerQuadData *self) {
  self->reset();
}

//  QBackingStoreDefaultCompositor::PerQuadData::PerQuadData()
extern "C" Q_DECL_EXPORT
QBackingStoreDefaultCompositor::PerQuadData *ritual_ZN30QBackingStoreDefaultCompositor11PerQuadDataC1Ev() {
  return new QBackingStoreDefaultCompositor::PerQuadData();
}

//  reads the data member QRhiBuffer *
//      QBackingStoreDefaultCompositor::PerQuadData::ubuf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_30QBackingStoreDefaultCompositor11PerQuadData4ubuf(
    QBackingStoreDefaultCompositor::PerQuadData *self) {
  return self->ubuf;
}

//  writes the data member QRhiBuffer *
//      QBackingStoreDefaultCompositor::PerQuadData::ubuf
extern "C" Q_DECL_EXPORT
void ritual_set_30QBackingStoreDefaultCompositor11PerQuadData4ubuf(
    QBackingStoreDefaultCompositor::PerQuadData *self,
    QRhiBuffer *value) {
  self->ubuf = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QBackingStoreDefaultCompositor::PerQuadData::srb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_30QBackingStoreDefaultCompositor11PerQuadData3srb(
    QBackingStoreDefaultCompositor::PerQuadData *self) {
  return self->srb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QBackingStoreDefaultCompositor::PerQuadData::srb
extern "C" Q_DECL_EXPORT
void ritual_set_30QBackingStoreDefaultCompositor11PerQuadData3srb(
    QBackingStoreDefaultCompositor::PerQuadData *self,
    QRhiShaderResourceBindings *value) {
  self->srb = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QBackingStoreDefaultCompositor::PerQuadData::srbExtra
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_30QBackingStoreDefaultCompositor11PerQuadData8srbExtra(
    QBackingStoreDefaultCompositor::PerQuadData *self) {
  return self->srbExtra;
}

//  writes the data member QRhiShaderResourceBindings *
//      QBackingStoreDefaultCompositor::PerQuadData::srbExtra
extern "C" Q_DECL_EXPORT
void ritual_set_30QBackingStoreDefaultCompositor11PerQuadData8srbExtra(
    QBackingStoreDefaultCompositor::PerQuadData *self,
    QRhiShaderResourceBindings *value) {
  self->srbExtra = value;
}

//  reads the data member QRhiTexture *
//      QBackingStoreDefaultCompositor::PerQuadData::lastUsedTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_30QBackingStoreDefaultCompositor11PerQuadData15lastUsedTexture(
    QBackingStoreDefaultCompositor::PerQuadData *self) {
  return self->lastUsedTexture;
}

//  writes the data member QRhiTexture *
//      QBackingStoreDefaultCompositor::PerQuadData::lastUsedTexture
extern "C" Q_DECL_EXPORT
void ritual_set_30QBackingStoreDefaultCompositor11PerQuadData15lastUsedTexture(
    QBackingStoreDefaultCompositor::PerQuadData *self,
    QRhiTexture *value) {
  self->lastUsedTexture = value;
}

//  reads the data member QRhiTexture *
//      QBackingStoreDefaultCompositor::PerQuadData::lastUsedTextureExtra
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_30QBackingStoreDefaultCompositor11PerQuadData20lastUsedTextureExtra(
    QBackingStoreDefaultCompositor::PerQuadData *self) {
  return self->lastUsedTextureExtra;
}

//  writes the data member QRhiTexture *
//      QBackingStoreDefaultCompositor::PerQuadData::lastUsedTextureExtra
extern "C" Q_DECL_EXPORT
void ritual_set_30QBackingStoreDefaultCompositor11PerQuadData20lastUsedTextureExtra(
    QBackingStoreDefaultCompositor::PerQuadData *self,
    QRhiTexture *value) {
  self->lastUsedTextureExtra = value;
}

//  reads the data member QRhiSampler::Filter
//      QBackingStoreDefaultCompositor::PerQuadData::lastUsedFilter
extern "C" Q_DECL_EXPORT
QRhiSampler::Filter ritual_get_30QBackingStoreDefaultCompositor11PerQuadData14lastUsedFilter(
    QBackingStoreDefaultCompositor::PerQuadData *self) {
  return self->lastUsedFilter;
}

//  writes the data member QRhiSampler::Filter
//      QBackingStoreDefaultCompositor::PerQuadData::lastUsedFilter
extern "C" Q_DECL_EXPORT
void ritual_set_30QBackingStoreDefaultCompositor11PerQuadData14lastUsedFilter(
    QBackingStoreDefaultCompositor::PerQuadData *self,
    QRhiSampler::Filter value) {
  self->lastUsedFilter = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QBackingStoreDefaultCompositor::PerQuadData::~PerQuadData()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QBackingStoreDefaultCompositor11PerQuadDataD1Ev(
    QBackingStoreDefaultCompositor::PerQuadData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBackingStoreDefaultCompositor::PerQuadData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBackingStoreDefaultCompositor_PerQuadData() {
  return new QMetaType(QMetaType::fromType<QBackingStoreDefaultCompositor::PerQuadData>());
}
