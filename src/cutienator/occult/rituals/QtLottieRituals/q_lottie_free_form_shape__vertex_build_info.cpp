//  Written by dev_tooling.RitualGenerator from the records of
//  QtLottie/6.12.0/QtLottie/private/qlottiefreeformshape_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtLottie/QtLottie>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottiefreeformshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qjsonarray.h>

//  QLottieFreeFormShape::VertexBuildInfo::VertexBuildInfo()
extern "C" Q_DECL_EXPORT
QLottieFreeFormShape::VertexBuildInfo *ritual_ZN20QLottieFreeFormShape15VertexBuildInfoC1Ev() {
  return new QLottieFreeFormShape::VertexBuildInfo();
}

//  reads the data member QJsonArray
//      QLottieFreeFormShape::VertexBuildInfo::posKeyframes
extern "C" Q_DECL_EXPORT
QJsonArray *ritual_get_20QLottieFreeFormShape15VertexBuildInfo12posKeyframes(
    QLottieFreeFormShape::VertexBuildInfo *self) {
  return &self->posKeyframes;
}

//  writes the data member QJsonArray
//      QLottieFreeFormShape::VertexBuildInfo::posKeyframes
extern "C" Q_DECL_EXPORT
void ritual_set_20QLottieFreeFormShape15VertexBuildInfo12posKeyframes(
    QLottieFreeFormShape::VertexBuildInfo *self,
    const QJsonArray *value) {
  self->posKeyframes = *value;
}

//  reads the data member QJsonArray
//      QLottieFreeFormShape::VertexBuildInfo::ciKeyframes
extern "C" Q_DECL_EXPORT
QJsonArray *ritual_get_20QLottieFreeFormShape15VertexBuildInfo11ciKeyframes(
    QLottieFreeFormShape::VertexBuildInfo *self) {
  return &self->ciKeyframes;
}

//  writes the data member QJsonArray
//      QLottieFreeFormShape::VertexBuildInfo::ciKeyframes
extern "C" Q_DECL_EXPORT
void ritual_set_20QLottieFreeFormShape15VertexBuildInfo11ciKeyframes(
    QLottieFreeFormShape::VertexBuildInfo *self,
    const QJsonArray *value) {
  self->ciKeyframes = *value;
}

//  reads the data member QJsonArray
//      QLottieFreeFormShape::VertexBuildInfo::coKeyframes
extern "C" Q_DECL_EXPORT
QJsonArray *ritual_get_20QLottieFreeFormShape15VertexBuildInfo11coKeyframes(
    QLottieFreeFormShape::VertexBuildInfo *self) {
  return &self->coKeyframes;
}

//  writes the data member QJsonArray
//      QLottieFreeFormShape::VertexBuildInfo::coKeyframes
extern "C" Q_DECL_EXPORT
void ritual_set_20QLottieFreeFormShape15VertexBuildInfo11coKeyframes(
    QLottieFreeFormShape::VertexBuildInfo *self,
    const QJsonArray *value) {
  self->coKeyframes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QLottieFreeFormShape::VertexBuildInfo::~VertexBuildInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QLottieFreeFormShape15VertexBuildInfoD1Ev(
    QLottieFreeFormShape::VertexBuildInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLottieFreeFormShape::VertexBuildInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLottieFreeFormShape_VertexBuildInfo() {
  return new QMetaType(QMetaType::fromType<QLottieFreeFormShape::VertexBuildInfo>());
}
