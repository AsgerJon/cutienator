//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dpickresult_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dpickresult_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtCore/qlist.h>

//  QQuick3DPickResult::QQuick3DPickResult()
extern "C" Q_DECL_EXPORT
QQuick3DPickResult *ritual_ZN18QQuick3DPickResultC1Ev() {
  return new QQuick3DPickResult();
}

//  QQuick3DPickResult::QQuick3DPickResult(QQuick3DModel *hitObject, float
//      distanceFromCamera, const QVector2D &uvPosition, const QVector3D
//      &scenePosition, const QVector3D &position, const QVector3D &normal,
//      const QVector3D &sceneNormal, int instanceIndex, QQuickItem *itemHit)
extern "C" Q_DECL_EXPORT
QQuick3DPickResult *ritual_ZN18QQuick3DPickResultC1EP13QQuick3DModelfRK9QVector2DRK9QVector3DS7_S7_S7_iP10QQuickItem(
    QQuick3DModel *hitObject,
    float distanceFromCamera,
    const QVector2D *uvPosition,
    const QVector3D *scenePosition,
    const QVector3D *position,
    const QVector3D *normal,
    const QVector3D *sceneNormal,
    int instanceIndex,
    QQuickItem *itemHit) {
  return new QQuick3DPickResult(
      hitObject,
      distanceFromCamera,
      *uvPosition,
      *scenePosition,
      *position,
      *normal,
      *sceneNormal,
      instanceIndex,
      itemHit);
}

//  QQuick3DPickResult::QQuick3DPickResult(QQuickItem *itemHit, float
//      distanceFromCamera, const QVector2D &uvPosition, const QVector3D
//      &scenePosition, const QVector3D &position, const QVector3D
//      &sceneNormal)
extern "C" Q_DECL_EXPORT
QQuick3DPickResult *ritual_ZN18QQuick3DPickResultC1EP10QQuickItemfRK9QVector2DRK9QVector3DS7_S7_(
    QQuickItem *itemHit,
    float distanceFromCamera,
    const QVector2D *uvPosition,
    const QVector3D *scenePosition,
    const QVector3D *position,
    const QVector3D *sceneNormal) {
  return new QQuick3DPickResult(
      itemHit,
      distanceFromCamera,
      *uvPosition,
      *scenePosition,
      *position,
      *sceneNormal);
}

//  QQuick3DModel *QQuick3DPickResult::objectHit() const
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_ZNK18QQuick3DPickResult9objectHitEv(
    const QQuick3DPickResult *self) {
  return self->objectHit();
}

//  float QQuick3DPickResult::distance() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK18QQuick3DPickResult8distanceEv(
    const QQuick3DPickResult *self) {
  return self->distance();
}

//  QVector2D QQuick3DPickResult::uvPosition() const
extern "C" Q_DECL_EXPORT
QVector2D *ritual_ZNK18QQuick3DPickResult10uvPositionEv(
    const QQuick3DPickResult *self) {
  return new QVector2D(self->uvPosition());
}

//  QVector3D QQuick3DPickResult::scenePosition() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK18QQuick3DPickResult13scenePositionEv(
    const QQuick3DPickResult *self) {
  return new QVector3D(self->scenePosition());
}

//  QVector3D QQuick3DPickResult::position() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK18QQuick3DPickResult8positionEv(
    const QQuick3DPickResult *self) {
  return new QVector3D(self->position());
}

//  QVector3D QQuick3DPickResult::normal() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK18QQuick3DPickResult6normalEv(
    const QQuick3DPickResult *self) {
  return new QVector3D(self->normal());
}

//  QVector3D QQuick3DPickResult::sceneNormal() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK18QQuick3DPickResult11sceneNormalEv(
    const QQuick3DPickResult *self) {
  return new QVector3D(self->sceneNormal());
}

//  int QQuick3DPickResult::instanceIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQuick3DPickResult13instanceIndexEv(
    const QQuick3DPickResult *self) {
  return self->instanceIndex();
}

//  QQuickItem *QQuick3DPickResult::itemHit() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK18QQuick3DPickResult7itemHitEv(
    const QQuick3DPickResult *self) {
  return self->itemHit();
}

//  QQuick3DPickResultEnums::HitType QQuick3DPickResult::hitType() const
extern "C" Q_DECL_EXPORT
QQuick3DPickResultEnums::HitType ritual_ZNK18QQuick3DPickResult7hitTypeEv(
    const QQuick3DPickResult *self) {
  return self->hitType();
}

//  QQuick3DPickResult::~QQuick3DPickResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuick3DPickResultD1Ev(QQuick3DPickResult *self) {
  delete self;
}

//  QList<QQuick3DPickResult>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DPickResult> *ritual_list_make_QQuick3DPickResult() {
  return new QList<QQuick3DPickResult>();
}

//  void QList<QQuick3DPickResult>::append(const QQuick3DPickResult &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DPickResult(
    QList<QQuick3DPickResult> *self,
    const QQuick3DPickResult *element) {
  self->append(*element);
}

//  qsizetype QList<QQuick3DPickResult>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DPickResult(
    const QList<QQuick3DPickResult> *self) {
  return self->size();
}

//  const QQuick3DPickResult &QList<QQuick3DPickResult>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuick3DPickResult *ritual_list_at_QQuick3DPickResult(
    const QList<QQuick3DPickResult> *self,
    long long index) {
  return new QQuick3DPickResult(self->at(index));
}

//  QList<QQuick3DPickResult>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DPickResult(QList<QQuick3DPickResult> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DPickResult::QQuick3DPickResult(const QQuick3DPickResult &other)
extern "C" Q_DECL_EXPORT
QQuick3DPickResult *ritual_ZN18QQuick3DPickResultC1ERKS_(
    const QQuick3DPickResult *other) {
  return new QQuick3DPickResult(*other);
}

//  reads the data member QQuick3DModel * QQuick3DPickResult::m_objectHit
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_18QQuick3DPickResult11m_objectHit(
    QQuick3DPickResult *self) {
  return self->m_objectHit;
}

//  writes the data member QQuick3DModel * QQuick3DPickResult::m_objectHit
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DPickResult11m_objectHit(
    QQuick3DPickResult *self,
    QQuick3DModel *value) {
  self->m_objectHit = value;
}

//  reads the data member float QQuick3DPickResult::m_distance
extern "C" Q_DECL_EXPORT
float ritual_get_18QQuick3DPickResult10m_distance(QQuick3DPickResult *self) {
  return self->m_distance;
}

//  writes the data member float QQuick3DPickResult::m_distance
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DPickResult10m_distance(
    QQuick3DPickResult *self,
    float value) {
  self->m_distance = value;
}

//  reads the data member QVector2D QQuick3DPickResult::m_uvPosition
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_18QQuick3DPickResult12m_uvPosition(
    QQuick3DPickResult *self) {
  return &self->m_uvPosition;
}

//  writes the data member QVector2D QQuick3DPickResult::m_uvPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DPickResult12m_uvPosition(
    QQuick3DPickResult *self,
    const QVector2D *value) {
  self->m_uvPosition = *value;
}

//  reads the data member QVector3D QQuick3DPickResult::m_scenePosition
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_18QQuick3DPickResult15m_scenePosition(
    QQuick3DPickResult *self) {
  return &self->m_scenePosition;
}

//  writes the data member QVector3D QQuick3DPickResult::m_scenePosition
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DPickResult15m_scenePosition(
    QQuick3DPickResult *self,
    const QVector3D *value) {
  self->m_scenePosition = *value;
}

//  reads the data member QVector3D QQuick3DPickResult::m_position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_18QQuick3DPickResult10m_position(
    QQuick3DPickResult *self) {
  return &self->m_position;
}

//  writes the data member QVector3D QQuick3DPickResult::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DPickResult10m_position(
    QQuick3DPickResult *self,
    const QVector3D *value) {
  self->m_position = *value;
}

//  reads the data member QVector3D QQuick3DPickResult::m_normal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_18QQuick3DPickResult8m_normal(
    QQuick3DPickResult *self) {
  return &self->m_normal;
}

//  writes the data member QVector3D QQuick3DPickResult::m_normal
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DPickResult8m_normal(
    QQuick3DPickResult *self,
    const QVector3D *value) {
  self->m_normal = *value;
}

//  reads the data member QVector3D QQuick3DPickResult::m_sceneNormal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_18QQuick3DPickResult13m_sceneNormal(
    QQuick3DPickResult *self) {
  return &self->m_sceneNormal;
}

//  writes the data member QVector3D QQuick3DPickResult::m_sceneNormal
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DPickResult13m_sceneNormal(
    QQuick3DPickResult *self,
    const QVector3D *value) {
  self->m_sceneNormal = *value;
}

//  reads the data member int QQuick3DPickResult::m_instanceIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18QQuick3DPickResult15m_instanceIndex(
    QQuick3DPickResult *self) {
  return self->m_instanceIndex;
}

//  writes the data member int QQuick3DPickResult::m_instanceIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DPickResult15m_instanceIndex(
    QQuick3DPickResult *self,
    int value) {
  self->m_instanceIndex = value;
}

//  reads the data member QQuickItem * QQuick3DPickResult::m_itemHit
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_18QQuick3DPickResult9m_itemHit(
    QQuick3DPickResult *self) {
  return self->m_itemHit;
}

//  writes the data member QQuickItem * QQuick3DPickResult::m_itemHit
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DPickResult9m_itemHit(
    QQuick3DPickResult *self,
    QQuickItem *value) {
  self->m_itemHit = value;
}

//  reads the data member QQuick3DPickResultEnums::HitType
//      QQuick3DPickResult::m_hitType
extern "C" Q_DECL_EXPORT
QQuick3DPickResultEnums::HitType ritual_get_18QQuick3DPickResult9m_hitType(
    QQuick3DPickResult *self) {
  return self->m_hitType;
}

//  writes the data member QQuick3DPickResultEnums::HitType
//      QQuick3DPickResult::m_hitType
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuick3DPickResult9m_hitType(
    QQuick3DPickResult *self,
    QQuick3DPickResultEnums::HitType value) {
  self->m_hitType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DPickResult, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DPickResult() {
  return new QMetaType(QMetaType::fromType<QQuick3DPickResult>());
}

//  the meta-object moc wrote for QQuick3DPickResult, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DPickResult() {
  return &QQuick3DPickResult::staticMetaObject;
}

//  the QMetaType of QList<QQuick3DPickResult>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DPickResult() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DPickResult>>());
}

//  the QMetaSequence of QList<QQuick3DPickResult>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DPickResult() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DPickResult>>());
}
