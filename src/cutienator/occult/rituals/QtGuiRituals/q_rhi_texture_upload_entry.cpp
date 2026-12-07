//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiTextureUploadEntry::QRhiTextureUploadEntry()
extern "C" Q_DECL_EXPORT
QRhiTextureUploadEntry *ritual_ZN22QRhiTextureUploadEntryC1Ev() {
  return new QRhiTextureUploadEntry();
}

//  QRhiTextureUploadEntry::QRhiTextureUploadEntry(int layer, int level,
//      const QRhiTextureSubresourceUploadDescription &desc)
extern "C" Q_DECL_EXPORT
QRhiTextureUploadEntry *ritual_ZN22QRhiTextureUploadEntryC1EiiRK39QRhiTextureSubresourceUploadDescription(
    int layer,
    int level,
    const QRhiTextureSubresourceUploadDescription *desc) {
  return new QRhiTextureUploadEntry(layer, level, *desc);
}

//  int QRhiTextureUploadEntry::layer() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QRhiTextureUploadEntry5layerEv(
    const QRhiTextureUploadEntry *self) {
  return self->layer();
}

//  void QRhiTextureUploadEntry::setLayer(int layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRhiTextureUploadEntry8setLayerEi(
    QRhiTextureUploadEntry *self,
    int layer) {
  self->setLayer(layer);
}

//  int QRhiTextureUploadEntry::level() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QRhiTextureUploadEntry5levelEv(
    const QRhiTextureUploadEntry *self) {
  return self->level();
}

//  void QRhiTextureUploadEntry::setLevel(int level)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRhiTextureUploadEntry8setLevelEi(
    QRhiTextureUploadEntry *self,
    int level) {
  self->setLevel(level);
}

//  QRhiTextureSubresourceUploadDescription
//      QRhiTextureUploadEntry::description() const
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *ritual_ZNK22QRhiTextureUploadEntry11descriptionEv(
    const QRhiTextureUploadEntry *self) {
  return new QRhiTextureSubresourceUploadDescription(self->description());
}

//  void QRhiTextureUploadEntry::setDescription(const
//      QRhiTextureSubresourceUploadDescription &desc)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRhiTextureUploadEntry14setDescriptionERK39QRhiTextureSubresourceUploadDescription(
    QRhiTextureUploadEntry *self,
    const QRhiTextureSubresourceUploadDescription *desc) {
  self->setDescription(*desc);
}

//  QRhiTextureUploadEntry::~QRhiTextureUploadEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QRhiTextureUploadEntryD1Ev(QRhiTextureUploadEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiTextureUploadEntry::QRhiTextureUploadEntry(const
//      QRhiTextureUploadEntry &other)
extern "C" Q_DECL_EXPORT
QRhiTextureUploadEntry *ritual_ZN22QRhiTextureUploadEntryC1ERKS_(
    const QRhiTextureUploadEntry *other) {
  return new QRhiTextureUploadEntry(*other);
}

//  reads the data member int QRhiTextureUploadEntry::m_layer
extern "C" Q_DECL_EXPORT
int ritual_get_22QRhiTextureUploadEntry7m_layer(
    QRhiTextureUploadEntry *self) {
  return self->m_layer;
}

//  writes the data member int QRhiTextureUploadEntry::m_layer
extern "C" Q_DECL_EXPORT
void ritual_set_22QRhiTextureUploadEntry7m_layer(
    QRhiTextureUploadEntry *self,
    int value) {
  self->m_layer = value;
}

//  reads the data member int QRhiTextureUploadEntry::m_level
extern "C" Q_DECL_EXPORT
int ritual_get_22QRhiTextureUploadEntry7m_level(
    QRhiTextureUploadEntry *self) {
  return self->m_level;
}

//  writes the data member int QRhiTextureUploadEntry::m_level
extern "C" Q_DECL_EXPORT
void ritual_set_22QRhiTextureUploadEntry7m_level(
    QRhiTextureUploadEntry *self,
    int value) {
  self->m_level = value;
}

//  reads the data member QRhiTextureSubresourceUploadDescription
//      QRhiTextureUploadEntry::m_desc
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *ritual_get_22QRhiTextureUploadEntry6m_desc(
    QRhiTextureUploadEntry *self) {
  return &self->m_desc;
}

//  writes the data member QRhiTextureSubresourceUploadDescription
//      QRhiTextureUploadEntry::m_desc
extern "C" Q_DECL_EXPORT
void ritual_set_22QRhiTextureUploadEntry6m_desc(
    QRhiTextureUploadEntry *self,
    const QRhiTextureSubresourceUploadDescription *value) {
  self->m_desc = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiTextureUploadEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiTextureUploadEntry() {
  return new QMetaType(QMetaType::fromType<QRhiTextureUploadEntry>());
}
