//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshadergenerator_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshadergenerator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QByteArray Qt3DRender::QShaderGenerator::createShaderCode(const
//      QStringList &enabledLayers) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10Qt3DRender16QShaderGenerator16createShaderCodeERK5QListI7QStringE(
    const Qt3DRender::QShaderGenerator *self,
    const QList<QString> *enabledLayers) {
  return new QByteArray(self->createShaderCode(*enabledLayers));
}

//  Qt3DRender::QShaderGenerator::~QShaderGenerator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender16QShaderGeneratorD1Ev(
    Qt3DRender::QShaderGenerator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/private/qshadergraph_p.h>
#include <Qt3DRender/private/qshaderformat_p.h>

//  Qt3DRender::QShaderGenerator::QShaderGenerator()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGenerator *ritual_ZN10Qt3DRender16QShaderGeneratorC1Ev() {
  return new Qt3DRender::QShaderGenerator();
}

//  Qt3DRender::QShaderGenerator::QShaderGenerator(const
//      Qt3DRender::QShaderGenerator &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGenerator *ritual_ZN10Qt3DRender16QShaderGeneratorC1ERKS0_(
    const Qt3DRender::QShaderGenerator *other) {
  return new Qt3DRender::QShaderGenerator(*other);
}

//  reads the data member QShaderGraph Qt3DRender::QShaderGenerator::graph
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderGraph *ritual_get_10Qt3DRender16QShaderGenerator5graph(
    Qt3DRender::QShaderGenerator *self) {
  return &self->graph;
}

//  writes the data member QShaderGraph Qt3DRender::QShaderGenerator::graph
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender16QShaderGenerator5graph(
    Qt3DRender::QShaderGenerator *self,
    const Qt3DRender::QShaderGraph *value) {
  self->graph = *value;
}

//  reads the data member QShaderFormat Qt3DRender::QShaderGenerator::format
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderFormat *ritual_get_10Qt3DRender16QShaderGenerator6format(
    Qt3DRender::QShaderGenerator *self) {
  return &self->format;
}

//  writes the data member QShaderFormat Qt3DRender::QShaderGenerator::format
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender16QShaderGenerator6format(
    Qt3DRender::QShaderGenerator *self,
    const Qt3DRender::QShaderFormat *value) {
  self->format = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderGenerator, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderGenerator() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderGenerator>());
}
