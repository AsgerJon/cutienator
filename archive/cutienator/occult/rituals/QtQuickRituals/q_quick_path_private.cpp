//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpath_p_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_path)
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpath_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickPath *QQuickPathPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickPath *ritual_ZN17QQuickPathPrivate6q_funcEv(QQuickPathPrivate *self) {
  return self->q_func();
}

//  const QQuickPath *QQuickPathPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickPath *ritual_ZNK17QQuickPathPrivate6q_funcEv(
    const QQuickPathPrivate *self) {
  return self->q_func();
}

//  QQuickPathPrivate *QQuickPathPrivate::get(QQuickPath *path)
extern "C" Q_DECL_EXPORT
QQuickPathPrivate *ritual_ZN17QQuickPathPrivate3getEP10QQuickPath(
    QQuickPath *path) {
  return QQuickPathPrivate::get(path);
}

//  const QQuickPathPrivate *QQuickPathPrivate::get(const QQuickPath *path)
extern "C" Q_DECL_EXPORT
const QQuickPathPrivate *ritual_ZN17QQuickPathPrivate3getEPK10QQuickPath(
    const QQuickPath *path) {
  return QQuickPathPrivate::get(path);
}

//  QQuickPathPrivate::QQuickPathPrivate()
extern "C" Q_DECL_EXPORT
QQuickPathPrivate *ritual_ZN17QQuickPathPrivateC1Ev() {
  return new QQuickPathPrivate();
}

//  void QQuickPathPrivate::appendPathElement(QQuickPathElement *pathElement,
//      ProcessPathPolicy processPathPolicy)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPathPrivate17appendPathElementEP17QQuickPathElementNS_17ProcessPathPolicyE(
    QQuickPathPrivate *self,
    QQuickPathElement *pathElement,
    QQuickPathPrivate::ProcessPathPolicy processPathPolicy) {
  self->appendPathElement(pathElement, processPathPolicy);
}

//  void QQuickPathPrivate::removeLastPathElement()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPathPrivate21removeLastPathElementEv(
    QQuickPathPrivate *self) {
  self->removeLastPathElement();
}

//  void QQuickPathPrivate::replacePathElement(qsizetype position,
//      QQuickPathElement *pathElement)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPathPrivate18replacePathElementExP17QQuickPathElement(
    QQuickPathPrivate *self,
    qsizetype position,
    QQuickPathElement *pathElement) {
  self->replacePathElement(position, pathElement);
}

//  void QQuickPathPrivate::clearPathElements(DeleteElementPolicy
//      deleteElementPolicy)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPathPrivate17clearPathElementsENS_19DeleteElementPolicyE(
    QQuickPathPrivate *self,
    QQuickPathPrivate::DeleteElementPolicy deleteElementPolicy) {
  self->clearPathElements(deleteElementPolicy);
}

//  void QQuickPathPrivate::enablePathElement(QQuickPathElement *pathElement)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPathPrivate17enablePathElementEP17QQuickPathElement(
    QQuickPathPrivate *self,
    QQuickPathElement *pathElement) {
  self->enablePathElement(pathElement);
}

//  void QQuickPathPrivate::disablePathElement(QQuickPathElement
//      *pathElement)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPathPrivate18disablePathElementEP17QQuickPathElement(
    QQuickPathPrivate *self,
    QQuickPathElement *pathElement) {
  self->disablePathElement(pathElement);
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  reads the data member QPainterPath QQuickPathPrivate::_path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_17QQuickPathPrivate5_path(QQuickPathPrivate *self) {
  return &self->_path;
}

//  writes the data member QPainterPath QQuickPathPrivate::_path
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate5_path(
    QQuickPathPrivate *self,
    const QPainterPath *value) {
  self->_path = *value;
}

//  reads the data member QList<QQuickPathElement *>
//      QQuickPathPrivate::_pathElements
extern "C" Q_DECL_EXPORT
QList<QQuickPathElement *> *ritual_get_17QQuickPathPrivate13_pathElements(
    QQuickPathPrivate *self) {
  return &self->_pathElements;
}

//  writes the data member QList<QQuickPathElement *>
//      QQuickPathPrivate::_pathElements
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate13_pathElements(
    QQuickPathPrivate *self,
    const QList<QQuickPathElement *> *value) {
  self->_pathElements = *value;
}

//  reads the data member QList<QPointF> QQuickPathPrivate::_pointCache
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_get_17QQuickPathPrivate11_pointCache(
    QQuickPathPrivate *self) {
  return &self->_pointCache;
}

//  writes the data member QList<QPointF> QQuickPathPrivate::_pointCache
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate11_pointCache(
    QQuickPathPrivate *self,
    const QList<QPointF> *value) {
  self->_pointCache = *value;
}

//  reads the data member QStringList QQuickPathPrivate::_attributes
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_17QQuickPathPrivate11_attributes(
    QQuickPathPrivate *self) {
  return &self->_attributes;
}

//  writes the data member QStringList QQuickPathPrivate::_attributes
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate11_attributes(
    QQuickPathPrivate *self,
    const QList<QString> *value) {
  self->_attributes = *value;
}

//  reads the data member QList<QQuickCurve *> QQuickPathPrivate::_pathCurves
extern "C" Q_DECL_EXPORT
QList<QQuickCurve *> *ritual_get_17QQuickPathPrivate11_pathCurves(
    QQuickPathPrivate *self) {
  return &self->_pathCurves;
}

//  writes the data member QList<QQuickCurve *>
//      QQuickPathPrivate::_pathCurves
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate11_pathCurves(
    QQuickPathPrivate *self,
    const QList<QQuickCurve *> *value) {
  self->_pathCurves = *value;
}

//  reads the data member QList<QQuickPathText *>
//      QQuickPathPrivate::_pathTexts
extern "C" Q_DECL_EXPORT
QList<QQuickPathText *> *ritual_get_17QQuickPathPrivate10_pathTexts(
    QQuickPathPrivate *self) {
  return &self->_pathTexts;
}

//  writes the data member QList<QQuickPathText *>
//      QQuickPathPrivate::_pathTexts
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate10_pathTexts(
    QQuickPathPrivate *self,
    const QList<QQuickPathText *> *value) {
  self->_pathTexts = *value;
}

//  reads the data member QQuickCachedBezier QQuickPathPrivate::prevBez
extern "C" Q_DECL_EXPORT
QQuickCachedBezier *ritual_get_17QQuickPathPrivate7prevBez(
    QQuickPathPrivate *self) {
  return &self->prevBez;
}

//  writes the data member QQuickCachedBezier QQuickPathPrivate::prevBez
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate7prevBez(
    QQuickPathPrivate *self,
    const QQuickCachedBezier *value) {
  self->prevBez = *value;
}

//  reads the data member qreal QQuickPathPrivate::pathLength
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickPathPrivate10pathLength(QQuickPathPrivate *self) {
  return self->pathLength;
}

//  writes the data member qreal QQuickPathPrivate::pathLength
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate10pathLength(
    QQuickPathPrivate *self,
    qreal value) {
  self->pathLength = value;
}

//  reads the data member QSizeF QQuickPathPrivate::scale
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_17QQuickPathPrivate5scale(QQuickPathPrivate *self) {
  return &self->scale;
}

//  writes the data member QSizeF QQuickPathPrivate::scale
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate5scale(
    QQuickPathPrivate *self,
    const QSizeF *value) {
  self->scale = *value;
}

//  reads the data member bool QQuickPathPrivate::closed
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickPathPrivate6closed(QQuickPathPrivate *self) {
  return self->closed;
}

//  writes the data member bool QQuickPathPrivate::closed
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate6closed(
    QQuickPathPrivate *self,
    bool value) {
  self->closed = value;
}

//  reads the data member bool QQuickPathPrivate::componentComplete
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickPathPrivate17componentComplete(
    QQuickPathPrivate *self) {
  return self->componentComplete;
}

//  writes the data member bool QQuickPathPrivate::componentComplete
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate17componentComplete(
    QQuickPathPrivate *self,
    bool value) {
  self->componentComplete = value;
}

//  reads the data member bool QQuickPathPrivate::isShapePath
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickPathPrivate11isShapePath(QQuickPathPrivate *self) {
  return self->isShapePath;
}

//  writes the data member bool QQuickPathPrivate::isShapePath
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate11isShapePath(
    QQuickPathPrivate *self,
    bool value) {
  self->isShapePath = value;
}

//  reads the data member bool QQuickPathPrivate::simplify
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickPathPrivate8simplify(QQuickPathPrivate *self) {
  return self->simplify;
}

//  writes the data member bool QQuickPathPrivate::simplify
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate8simplify(
    QQuickPathPrivate *self,
    bool value) {
  self->simplify = value;
}

//  reads the data member bool QQuickPathPrivate::processPending
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickPathPrivate14processPending(
    QQuickPathPrivate *self) {
  return self->processPending;
}

//  writes the data member bool QQuickPathPrivate::processPending
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate14processPending(
    QQuickPathPrivate *self,
    bool value) {
  self->processPending = value;
}

//  reads the data member bool QQuickPathPrivate::asynchronous
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickPathPrivate12asynchronous(QQuickPathPrivate *self) {
  return self->asynchronous;
}

//  writes the data member bool QQuickPathPrivate::asynchronous
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate12asynchronous(
    QQuickPathPrivate *self,
    bool value) {
  self->asynchronous = value;
}

//  reads the data member bool QQuickPathPrivate::useCustomPath
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickPathPrivate13useCustomPath(QQuickPathPrivate *self) {
  return self->useCustomPath;
}

//  writes the data member bool QQuickPathPrivate::useCustomPath
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate13useCustomPath(
    QQuickPathPrivate *self,
    bool value) {
  self->useCustomPath = value;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  reads the data member QList<QQuickPath::AttributePoint>
//      QQuickPathPrivate::_attributePoints
extern "C" Q_DECL_EXPORT
QList<QQuickPath::AttributePoint> *ritual_get_17QQuickPathPrivate16_attributePoints(
    QQuickPathPrivate *self) {
  return &self->_attributePoints;
}

//  writes the data member QList<QQuickPath::AttributePoint>
//      QQuickPathPrivate::_attributePoints
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPathPrivate16_attributePoints(
    QQuickPathPrivate *self,
    const QList<QQuickPath::AttributePoint> *value) {
  self->_attributePoints = *value;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  the QMetaType of QQuickPathPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPathPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickPathPrivate>());
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)
