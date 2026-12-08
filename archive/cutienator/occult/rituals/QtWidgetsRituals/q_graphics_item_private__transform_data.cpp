//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicsitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtransform.h>

//  QGraphicsItemPrivate::TransformData::TransformData()
extern "C" Q_DECL_EXPORT
QGraphicsItemPrivate::TransformData *ritual_ZN20QGraphicsItemPrivate13TransformDataC1Ev() {
  return new QGraphicsItemPrivate::TransformData();
}

//  QTransform
//      QGraphicsItemPrivate::TransformData::computedFullTransform(QTransform
//      *postmultiplyTransform) const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK20QGraphicsItemPrivate13TransformData21computedFullTransformEP10QTransform(
    const QGraphicsItemPrivate::TransformData *self,
    QTransform *postmultiplyTransform) {
  return new QTransform(self->computedFullTransform(postmultiplyTransform));
}

//  QGraphicsItemPrivate::TransformData::~TransformData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGraphicsItemPrivate13TransformDataD1Ev(
    QGraphicsItemPrivate::TransformData *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicstransform.h>
#include <QtCore/qlist.h>

//  QGraphicsItemPrivate::TransformData::TransformData(const
//      QGraphicsItemPrivate::TransformData &other)
extern "C" Q_DECL_EXPORT
QGraphicsItemPrivate::TransformData *ritual_ZN20QGraphicsItemPrivate13TransformDataC1ERKS0_(
    const QGraphicsItemPrivate::TransformData *other) {
  return new QGraphicsItemPrivate::TransformData(*other);
}

//  reads the data member QTransform
//      QGraphicsItemPrivate::TransformData::transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_20QGraphicsItemPrivate13TransformData9transform(
    QGraphicsItemPrivate::TransformData *self) {
  return &self->transform;
}

//  writes the data member QTransform
//      QGraphicsItemPrivate::TransformData::transform
extern "C" Q_DECL_EXPORT
void ritual_set_20QGraphicsItemPrivate13TransformData9transform(
    QGraphicsItemPrivate::TransformData *self,
    const QTransform *value) {
  self->transform = *value;
}

//  reads the data member qreal QGraphicsItemPrivate::TransformData::scale
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QGraphicsItemPrivate13TransformData5scale(
    QGraphicsItemPrivate::TransformData *self) {
  return self->scale;
}

//  writes the data member qreal QGraphicsItemPrivate::TransformData::scale
extern "C" Q_DECL_EXPORT
void ritual_set_20QGraphicsItemPrivate13TransformData5scale(
    QGraphicsItemPrivate::TransformData *self,
    qreal value) {
  self->scale = value;
}

//  reads the data member qreal QGraphicsItemPrivate::TransformData::rotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QGraphicsItemPrivate13TransformData8rotation(
    QGraphicsItemPrivate::TransformData *self) {
  return self->rotation;
}

//  writes the data member qreal
//      QGraphicsItemPrivate::TransformData::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_20QGraphicsItemPrivate13TransformData8rotation(
    QGraphicsItemPrivate::TransformData *self,
    qreal value) {
  self->rotation = value;
}

//  reads the data member qreal QGraphicsItemPrivate::TransformData::xOrigin
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QGraphicsItemPrivate13TransformData7xOrigin(
    QGraphicsItemPrivate::TransformData *self) {
  return self->xOrigin;
}

//  writes the data member qreal QGraphicsItemPrivate::TransformData::xOrigin
extern "C" Q_DECL_EXPORT
void ritual_set_20QGraphicsItemPrivate13TransformData7xOrigin(
    QGraphicsItemPrivate::TransformData *self,
    qreal value) {
  self->xOrigin = value;
}

//  reads the data member qreal QGraphicsItemPrivate::TransformData::yOrigin
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QGraphicsItemPrivate13TransformData7yOrigin(
    QGraphicsItemPrivate::TransformData *self) {
  return self->yOrigin;
}

//  writes the data member qreal QGraphicsItemPrivate::TransformData::yOrigin
extern "C" Q_DECL_EXPORT
void ritual_set_20QGraphicsItemPrivate13TransformData7yOrigin(
    QGraphicsItemPrivate::TransformData *self,
    qreal value) {
  self->yOrigin = value;
}

//  reads the data member QList<QGraphicsTransform *>
//      QGraphicsItemPrivate::TransformData::graphicsTransforms
extern "C" Q_DECL_EXPORT
QList<QGraphicsTransform *> *ritual_get_20QGraphicsItemPrivate13TransformData18graphicsTransforms(
    QGraphicsItemPrivate::TransformData *self) {
  return &self->graphicsTransforms;
}

//  writes the data member QList<QGraphicsTransform *>
//      QGraphicsItemPrivate::TransformData::graphicsTransforms
extern "C" Q_DECL_EXPORT
void ritual_set_20QGraphicsItemPrivate13TransformData18graphicsTransforms(
    QGraphicsItemPrivate::TransformData *self,
    const QList<QGraphicsTransform *> *value) {
  self->graphicsTransforms = *value;
}

//  reads the data member bool
//      QGraphicsItemPrivate::TransformData::onlyTransform
extern "C" Q_DECL_EXPORT
bool ritual_get_20QGraphicsItemPrivate13TransformData13onlyTransform(
    QGraphicsItemPrivate::TransformData *self) {
  return self->onlyTransform;
}

//  writes the data member bool
//      QGraphicsItemPrivate::TransformData::onlyTransform
extern "C" Q_DECL_EXPORT
void ritual_set_20QGraphicsItemPrivate13TransformData13onlyTransform(
    QGraphicsItemPrivate::TransformData *self,
    bool value) {
  self->onlyTransform = value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QGraphicsItemPrivate::TransformData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsItemPrivate_TransformData() {
  return new QMetaType(QMetaType::fromType<QGraphicsItemPrivate::TransformData>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
