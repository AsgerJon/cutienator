//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderray_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderray_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>

//  QSSGRenderRay::IntersectionResult::IntersectionResult()
extern "C" Q_DECL_EXPORT
QSSGRenderRay::IntersectionResult *ritual_ZN13QSSGRenderRay18IntersectionResultC1Ev() {
  return new QSSGRenderRay::IntersectionResult();
}

//  QSSGRenderRay::IntersectionResult::IntersectionResult(float rl, const
//      QVector2D &relxy, const QVector3D &scenePosition, const QVector3D
//      &localPosition, const QVector3D &normal, const QVector3D
//      &sceneNormal)
extern "C" Q_DECL_EXPORT
QSSGRenderRay::IntersectionResult *ritual_ZN13QSSGRenderRay18IntersectionResultC1EfRK9QVector2DRK9QVector3DS6_S6_S6_(
    float rl,
    const QVector2D *relxy,
    const QVector3D *scenePosition,
    const QVector3D *localPosition,
    const QVector3D *normal,
    const QVector3D *sceneNormal) {
  return new QSSGRenderRay::IntersectionResult(
      rl,
      *relxy,
      *scenePosition,
      *localPosition,
      *normal,
      *sceneNormal);
}

//  QSSGRenderRay::IntersectionResult::~IntersectionResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGRenderRay18IntersectionResultD1Ev(
    QSSGRenderRay::IntersectionResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderRay::IntersectionResult::IntersectionResult(const
//      QSSGRenderRay::IntersectionResult &other)
extern "C" Q_DECL_EXPORT
QSSGRenderRay::IntersectionResult *ritual_ZN13QSSGRenderRay18IntersectionResultC1ERKS0_(
    const QSSGRenderRay::IntersectionResult *other) {
  return new QSSGRenderRay::IntersectionResult(*other);
}

//  reads the data member bool QSSGRenderRay::IntersectionResult::intersects
extern "C" Q_DECL_EXPORT
bool ritual_get_13QSSGRenderRay18IntersectionResult10intersects(
    QSSGRenderRay::IntersectionResult *self) {
  return self->intersects;
}

//  writes the data member bool QSSGRenderRay::IntersectionResult::intersects
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRenderRay18IntersectionResult10intersects(
    QSSGRenderRay::IntersectionResult *self,
    bool value) {
  self->intersects = value;
}

//  reads the data member float
//      QSSGRenderRay::IntersectionResult::rayLengthSquared
extern "C" Q_DECL_EXPORT
float ritual_get_13QSSGRenderRay18IntersectionResult16rayLengthSquared(
    QSSGRenderRay::IntersectionResult *self) {
  return self->rayLengthSquared;
}

//  writes the data member float
//      QSSGRenderRay::IntersectionResult::rayLengthSquared
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRenderRay18IntersectionResult16rayLengthSquared(
    QSSGRenderRay::IntersectionResult *self,
    float value) {
  self->rayLengthSquared = value;
}

//  reads the data member QVector2D QSSGRenderRay::IntersectionResult::relXY
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_13QSSGRenderRay18IntersectionResult5relXY(
    QSSGRenderRay::IntersectionResult *self) {
  return &self->relXY;
}

//  writes the data member QVector2D QSSGRenderRay::IntersectionResult::relXY
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRenderRay18IntersectionResult5relXY(
    QSSGRenderRay::IntersectionResult *self,
    const QVector2D *value) {
  self->relXY = *value;
}

//  reads the data member QVector3D
//      QSSGRenderRay::IntersectionResult::scenePosition
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13QSSGRenderRay18IntersectionResult13scenePosition(
    QSSGRenderRay::IntersectionResult *self) {
  return &self->scenePosition;
}

//  writes the data member QVector3D
//      QSSGRenderRay::IntersectionResult::scenePosition
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRenderRay18IntersectionResult13scenePosition(
    QSSGRenderRay::IntersectionResult *self,
    const QVector3D *value) {
  self->scenePosition = *value;
}

//  reads the data member QVector3D
//      QSSGRenderRay::IntersectionResult::localPosition
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13QSSGRenderRay18IntersectionResult13localPosition(
    QSSGRenderRay::IntersectionResult *self) {
  return &self->localPosition;
}

//  writes the data member QVector3D
//      QSSGRenderRay::IntersectionResult::localPosition
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRenderRay18IntersectionResult13localPosition(
    QSSGRenderRay::IntersectionResult *self,
    const QVector3D *value) {
  self->localPosition = *value;
}

//  reads the data member QVector3D
//      QSSGRenderRay::IntersectionResult::faceNormal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13QSSGRenderRay18IntersectionResult10faceNormal(
    QSSGRenderRay::IntersectionResult *self) {
  return &self->faceNormal;
}

//  writes the data member QVector3D
//      QSSGRenderRay::IntersectionResult::faceNormal
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRenderRay18IntersectionResult10faceNormal(
    QSSGRenderRay::IntersectionResult *self,
    const QVector3D *value) {
  self->faceNormal = *value;
}

//  reads the data member QVector3D
//      QSSGRenderRay::IntersectionResult::sceneFaceNormal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13QSSGRenderRay18IntersectionResult15sceneFaceNormal(
    QSSGRenderRay::IntersectionResult *self) {
  return &self->sceneFaceNormal;
}

//  writes the data member QVector3D
//      QSSGRenderRay::IntersectionResult::sceneFaceNormal
extern "C" Q_DECL_EXPORT
void ritual_set_13QSSGRenderRay18IntersectionResult15sceneFaceNormal(
    QSSGRenderRay::IntersectionResult *self,
    const QVector3D *value) {
  self->sceneFaceNormal = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGRenderRay::IntersectionResult>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderRay::IntersectionResult> *ritual_list_make_QSSGRenderRay__IntersectionResult() {
  return new QList<QSSGRenderRay::IntersectionResult>();
}

//  void QList<QSSGRenderRay::IntersectionResult>::append(const
//      QSSGRenderRay::IntersectionResult &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderRay__IntersectionResult(
    QList<QSSGRenderRay::IntersectionResult> *self,
    const QSSGRenderRay::IntersectionResult *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGRenderRay::IntersectionResult>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderRay__IntersectionResult(
    const QList<QSSGRenderRay::IntersectionResult> *self) {
  return self->size();
}

//  const QSSGRenderRay::IntersectionResult
//      &QList<QSSGRenderRay::IntersectionResult>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRenderRay::IntersectionResult *ritual_list_at_QSSGRenderRay__IntersectionResult(
    const QList<QSSGRenderRay::IntersectionResult> *self,
    long long index) {
  return new QSSGRenderRay::IntersectionResult(self->at(index));
}

//  QList<QSSGRenderRay::IntersectionResult>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderRay__IntersectionResult(
    QList<QSSGRenderRay::IntersectionResult> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderRay::IntersectionResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderRay_IntersectionResult() {
  return new QMetaType(QMetaType::fromType<QSSGRenderRay::IntersectionResult>());
}

//  the QMetaType of QList<QSSGRenderRay::IntersectionResult>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderRay__IntersectionResult() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderRay::IntersectionResult>>());
}

//  the QMetaSequence of QList<QSSGRenderRay::IntersectionResult>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderRay__IntersectionResult() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderRay::IntersectionResult>>());
}
