//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgflatcolormaterial.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgflatcolormaterial.h>
#include <QtGui/qcolor.h>

//  QSGFlatColorMaterial::QSGFlatColorMaterial()
extern "C" Q_DECL_EXPORT
QSGFlatColorMaterial *ritual_ZN20QSGFlatColorMaterialC1Ev() {
  return new QSGFlatColorMaterial();
}

//  QSGMaterialType *QSGFlatColorMaterial::type() const
extern "C" Q_DECL_EXPORT
QSGMaterialType *ritual_ZNK20QSGFlatColorMaterial4typeEv(
    const QSGFlatColorMaterial *self) {
  return self->type();
}

//  QSGMaterialShader
//      *QSGFlatColorMaterial::createShader(QSGRendererInterface::RenderMode
//      renderMode) const
extern "C" Q_DECL_EXPORT
QSGMaterialShader *ritual_ZNK20QSGFlatColorMaterial12createShaderEN20QSGRendererInterface10RenderModeE(
    const QSGFlatColorMaterial *self,
    QSGRendererInterface::RenderMode renderMode) {
  return self->createShader(renderMode);
}

//  void QSGFlatColorMaterial::setColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSGFlatColorMaterial8setColorERK6QColor(
    QSGFlatColorMaterial *self,
    const QColor *color) {
  self->setColor(*color);
}

//  const QColor &QSGFlatColorMaterial::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK20QSGFlatColorMaterial5colorEv(
    const QSGFlatColorMaterial *self) {
  return new QColor(self->color());
}

//  int QSGFlatColorMaterial::compare(const QSGMaterial *other) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QSGFlatColorMaterial7compareEPK11QSGMaterial(
    const QSGFlatColorMaterial *self,
    const QSGMaterial *other) {
  return self->compare(other);
}

//  QSGMaterialType *QSGFlatColorMaterial::type() const
extern "C" Q_DECL_EXPORT
QSGMaterialType *ritual_own_ZNK20QSGFlatColorMaterial4typeEv(
    const QSGFlatColorMaterial *self) {
  return self->QSGFlatColorMaterial::type();
}

//  QSGMaterialShader
//      *QSGFlatColorMaterial::createShader(QSGRendererInterface::RenderMode
//      renderMode) const
extern "C" Q_DECL_EXPORT
QSGMaterialShader *ritual_own_ZNK20QSGFlatColorMaterial12createShaderEN20QSGRendererInterface10RenderModeE(
    const QSGFlatColorMaterial *self,
    QSGRendererInterface::RenderMode renderMode) {
  return self->QSGFlatColorMaterial::createShader(renderMode);
}

//  int QSGFlatColorMaterial::compare(const QSGMaterial *other) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20QSGFlatColorMaterial7compareEPK11QSGMaterial(
    const QSGFlatColorMaterial *self,
    const QSGMaterial *other) {
  return self->QSGFlatColorMaterial::compare(other);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QColor QSGFlatColorMaterial::m_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QSGFlatColorMaterial7m_color(
    QSGFlatColorMaterial *self) {
  return &self->m_color;
}

//  writes the data member QColor QSGFlatColorMaterial::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_20QSGFlatColorMaterial7m_color(
    QSGFlatColorMaterial *self,
    const QColor *value) {
  self->m_color = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGFlatColorMaterial, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGFlatColorMaterial() {
  return new QMetaType(QMetaType::fromType<QSGFlatColorMaterial>());
}
