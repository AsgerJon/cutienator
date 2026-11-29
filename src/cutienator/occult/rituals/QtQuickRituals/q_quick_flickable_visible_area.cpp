//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickflickable_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickflickable_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickFlickableVisibleArea::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK26QQuickFlickableVisibleArea10metaObjectEv(
    const QQuickFlickableVisibleArea *self) {
  return self->metaObject();
}

//  void *QQuickFlickableVisibleArea::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN26QQuickFlickableVisibleArea11qt_metacastEPKc(
    QQuickFlickableVisibleArea *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickFlickableVisibleArea::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN26QQuickFlickableVisibleArea11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickFlickableVisibleArea *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickFlickableVisibleArea::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QQuickFlickableVisibleArea2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickFlickableVisibleArea::tr(s, c, n));
}

//  void QQuickFlickableVisibleArea::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickFlickableVisibleArea22qt_qmlMarker_anonymousEv(
    QQuickFlickableVisibleArea *self) {
  self->qt_qmlMarker_anonymous();
}

//  QQuickFlickableVisibleArea::QQuickFlickableVisibleArea(QQuickFlickable
//      *parent)
extern "C" Q_DECL_EXPORT
QQuickFlickableVisibleArea *ritual_ZN26QQuickFlickableVisibleAreaC1EP15QQuickFlickable(
    QQuickFlickable *parent) {
  return new QQuickFlickableVisibleArea(parent);
}

//  qreal QQuickFlickableVisibleArea::xPosition() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK26QQuickFlickableVisibleArea9xPositionEv(
    const QQuickFlickableVisibleArea *self) {
  return self->xPosition();
}

//  qreal QQuickFlickableVisibleArea::widthRatio() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK26QQuickFlickableVisibleArea10widthRatioEv(
    const QQuickFlickableVisibleArea *self) {
  return self->widthRatio();
}

//  qreal QQuickFlickableVisibleArea::yPosition() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK26QQuickFlickableVisibleArea9yPositionEv(
    const QQuickFlickableVisibleArea *self) {
  return self->yPosition();
}

//  qreal QQuickFlickableVisibleArea::heightRatio() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK26QQuickFlickableVisibleArea11heightRatioEv(
    const QQuickFlickableVisibleArea *self) {
  return self->heightRatio();
}

//  void QQuickFlickableVisibleArea::updateVisible()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickFlickableVisibleArea13updateVisibleEv(
    QQuickFlickableVisibleArea *self) {
  self->updateVisible();
}

//  void QQuickFlickableVisibleArea::xPositionChanged(qreal xPosition)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickFlickableVisibleArea16xPositionChangedEd(
    QQuickFlickableVisibleArea *self,
    qreal xPosition) {
  self->xPositionChanged(xPosition);
}

//  void QQuickFlickableVisibleArea::yPositionChanged(qreal yPosition)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickFlickableVisibleArea16yPositionChangedEd(
    QQuickFlickableVisibleArea *self,
    qreal yPosition) {
  self->yPositionChanged(yPosition);
}

//  void QQuickFlickableVisibleArea::widthRatioChanged(qreal widthRatio)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickFlickableVisibleArea17widthRatioChangedEd(
    QQuickFlickableVisibleArea *self,
    qreal widthRatio) {
  self->widthRatioChanged(widthRatio);
}

//  void QQuickFlickableVisibleArea::heightRatioChanged(qreal heightRatio)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQuickFlickableVisibleArea18heightRatioChangedEd(
    QQuickFlickableVisibleArea *self,
    qreal heightRatio) {
  self->heightRatioChanged(heightRatio);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickFlickable *
//      QQuickFlickableVisibleArea::flickable
extern "C" Q_DECL_EXPORT
QQuickFlickable *ritual_get_26QQuickFlickableVisibleArea9flickable(
    QQuickFlickableVisibleArea *self) {
  return self->flickable;
}

//  writes the data member QQuickFlickable *
//      QQuickFlickableVisibleArea::flickable
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickFlickableVisibleArea9flickable(
    QQuickFlickableVisibleArea *self,
    QQuickFlickable *value) {
  self->flickable = value;
}

//  reads the data member qreal QQuickFlickableVisibleArea::m_xPosition
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QQuickFlickableVisibleArea11m_xPosition(
    QQuickFlickableVisibleArea *self) {
  return self->m_xPosition;
}

//  writes the data member qreal QQuickFlickableVisibleArea::m_xPosition
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickFlickableVisibleArea11m_xPosition(
    QQuickFlickableVisibleArea *self,
    qreal value) {
  self->m_xPosition = value;
}

//  reads the data member qreal QQuickFlickableVisibleArea::m_widthRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QQuickFlickableVisibleArea12m_widthRatio(
    QQuickFlickableVisibleArea *self) {
  return self->m_widthRatio;
}

//  writes the data member qreal QQuickFlickableVisibleArea::m_widthRatio
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickFlickableVisibleArea12m_widthRatio(
    QQuickFlickableVisibleArea *self,
    qreal value) {
  self->m_widthRatio = value;
}

//  reads the data member qreal QQuickFlickableVisibleArea::m_yPosition
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QQuickFlickableVisibleArea11m_yPosition(
    QQuickFlickableVisibleArea *self) {
  return self->m_yPosition;
}

//  writes the data member qreal QQuickFlickableVisibleArea::m_yPosition
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickFlickableVisibleArea11m_yPosition(
    QQuickFlickableVisibleArea *self,
    qreal value) {
  self->m_yPosition = value;
}

//  reads the data member qreal QQuickFlickableVisibleArea::m_heightRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QQuickFlickableVisibleArea13m_heightRatio(
    QQuickFlickableVisibleArea *self) {
  return self->m_heightRatio;
}

//  writes the data member qreal QQuickFlickableVisibleArea::m_heightRatio
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickFlickableVisibleArea13m_heightRatio(
    QQuickFlickableVisibleArea *self,
    qreal value) {
  self->m_heightRatio = value;
}
