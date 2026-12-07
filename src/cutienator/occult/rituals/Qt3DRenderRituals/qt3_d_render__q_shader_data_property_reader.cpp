//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshaderdata_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshaderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>

//  QVariant Qt3DRender::QShaderDataPropertyReader::readProperty(const
//      QVariant &v)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN10Qt3DRender25QShaderDataPropertyReader12readPropertyERK8QVariant(
    Qt3DRender::QShaderDataPropertyReader *self,
    const QVariant *v) {
  return new QVariant(self->readProperty(*v));
}

//  Qt3DRender::QShaderDataPropertyReader::~QShaderDataPropertyReader()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender25QShaderDataPropertyReaderD1Ev(
    Qt3DRender::QShaderDataPropertyReader *self) {
  delete self;
}

//  QVariant Qt3DRender::QShaderDataPropertyReader::readProperty(const
//      QVariant &v)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN10Qt3DRender25QShaderDataPropertyReader12readPropertyERK8QVariant(
    Qt3DRender::QShaderDataPropertyReader *self,
    const QVariant *v) {
  return new QVariant(
      self->Qt3DRender::QShaderDataPropertyReader::readProperty(
          *v));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QShaderDataPropertyReader::QShaderDataPropertyReader()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderDataPropertyReader *ritual_ZN10Qt3DRender25QShaderDataPropertyReaderC1Ev() {
  return new Qt3DRender::QShaderDataPropertyReader();
}

//  Qt3DRender::QShaderDataPropertyReader::QShaderDataPropertyReader(const
//      Qt3DRender::QShaderDataPropertyReader &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderDataPropertyReader *ritual_ZN10Qt3DRender25QShaderDataPropertyReaderC1ERKS0_(
    const Qt3DRender::QShaderDataPropertyReader *other) {
  return new Qt3DRender::QShaderDataPropertyReader(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderDataPropertyReader, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderDataPropertyReader() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderDataPropertyReader>());
}
