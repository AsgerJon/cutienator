//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  QRhiReadbackDescription::QRhiReadbackDescription()
extern "C" Q_DECL_EXPORT
QRhiReadbackDescription *ritual_ZN23QRhiReadbackDescriptionC1Ev() {
  return new QRhiReadbackDescription();
}

//  QRhiReadbackDescription::QRhiReadbackDescription(QRhiTexture *texture)
extern "C" Q_DECL_EXPORT
QRhiReadbackDescription *ritual_ZN23QRhiReadbackDescriptionC1EP11QRhiTexture(
    QRhiTexture *texture) {
  return new QRhiReadbackDescription(texture);
}

//  QRhiTexture *QRhiReadbackDescription::texture() const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZNK23QRhiReadbackDescription7textureEv(
    const QRhiReadbackDescription *self) {
  return self->texture();
}

//  void QRhiReadbackDescription::setTexture(QRhiTexture *tex)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiReadbackDescription10setTextureEP11QRhiTexture(
    QRhiReadbackDescription *self,
    QRhiTexture *tex) {
  self->setTexture(tex);
}

//  int QRhiReadbackDescription::layer() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QRhiReadbackDescription5layerEv(
    const QRhiReadbackDescription *self) {
  return self->layer();
}

//  void QRhiReadbackDescription::setLayer(int layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiReadbackDescription8setLayerEi(
    QRhiReadbackDescription *self,
    int layer) {
  self->setLayer(layer);
}

//  int QRhiReadbackDescription::level() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QRhiReadbackDescription5levelEv(
    const QRhiReadbackDescription *self) {
  return self->level();
}

//  void QRhiReadbackDescription::setLevel(int level)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiReadbackDescription8setLevelEi(
    QRhiReadbackDescription *self,
    int level) {
  self->setLevel(level);
}

//  QRect QRhiReadbackDescription::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK23QRhiReadbackDescription4rectEv(
    const QRhiReadbackDescription *self) {
  return new QRect(self->rect());
}

//  void QRhiReadbackDescription::setRect(const QRect &rectangle)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiReadbackDescription7setRectERK5QRect(
    QRhiReadbackDescription *self,
    const QRect *rectangle) {
  self->setRect(*rectangle);
}

//  QRhiReadbackDescription::~QRhiReadbackDescription()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiReadbackDescriptionD1Ev(QRhiReadbackDescription *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiReadbackDescription::QRhiReadbackDescription(const
//      QRhiReadbackDescription &other)
extern "C" Q_DECL_EXPORT
QRhiReadbackDescription *ritual_ZN23QRhiReadbackDescriptionC1ERKS_(
    const QRhiReadbackDescription *other) {
  return new QRhiReadbackDescription(*other);
}

//  reads the data member QRhiTexture * QRhiReadbackDescription::m_texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_23QRhiReadbackDescription9m_texture(
    QRhiReadbackDescription *self) {
  return self->m_texture;
}

//  writes the data member QRhiTexture * QRhiReadbackDescription::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiReadbackDescription9m_texture(
    QRhiReadbackDescription *self,
    QRhiTexture *value) {
  self->m_texture = value;
}

//  reads the data member int QRhiReadbackDescription::m_layer
extern "C" Q_DECL_EXPORT
int ritual_get_23QRhiReadbackDescription7m_layer(
    QRhiReadbackDescription *self) {
  return self->m_layer;
}

//  writes the data member int QRhiReadbackDescription::m_layer
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiReadbackDescription7m_layer(
    QRhiReadbackDescription *self,
    int value) {
  self->m_layer = value;
}

//  reads the data member int QRhiReadbackDescription::m_level
extern "C" Q_DECL_EXPORT
int ritual_get_23QRhiReadbackDescription7m_level(
    QRhiReadbackDescription *self) {
  return self->m_level;
}

//  writes the data member int QRhiReadbackDescription::m_level
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiReadbackDescription7m_level(
    QRhiReadbackDescription *self,
    int value) {
  self->m_level = value;
}

//  reads the data member QRect QRhiReadbackDescription::m_rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_23QRhiReadbackDescription6m_rect(
    QRhiReadbackDescription *self) {
  return &self->m_rect;
}

//  writes the data member QRect QRhiReadbackDescription::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiReadbackDescription6m_rect(
    QRhiReadbackDescription *self,
    const QRect *value) {
  self->m_rect = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiReadbackDescription, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiReadbackDescription() {
  return new QMetaType(QMetaType::fromType<QRhiReadbackDescription>());
}
